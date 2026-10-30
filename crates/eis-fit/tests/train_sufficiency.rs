//! Training-subset sufficiency: the second layer of the the current contract QC contract.
//!
//! The measurement report describes the ingested spectrum; this report
//! describes the subset a frequency split leaves for fitting. The suite pins
//! the structural thresholds, the parameter-ratio clause and the serde
//! contract.

use eis_core::split::{FrequencySplitPlan, SplitScheme};
use eis_core::{Point, Spectrum};
use eis_fit::quality::{
    apply_parameter_ratio, assess_train_sufficiency, TrainSufficiencyConfig, TrainSufficiencyState,
};

/// Log-spaced spectrum with `n` points from 10^-2 to 10^4 Hz.
fn spectrum(n: usize) -> Spectrum {
    let points = (0..n)
        .map(|k| {
            let f = 10f64.powf(-2.0 + 6.0 * k as f64 / (n - 1) as f64);
            Point {
                frequency_hz: f,
                z_re: 10.0,
                z_im: -1.0,
            }
        })
        .collect();
    Spectrum::new(points).expect("spectrum")
}

fn plan(n: usize, scheme: SplitScheme, fraction: f64) -> FrequencySplitPlan {
    FrequencySplitPlan::new(n, scheme, fraction).expect("plan")
}

#[test]
fn a_dense_split_leaves_a_sufficient_subset() {
    let spectrum = spectrum(48);
    let plan = plan(48, SplitScheme::Interleaved, 0.2);
    let report = assess_train_sufficiency(&spectrum, &plan, &TrainSufficiencyConfig::default());
    assert_eq!(report.state, TrainSufficiencyState::Sufficient);
    assert!(report.is_usable());
    assert!(report.reason_codes.is_empty());
    assert_eq!(report.point_count, plan.train_indices.len());
    assert!(report.disjoint);
    assert!((report.train_fraction - 0.8).abs() < 0.05);
    assert!(report.frequency_decades > 5.0);
}

#[test]
fn ten_points_are_enough_and_nine_are_not() {
    let config = TrainSufficiencyConfig::default();
    let spectrum = spectrum(20);
    let ten = FrequencySplitPlan {
        scheme: SplitScheme::Interleaved,
        fraction_bits: 0.5f64.to_bits(),
        seed: 0,
        train_indices: (0..10).collect(),
        test_indices: (10..20).collect(),
        split_hash: "manual".to_string(),
    };
    let report = assess_train_sufficiency(&spectrum, &ten, &config);
    assert!(report.is_usable());
    assert!(!report
        .reason_codes
        .contains(&"train_too_few_points".to_string()));

    let nine = FrequencySplitPlan {
        train_indices: (0..9).collect(),
        test_indices: (9..20).collect(),
        ..ten
    };
    let report = assess_train_sufficiency(&spectrum, &nine, &config);
    assert_eq!(report.state, TrainSufficiencyState::Insufficient);
    assert!(report
        .reason_codes
        .contains(&"train_too_few_points".to_string()));
}

#[test]
fn a_narrow_training_band_is_insufficient() {
    let spectrum = spectrum(40);
    // A high-tail split holds out 90 % of the points and keeps a narrow
    // low-frequency band.
    let plan = plan(40, SplitScheme::HighTail, 0.9);
    let report = assess_train_sufficiency(&spectrum, &plan, &TrainSufficiencyConfig::default());
    assert_eq!(report.state, TrainSufficiencyState::Insufficient);
    assert!(report
        .reason_codes
        .contains(&"train_frequency_span_insufficient".to_string()));
}

#[test]
fn a_sparse_training_subset_is_insufficient() {
    let spectrum = spectrum(200);
    // 5 % of 200 points over six decades is ~1.7 points per decade.
    let plan = plan(200, SplitScheme::RandomLogFrequency, 0.95);
    let report = assess_train_sufficiency(&spectrum, &plan, &TrainSufficiencyConfig::default());
    assert_eq!(report.state, TrainSufficiencyState::Insufficient);
    assert!(report
        .reason_codes
        .contains(&"train_density_insufficient".to_string()));
}

#[test]
fn a_non_disjoint_plan_is_rejected() {
    let spectrum = spectrum(20);
    let plan = FrequencySplitPlan {
        scheme: SplitScheme::Interleaved,
        fraction_bits: 0.2f64.to_bits(),
        seed: 0,
        train_indices: vec![0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11],
        test_indices: vec![9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19],
        split_hash: "overlap".to_string(),
    };
    let report = assess_train_sufficiency(&spectrum, &plan, &TrainSufficiencyConfig::default());
    assert!(!report.disjoint);
    assert!(report
        .reason_codes
        .contains(&"split_not_disjoint".to_string()));
    assert_eq!(report.state, TrainSufficiencyState::Insufficient);
}

#[test]
fn the_parameter_ratio_only_downgrades() {
    let spectrum = spectrum(40);
    let config = TrainSufficiencyConfig::default();
    let plan = plan(40, SplitScheme::Interleaved, 0.2);
    let mut report = assess_train_sufficiency(&spectrum, &plan, &config);
    assert_eq!(report.state, TrainSufficiencyState::Sufficient);

    // 32 train points and 9 parameters: the 4-points-per-parameter guideline
    // needs 36, so the subset is downgraded to marginal but still usable.
    apply_parameter_ratio(&mut report, 9, &config);
    assert_eq!(report.state, TrainSufficiencyState::Marginal);
    assert!(report.is_usable());
    assert!(report
        .reason_codes
        .contains(&"train_parameter_ratio_insufficient".to_string()));

    // Re-applying with a small model never changes a sufficient subset.
    let mut report = assess_train_sufficiency(&spectrum, &plan, &config);
    apply_parameter_ratio(&mut report, 2, &config);
    assert_eq!(report.state, TrainSufficiencyState::Sufficient);

    // The clause never turns a structurally insufficient subset into another
    // state and never adds a reason there.
    let sparse = FrequencySplitPlan::new(200, SplitScheme::RandomLogFrequency, 0.95).unwrap();
    let mut report = assess_train_sufficiency(&spectrum, &sparse, &config);
    let before = report.state;
    apply_parameter_ratio(&mut report, 11, &config);
    assert_eq!(report.state, before);
}

#[test]
fn the_report_round_trips_through_json() {
    let spectrum = spectrum(60);
    let plan = plan(60, SplitScheme::RandomLogFrequency, 0.2);
    let report = assess_train_sufficiency(&spectrum, &plan, &TrainSufficiencyConfig::default());
    let text = serde_json::to_string(&report).expect("serialize");
    let back: eis_fit::quality::TrainSufficiencyReport =
        serde_json::from_str(&text).expect("deserialize");
    assert_eq!(report, back);
    assert!(text.contains("\"state\":\"sufficient\""));
}
