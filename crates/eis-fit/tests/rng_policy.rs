//! Determinism tests of the central seed policy.

use eis_fit::rng_policy::{
    derive_seed, start_seed, SeedPolicy, CONFIRMATION_SEEDS, CRITICAL_SEEDS,
};

#[test]
fn derivation_is_pure_and_context_sensitive() {
    let a = derive_seed(42, "spectrum-a", "R0-p(R1,CPE1)", 7, "start");
    let b = derive_seed(42, "spectrum-a", "R0-p(R1,CPE1)", 7, "start");
    assert_eq!(a, b);
    assert_ne!(
        a,
        derive_seed(42, "spectrum-b", "R0-p(R1,CPE1)", 7, "start")
    );
    assert_ne!(a, derive_seed(42, "spectrum-a", "R0-p(R1,C1)", 7, "start"));
    assert_ne!(
        a,
        derive_seed(42, "spectrum-a", "R0-p(R1,CPE1)", 8, "start")
    );
    assert_ne!(
        a,
        derive_seed(43, "spectrum-a", "R0-p(R1,CPE1)", 7, "start")
    );
}

#[test]
fn root_stream_preserves_the_frozen_seed() {
    assert_eq!(start_seed(SeedPolicy::RootStream, 42, "s", "c", 9), 42);
    let derived = start_seed(SeedPolicy::PerStart, 42, "s", "c", 9);
    assert_ne!(derived, 42);
    assert_eq!(derived, derive_seed(42, "s", "c", 9, "start"));
}

#[test]
fn official_seed_sets_are_ordered_and_unique() {
    assert_eq!(CONFIRMATION_SEEDS, [42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]);
    assert_eq!(CRITICAL_SEEDS.len(), 20);
    assert_eq!(CRITICAL_SEEDS[0], 42);
    let mut sorted = CRITICAL_SEEDS.to_vec();
    sorted.sort_unstable();
    sorted.dedup();
    assert_eq!(sorted.len(), CRITICAL_SEEDS.len());
}
