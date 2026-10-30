//! Integration tests of dataset generation v2.

use eis_ml::{Dataset, GenerationConfig, Taxonomy, ARTIFACT_CLASS, DATASET_SCHEMA_VERSION};
use std::collections::HashSet;

fn config(per_class: usize, negatives: usize, seed: u64) -> GenerationConfig {
    GenerationConfig {
        per_class,
        negatives,
        bins: 8,
        seed,
        ..GenerationConfig::default()
    }
}

#[test]
fn negatives_append_the_artifact_class() {
    let dataset = Dataset::generate_with(&Taxonomy::default(), &config(4, 6, 3)).unwrap();
    assert_eq!(dataset.taxonomy.classes.len(), 8);
    assert_eq!(
        dataset.taxonomy.classes.last().unwrap().name,
        ARTIFACT_CLASS
    );
    let artifact_label = dataset.taxonomy.classes.len() - 1;
    let negatives = dataset
        .data
        .iter()
        .filter(|example| example.y == artifact_label)
        .count();
    assert_eq!(negatives, 6);
    assert_eq!(dataset.schema_version, DATASET_SCHEMA_VERSION);
    assert_eq!(dataset.feature_version, "eis-features-v2");
    assert_eq!(dataset.data.len(), 7 * 4 + 6);
}

#[test]
fn generation_is_deterministic() {
    let a = Dataset::generate_with(&Taxonomy::default(), &config(3, 4, 11)).unwrap();
    let b = Dataset::generate_with(&Taxonomy::default(), &config(3, 4, 11)).unwrap();
    assert_eq!(a, b);
}

#[test]
fn split_keeps_groups_disjoint_with_negatives() {
    let dataset = Dataset::generate_with(&Taxonomy::default(), &config(5, 20, 7)).unwrap();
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
fn leave_one_group_out_folds_are_disjoint() {
    let dataset = Dataset::generate_with(&Taxonomy::default(), &config(5, 0, 17)).unwrap();
    let folds = dataset.leave_one_group_out();
    assert_eq!(folds.len(), 5);
    for (train, test) in &folds {
        let train_groups = train.data.iter().map(|e| e.group).collect::<HashSet<_>>();
        let test_groups = test.data.iter().map(|e| e.group).collect::<HashSet<_>>();
        assert!(train_groups.is_disjoint(&test_groups));
        assert_eq!(test_groups.len(), 1);
        assert_eq!(train.data.len() + test.data.len(), dataset.data.len());
    }
    assert_eq!(dataset.leave_one_group_out_sample(2, 9).len(), 2);
}

#[test]
fn augmented_examples_stay_finite() {
    let dataset = Dataset::generate_with(&Taxonomy::default(), &config(4, 10, 13)).unwrap();
    for example in &dataset.data {
        assert!(example.x.iter().all(|value| value.is_finite()));
    }
}

#[test]
fn load_validates_schema_versions_and_dimensions() {
    let dataset = Dataset::generate_with(&Taxonomy::default(), &config(2, 0, 5)).unwrap();
    let path =
        std::env::temp_dir().join(format!("eis-ml-dataset-load-{}.json", std::process::id()));

    dataset.save(&path).unwrap();
    assert_eq!(Dataset::load(&path).unwrap(), dataset);

    let mut value = serde_json::to_value(&dataset).unwrap();
    value["feature_version"] = serde_json::json!("eis-features-v1");
    std::fs::write(&path, serde_json::to_vec(&value).unwrap()).unwrap();
    assert!(
        Dataset::load(&path).is_err(),
        "stale feature version accepted"
    );

    let mut value = serde_json::to_value(&dataset).unwrap();
    value["data"][0]["x"] = serde_json::json!([1.0, 2.0]);
    std::fs::write(&path, serde_json::to_vec(&value).unwrap()).unwrap();
    assert!(Dataset::load(&path).is_err(), "wrong dimension accepted");

    let _ = std::fs::remove_file(&path);
}

#[test]
fn generate_with_rejects_non_finite_noise() {
    let mut config = config(2, 0, 1);
    config.noise_max = f64::NAN;
    assert!(Dataset::generate_with(&Taxonomy::default(), &config).is_err());
}

#[test]
fn generate_with_rejects_degenerate_class_ranges() {
    // Inverted bounds: `gen_range(2.0..1.0)` would panic without validation.
    let mut taxonomy = Taxonomy::default();
    taxonomy.classes[0].ranges[0] = (2.0, 1.0);
    assert!(Dataset::generate_with(&taxonomy, &config(2, 0, 1)).is_err());

    // Non-positive lower bound: the log-uniform branch needs `lo > 0`.
    let mut taxonomy = Taxonomy::default();
    taxonomy.classes[0].ranges[0] = (0.0, 1.0);
    assert!(Dataset::generate_with(&taxonomy, &config(2, 0, 1)).is_err());
}

#[test]
fn generate_with_rejects_empty_taxonomy() {
    let taxonomy = Taxonomy {
        classes: Vec::new(),
    };
    assert!(Dataset::generate_with(&taxonomy, &config(2, 0, 1)).is_err());
}
