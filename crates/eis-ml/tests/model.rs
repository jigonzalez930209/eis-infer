//! Integration tests of the model artifact v2.

use eis_core::{Circuit, Point, Spectrum};
use eis_ml::{Checkpoint, Dataset, Model, Taxonomy, Train};

fn trained_model() -> Model {
    let dataset = Dataset::generate(&Taxonomy::default(), 3, 8, 1).unwrap();
    let (train, validation, _) = dataset.split();
    Train {
        hidden: 8,
        epochs: 2,
        ..Default::default()
    }
    .fit(&train, &validation)
    .unwrap()
}

fn spectrum_from(class_index: usize) -> Spectrum {
    let taxonomy = Taxonomy::default();
    let circuit: Circuit = taxonomy.classes[class_index].circuit.parse().unwrap();
    let params = [5.0, 100.0, 1e-3, 0.8, 1.0, 1.0, 0.9];
    let n = circuit.param_count();
    let points = (0..20)
        .map(|k| {
            let f = 10f64.powf(-2.0 + 7.0 * k as f64 / 19.0);
            let z = circuit.impedance(f, &params[..n]);
            Point {
                frequency_hz: f,
                z_re: z.re,
                z_im: z.im,
            }
        })
        .collect();
    Spectrum::new(points).unwrap()
}

#[test]
fn artifact_round_trips_and_rejects_tampering() {
    let model = trained_model();
    let path = std::env::temp_dir().join("eis-ml-model-roundtrip.json");
    model.save(&path).unwrap();
    let back = Model::load(&path).unwrap();
    assert_eq!(model, back);

    let mut value: serde_json::Value =
        serde_json::from_str(&std::fs::read_to_string(&path).unwrap()).unwrap();
    value["bins"] = serde_json::json!(16);
    let broken = std::env::temp_dir().join("eis-ml-model-broken.json");
    std::fs::write(&broken, serde_json::to_string(&value).unwrap()).unwrap();
    assert!(Model::load(&broken).is_err());
    let _ = std::fs::remove_file(path);
    let _ = std::fs::remove_file(broken);
}

#[test]
fn old_format_and_feature_versions_are_rejected() {
    let model = trained_model();
    let path = std::env::temp_dir().join("eis-ml-model-old.json");
    let mut old = model.clone();
    old.format_version = 1;
    old.save(&path).unwrap();
    assert!(Model::load(&path).is_err());

    let mut old_features = model;
    old_features.feature_version = "eis-features-v1".to_string();
    old_features.save(&path).unwrap();
    assert!(Model::load(&path).is_err());
    let _ = std::fs::remove_file(path);
}

#[test]
fn detailed_prediction_reports_entropy_and_ood() {
    let model = trained_model();
    let spectrum = spectrum_from(0);
    let detailed = model.predict_detailed(&spectrum);
    assert_eq!(detailed.probabilities.len(), model.taxonomy.classes.len());
    assert!(detailed.entropy >= 0.0);
    let score = detailed.ood_score.expect("OOD score present");
    assert!(detailed.ood_state.is_some());

    let mut shifted = spectrum;
    for point in &mut shifted.points {
        point.z_re *= 1000.0;
        point.z_im *= 1000.0;
    }
    let shifted_prediction = model.predict_detailed(&shifted);
    assert!(
        shifted_prediction.ood_score.unwrap() > score,
        "a scale shift must increase the OOD score"
    );
}

#[test]
fn checkpoint_is_written_and_resumed() {
    let dataset = Dataset::generate(&Taxonomy::default(), 5, 8, 3).unwrap();
    let (train, validation, _) = dataset.split();
    let path = std::env::temp_dir().join("eis-ml-checkpoint.json");
    let _ = std::fs::remove_file(&path);
    let config = Train {
        hidden: 8,
        epochs: 1,
        checkpoint: Some(path.clone()),
        calibrate: false,
        ..Default::default()
    };
    let first = config.fit(&train, &validation).unwrap();
    assert!(path.exists());
    let resumed = Train {
        hidden: 8,
        epochs: 3,
        checkpoint: Some(path.clone()),
        calibrate: false,
        ..Default::default()
    }
    .fit(&train, &validation)
    .unwrap();
    assert_eq!(resumed.format_version, Model::VERSION);
    assert!(resumed.validation_accuracy.is_finite());
    assert!(first.validation_accuracy.is_finite());
    let _ = std::fs::remove_file(path);
}

#[test]
fn load_rejects_non_finite_mean_and_degenerate_bins() {
    let model = trained_model();
    let path = std::env::temp_dir().join("eis-ml-model-invalid-normalization.json");

    // JSON has no NaN token; replacing the first mean entry with `NaN` must
    // fail to load instead of reaching inference.
    let text = serde_json::to_string(&model).unwrap();
    let start = text.find("\"mean\":[").expect("mean field") + "\"mean\":[".len();
    let end = start + text[start..].find(',').expect("following mean entry");
    std::fs::write(&path, format!("{}NaN{}", &text[..start], &text[end..])).unwrap();
    assert!(Model::load(&path).is_err(), "non-finite mean accepted");

    let mut value: serde_json::Value = serde_json::to_value(&model).unwrap();
    value["bins"] = serde_json::json!(1);
    std::fs::write(&path, serde_json::to_string(&value).unwrap()).unwrap();
    assert!(Model::load(&path).is_err(), "bins = 1 accepted");
    let _ = std::fs::remove_file(path);
}

#[test]
fn checkpoint_resume_uses_stored_normalization() {
    let dataset = Dataset::generate(&Taxonomy::default(), 5, 8, 3).unwrap();
    let (train, validation, _) = dataset.split();
    let path = std::env::temp_dir().join("eis-ml-checkpoint-normalization.json");
    let _ = std::fs::remove_file(&path);
    Train {
        hidden: 8,
        epochs: 1,
        checkpoint: Some(path.clone()),
        calibrate: false,
        ..Default::default()
    }
    .fit(&train, &validation)
    .unwrap();
    let stored = Checkpoint::load(&path).unwrap();

    // The second run trains on another split; the resumed model must keep the
    // stored normalization and weights because they belong together.
    let other = Dataset::generate(&Taxonomy::default(), 5, 8, 99).unwrap();
    let (other_train, other_validation, _) = other.split();
    let resumed = Train {
        hidden: 8,
        epochs: 1,
        checkpoint: Some(path.clone()),
        calibrate: false,
        ..Default::default()
    }
    .fit(&other_train, &other_validation)
    .unwrap();
    assert_eq!(resumed.mean, stored.mean);
    assert_eq!(resumed.std, stored.std);
    assert_eq!(resumed.a, stored.a);
    assert_eq!(resumed.b, stored.b);
    let _ = std::fs::remove_file(path);
}

#[test]
fn checkpoint_shape_and_version_mismatch_error() {
    let dataset = Dataset::generate(&Taxonomy::default(), 5, 8, 3).unwrap();
    let (train, validation, _) = dataset.split();
    let path = std::env::temp_dir().join("eis-ml-checkpoint-mismatch.json");
    let _ = std::fs::remove_file(&path);
    Train {
        hidden: 8,
        epochs: 1,
        checkpoint: Some(path.clone()),
        calibrate: false,
        ..Default::default()
    }
    .fit(&train, &validation)
    .unwrap();

    let error = Train {
        hidden: 16,
        epochs: 1,
        checkpoint: Some(path.clone()),
        calibrate: false,
        ..Default::default()
    }
    .fit(&train, &validation);
    assert!(error.is_err(), "shape mismatch silently ignored");

    let mut value: serde_json::Value =
        serde_json::from_str(&std::fs::read_to_string(&path).unwrap()).unwrap();
    value["format_version"] = serde_json::json!(99);
    std::fs::write(&path, serde_json::to_string(&value).unwrap()).unwrap();
    let error = Train {
        hidden: 8,
        epochs: 1,
        checkpoint: Some(path.clone()),
        calibrate: false,
        ..Default::default()
    }
    .fit(&train, &validation);
    assert!(error.is_err(), "unknown checkpoint version accepted");
    let _ = std::fs::remove_file(path);
}

#[test]
fn model_comparison_reports_improvements() {
    let dataset = Dataset::generate(&Taxonomy::default(), 3, 8, 31).unwrap();
    let (train, validation, test) = dataset.split();
    let current = Train {
        hidden: 8,
        epochs: 1,
        calibrate: false,
        ..Default::default()
    }
    .fit(&train, &validation)
    .unwrap();
    let candidate = Train {
        hidden: 16,
        epochs: 3,
        calibrate: false,
        ..Default::default()
    }
    .fit(&train, &validation)
    .unwrap();
    let comparison = eis_ml::compare_models(&current, &candidate, &test, 5);
    assert!(comparison.current_accuracy.is_finite());
    assert!(comparison.candidate_top_k_accuracy.is_finite());
    assert!(
        (comparison.top_k_improvement
            - (comparison.candidate_top_k_accuracy - comparison.current_top_k_accuracy))
            .abs()
            < 1e-12
    );
}
