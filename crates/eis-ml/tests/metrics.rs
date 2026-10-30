//! Integration tests of metrics, calibration and OOD scoring.

use eis_ml::{evaluate, fit_ood, fit_temperature, ood_score, ood_state};

#[test]
fn perfect_predictions_give_unit_metrics() {
    let probabilities = vec![vec![0.9, 0.1], vec![0.2, 0.8]];
    let labels = vec![0, 1];
    let names = vec!["a".to_string(), "b".to_string()];
    let report = evaluate(&probabilities, &labels, &names, 2);
    assert_eq!(report.accuracy, 1.0);
    assert_eq!(report.top_k_accuracy, 1.0);
    assert_eq!(report.macro_f1, 1.0);
    // ECE = 0.5*|0.9-1| + 0.5*|0.8-1| = 0.15.
    assert!((report.expected_calibration_error - 0.15).abs() < 1e-6);
    assert_eq!(report.classes[0].support, 1);
}

#[test]
fn confusion_matrix_drives_per_class_metrics() {
    let probabilities = vec![vec![0.9, 0.1], vec![0.4, 0.6], vec![0.2, 0.8]];
    let labels = vec![0, 0, 1];
    let names = vec!["a".to_string(), "b".to_string()];
    let report = evaluate(&probabilities, &labels, &names, 1);
    assert_eq!(report.confusion[0][0], 1);
    assert_eq!(report.confusion[0][1], 1);
    assert_eq!(report.confusion[1][1], 1);
    assert!((report.classes[0].precision - 1.0).abs() < 1e-12);
    assert!((report.classes[0].recall - 0.5).abs() < 1e-12);
    assert!((report.classes[1].precision - 0.5).abs() < 1e-12);
    assert!((report.classes[1].recall - 1.0).abs() < 1e-12);
}

#[test]
fn temperature_scaling_softens_overconfident_logits() {
    let logits = vec![
        vec![10.0, 0.0],
        vec![0.0, 10.0],
        vec![8.0, 0.0],
        vec![0.0, 8.0],
    ];
    let labels = vec![0, 1, 0, 0];
    let calibration = fit_temperature(&logits, &labels);
    assert!(calibration.temperature > 1.0);
    let nll = |temperature: f32| -> f32 {
        let mut total = 0.0;
        for (row, &label) in logits.iter().zip(&labels) {
            let probabilities = eis_ml::calibration::softmax_with_temperature(row, temperature);
            total -= probabilities[label].max(1e-12).ln();
        }
        total / logits.len() as f32
    };
    assert!(
        nll(calibration.temperature) < nll(1.0),
        "calibrated NLL {} >= uncalibrated {}",
        nll(calibration.temperature),
        nll(1.0)
    );
}

#[test]
fn ood_score_separates_shifted_samples() {
    let reference = (0..100)
        .map(|i| vec![(i % 7) as f32 * 0.1 - 0.3, (i % 5) as f32 * 0.1 - 0.2])
        .collect::<Vec<_>>();
    let config = fit_ood(&reference);
    let inlier = vec![0.0, 0.0];
    let outlier = vec![5.0, 5.0];
    let score_in = ood_score(&config, &inlier);
    let score_out = ood_score(&config, &outlier);
    assert!(score_out > score_in);
    assert_eq!(ood_state(&config, score_in), "in_distribution");
    assert_eq!(ood_state(&config, score_out), "out_of_distribution");
}

#[test]
fn empty_class_names_return_a_zeroed_report() {
    let probabilities = vec![vec![0.7, 0.3], vec![0.1, 0.9]];
    let report = evaluate(&probabilities, &[0, 1], &[], 5);
    assert_eq!(report.accuracy, 0.0);
    assert_eq!(report.top_k_accuracy, 0.0);
    assert_eq!(report.macro_f1, 0.0);
    assert_eq!(report.expected_calibration_error, 0.0);
    assert_eq!(report.mean_entropy, 0.0);
    assert!(report.classes.is_empty());
    assert!(report.confusion.is_empty());
}
