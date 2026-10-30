//! Integration tests of dataset generation, splitting, training and inference.

use eis_core::{Circuit, Point, Spectrum};
use eis_ml::{dimension, Dataset, Example, Model, Taxonomy, Train};

#[test]
fn train_smoke() {
    let taxonomy = Taxonomy::default();
    let dataset = Dataset::generate(&taxonomy, 3, 8, 1).unwrap();
    assert_eq!(dataset.bins, 8);
    assert_eq!(dataset.data.len(), 7 * 3);
    assert_eq!(dataset.data[0].x.len(), dimension(8));
    let (train, validation, test) = dataset.split();
    assert!(!train.data.is_empty());
    assert!(!validation.data.is_empty());
    assert!(!test.data.is_empty());
    let model = Train {
        hidden: 8,
        epochs: 1,
        ..Default::default()
    }
    .fit(&train, &validation)
    .unwrap();
    assert_eq!(model.format_version, Model::VERSION);
    assert_eq!(model.bins, 8);
    assert!(model.validation_accuracy.is_finite());
    assert!(model.metrics.is_some());
    assert!(model.calibration.is_some());
    assert!(model.ood.is_some());
    assert_eq!(model.taxonomy_hash.len(), 64);
    assert_eq!(model.dataset_hash.len(), 64);

    let circuit: Circuit = taxonomy.classes[0].circuit.parse().unwrap();
    let points = (0..8)
        .map(|k| {
            let f = 10f64.powf(-3. + 9. * k as f64 / 7.);
            let z = circuit.impedance(f, &[5., 100., 1e-3, 0.8]);
            Point {
                frequency_hz: f,
                z_re: z.re,
                z_im: z.im,
            }
        })
        .collect();
    let spectrum = Spectrum::new(points).unwrap();
    let probs = model.predict(&spectrum);
    assert_eq!(probs.len(), taxonomy.classes.len());
    assert!((probs.iter().sum::<f32>() - 1.0).abs() < 1e-4);
}

#[test]
fn split_keeps_groups_disjoint() {
    use std::collections::HashSet;
    let taxonomy = Taxonomy::default();
    let dataset = Dataset::generate(&taxonomy, 5, 8, 3).unwrap();
    let (train, validation, test) = dataset.split();
    let groups = |d: &Dataset| d.data.iter().map(|e| e.group).collect::<HashSet<_>>();
    let (a, b, c) = (groups(&train), groups(&validation), groups(&test));
    assert!(a.is_disjoint(&b));
    assert!(a.is_disjoint(&c));
    assert!(b.is_disjoint(&c));
    assert_eq!(
        train.data.len() + validation.data.len() + test.data.len(),
        dataset.data.len()
    );
}

#[test]
fn can_overfit_training_data() {
    let taxonomy = Taxonomy::default();
    let dataset = Dataset::generate(&taxonomy, 2, 8, 5).unwrap();
    let model = Train {
        hidden: 32,
        epochs: 300,
        lr: 1e-2,
        calibrate: false,
        ..Default::default()
    }
    .fit(&dataset, &dataset)
    .unwrap();
    let accuracy = model.accuracy(&dataset);
    assert!(accuracy > 0.9, "overfitting accuracy = {accuracy}");
}

#[test]
fn rejects_inconsistent_dimensions() {
    let taxonomy = Taxonomy::default();
    let dataset = Dataset::generate(&taxonomy, 1, 4, 7).unwrap();
    let mut broken = dataset.clone();
    broken.bins = 8;
    assert!(Train::default().fit(&broken, &broken).is_err());
}

#[test]
fn rejects_feature_version_mismatch() {
    let taxonomy = Taxonomy::default();
    let dataset = Dataset::generate(&taxonomy, 1, 4, 9).unwrap();
    let mut broken = dataset.clone();
    broken.feature_version = "eis-features-v1".to_string();
    assert!(Train::default().fit(&broken, &broken).is_err());
}

#[test]
fn soft_labels_train_with_soft_targets() {
    let taxonomy = Taxonomy::default();
    let dataset = Dataset::generate(&taxonomy, 3, 8, 21).unwrap();
    let classes = taxonomy.classes.len();
    let data = dataset
        .data
        .iter()
        .enumerate()
        .map(|(index, example)| {
            let mut soft = vec![0.0f32; classes];
            soft[example.y] = 0.7;
            soft[(example.y + 1) % classes] = 0.3;
            Example::with_soft(example.x.clone(), soft, index as u64)
        })
        .collect::<Vec<_>>();
    let soft_dataset = Dataset {
        schema_version: dataset.schema_version.clone(),
        feature_version: dataset.feature_version.clone(),
        bins: dataset.bins,
        taxonomy: taxonomy.clone(),
        data,
    };
    let model = Train {
        hidden: 8,
        epochs: 20,
        calibrate: false,
        ..Default::default()
    }
    .fit(&soft_dataset, &soft_dataset)
    .unwrap();
    assert_eq!(model.format_version, Model::VERSION);

    let mut broken = soft_dataset.clone();
    broken.data[0].soft = Some(vec![0.5; classes]);
    assert!(Train::default().fit(&broken, &broken).is_err());
}

#[test]
fn rejects_validation_bins_mismatch() {
    let taxonomy = Taxonomy::default();
    let dataset = Dataset::generate(&taxonomy, 2, 8, 11).unwrap();
    let (train, _, _) = dataset.split();
    let mismatched = Dataset::generate(&taxonomy, 2, 4, 12).unwrap();
    assert!(
        Train {
            hidden: 8,
            epochs: 1,
            ..Default::default()
        }
        .fit(&train, &mismatched)
        .is_err(),
        "validation split with different bins accepted"
    );
}
