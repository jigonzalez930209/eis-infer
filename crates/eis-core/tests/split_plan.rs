//! Tests of the frequency split plan.

use eis_core::{FrequencySplitPlan, SplitScheme};

#[test]
fn every_scheme_is_disjoint_and_non_empty() {
    for scheme in [
        SplitScheme::Interleaved,
        SplitScheme::Block,
        SplitScheme::HighTail,
        SplitScheme::LowTail,
    ] {
        let plan = FrequencySplitPlan::new(41, scheme, 0.2).unwrap();
        assert!(plan.is_disjoint(), "{scheme:?}");
        assert!(!plan.train_indices.is_empty());
        assert!(!plan.test_indices.is_empty());
        assert!((plan.test_fraction() - 0.2).abs() < 0.1);
    }
}

#[test]
fn the_hash_is_deterministic() {
    let first = FrequencySplitPlan::new(41, SplitScheme::Block, 0.2).unwrap();
    let second = FrequencySplitPlan::new(41, SplitScheme::Block, 0.2).unwrap();
    assert_eq!(first.split_hash, second.split_hash);
    assert_eq!(first, second);
}

#[test]
fn invalid_plans_are_rejected() {
    assert!(FrequencySplitPlan::new(2, SplitScheme::Block, 0.2).is_err());
    assert!(FrequencySplitPlan::new(41, SplitScheme::Block, 0.0).is_err());
    assert!(FrequencySplitPlan::new(41, SplitScheme::Block, 1.0).is_err());
}

#[test]
fn serialization_round_trips() {
    let plan = FrequencySplitPlan::new(41, SplitScheme::HighTail, 0.2).unwrap();
    let json = serde_json::to_string(&plan).unwrap();
    let parsed: FrequencySplitPlan = serde_json::from_str(&json).unwrap();
    assert_eq!(parsed, plan);
    assert!(parsed.is_disjoint());
}

#[test]
fn random_log_frequency_is_seeded_and_deterministic() {
    let first = FrequencySplitPlan::with_seed(41, SplitScheme::RandomLogFrequency, 0.2, 7).unwrap();
    let again = FrequencySplitPlan::with_seed(41, SplitScheme::RandomLogFrequency, 0.2, 7).unwrap();
    assert_eq!(first, again);
    assert!(first.is_disjoint());
    assert_eq!(first.test_indices.len(), 8);
    let other = FrequencySplitPlan::with_seed(41, SplitScheme::RandomLogFrequency, 0.2, 8).unwrap();
    assert_ne!(first.test_indices, other.test_indices);
    assert_ne!(first.split_hash, other.split_hash);
}

#[test]
fn the_seed_is_ignored_by_the_geometric_schemes() {
    let default = FrequencySplitPlan::new(41, SplitScheme::Block, 0.2).unwrap();
    let seeded = FrequencySplitPlan::with_seed(41, SplitScheme::Block, 0.2, 99).unwrap();
    assert_eq!(default.split_hash, seeded.split_hash);
    assert_eq!(default.test_indices, seeded.test_indices);
}

#[test]
fn leave_one_decade_out_holds_a_single_populated_decade() {
    let frequencies = (0..70)
        .map(|index| 10f64.powf(-2.0 + 7.0 * index as f64 / 69.0))
        .collect::<Vec<_>>();
    let plan =
        FrequencySplitPlan::from_frequencies(&frequencies, SplitScheme::LeaveOneDecadeOut, 0.2, 0)
            .unwrap();
    assert!(plan.is_disjoint());
    let decades = plan
        .test_indices
        .iter()
        .map(|index| frequencies[*index].log10().floor() as i32)
        .collect::<std::collections::BTreeSet<_>>();
    assert_eq!(decades.len(), 1);
    assert_eq!(plan.seed, 0);

    let other =
        FrequencySplitPlan::from_frequencies(&frequencies, SplitScheme::LeaveOneDecadeOut, 0.2, 1)
            .unwrap();
    assert_ne!(plan.test_indices, other.test_indices);
    assert_ne!(plan.split_hash, other.split_hash);
}

#[test]
fn frequency_aware_construction_delegates_for_the_other_schemes() {
    let frequencies = (0..41)
        .map(|index| 10f64.powf(-2.0 + 4.0 * index as f64 / 40.0))
        .collect::<Vec<_>>();
    let from_frequencies =
        FrequencySplitPlan::from_frequencies(&frequencies, SplitScheme::Block, 0.2, 3).unwrap();
    let by_count = FrequencySplitPlan::with_seed(41, SplitScheme::Block, 0.2, 3).unwrap();
    assert_eq!(from_frequencies, by_count);
}

#[test]
fn leave_one_decade_out_rejects_invalid_frequencies() {
    let mut frequencies = (0..20)
        .map(|index| 10f64.powf(index as f64 / 2.0))
        .collect::<Vec<_>>();
    frequencies[3] = 0.0;
    assert!(FrequencySplitPlan::from_frequencies(
        &frequencies,
        SplitScheme::LeaveOneDecadeOut,
        0.2,
        0
    )
    .is_err());
    frequencies[3] = f64::NAN;
    assert!(FrequencySplitPlan::from_frequencies(
        &frequencies,
        SplitScheme::LeaveOneDecadeOut,
        0.2,
        0
    )
    .is_err());
}

#[test]
fn a_short_spectrum_still_gets_a_plan() {
    // The sufficiency of the training subset is judged downstream
    // (`assess_train_sufficiency`), not by refusing the split.
    let plan = FrequencySplitPlan::new(9, SplitScheme::Interleaved, 0.2).unwrap();
    assert_eq!(plan.train_indices.len() + plan.test_indices.len(), 9);
    assert!(!plan.test_indices.is_empty() && !plan.train_indices.is_empty());
}
