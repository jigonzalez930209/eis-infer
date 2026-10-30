//! Split-conformal calibration and interval metrics.

use eis_pipeline::report::model::analysis::{
    ConformalCalibration, IntervalMetrics, PredictionInterval,
};

#[test]
fn the_quantile_uses_the_finite_sample_rank() {
    let residuals = (1..=10).map(|value| value as f64).collect::<Vec<_>>();
    let calibration = ConformalCalibration::from_residuals(&residuals, 0.2).unwrap();
    // ceil((10 + 1) * 0.8) = 9 -> the ninth smallest absolute residual.
    assert_eq!(calibration.sample_size, 10);
    assert!((calibration.quantile - 9.0).abs() < 1e-12);
    assert!((calibration.nominal_coverage() - 0.8).abs() < 1e-12);
    assert!(!calibration.calibrated);
    let interval = calibration.interval(100.0);
    assert!(interval.contains(100.0));
    assert!((interval.width() - 18.0).abs() < 1e-12);
}

#[test]
fn a_too_small_sample_cannot_reach_the_requested_coverage() {
    let residuals = vec![0.1, 0.2, 0.3, 0.4, 0.5];
    assert!(ConformalCalibration::from_residuals(&residuals, 0.05).is_err());
    assert!(ConformalCalibration::from_residuals(&residuals, 0.0).is_err());
    assert!(ConformalCalibration::from_residuals(&[], 0.2).is_err());
    assert!(ConformalCalibration::from_residuals(&[0.1, f64::NAN], 0.2).is_err());
}

#[test]
fn interval_metrics_count_coverage_width_and_score() {
    let intervals = vec![
        PredictionInterval {
            lower: 0.0,
            upper: 10.0,
        },
        PredictionInterval {
            lower: 0.0,
            upper: 10.0,
        },
    ];
    let observed = vec![5.0, 12.0];
    let metrics = IntervalMetrics::from_intervals(&intervals, &observed, 0.8).unwrap();
    assert_eq!(metrics.samples, 2);
    assert!((metrics.observed_coverage - 0.5).abs() < 1e-12);
    assert!((metrics.mean_width - 10.0).abs() < 1e-12);
    // First point: width 10. Second: 10 + (2 / 0.2) * (12 - 10) = 30.
    assert!((metrics.interval_score - 20.0).abs() < 1e-12);
    assert!((metrics.calibration_error - 0.3).abs() < 1e-12);
}

#[test]
fn reversed_and_misaligned_intervals_are_rejected() {
    let reversed = vec![PredictionInterval {
        lower: 10.0,
        upper: 0.0,
    }];
    assert!(IntervalMetrics::from_intervals(&reversed, &[5.0], 0.8).is_err());
    let interval = PredictionInterval {
        lower: 0.0,
        upper: 10.0,
    };
    assert!(IntervalMetrics::from_intervals(&[interval], &[1.0, 2.0], 0.8).is_err());
    assert!(IntervalMetrics::from_intervals(&[interval], &[1.0], 0.0).is_err());
}
