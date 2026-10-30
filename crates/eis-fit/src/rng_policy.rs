//! Central seed policy for deterministic multistart fitting.
//!
//! The legacy path draws every start from one `ChaCha8` stream seeded with the
//! root seed. The opt-in derived path gives each start its own stream derived
//! from `(root seed, spectrum id, candidate id, start index, phase)`. The
//! derivation is a documented SplitMix64 fold, so it is stable across
//! platforms and independent of thread scheduling.

use serde::{Deserialize, Serialize};

/// Official 11-seed confirmation set.
pub const CONFIRMATION_SEEDS: [u64; 11] = [42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10];

/// Official 20-seed set for critical spectra.
pub const CRITICAL_SEEDS: [u64; 20] = [
    42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19,
];

/// Whether starts share one stream or receive derived streams.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum SeedPolicy {
    /// One stream from the root seed, preserving the frozen initial sequence.
    #[default]
    RootStream,
    /// One derived stream per start.
    PerStart,
}

/// Stable SplitMix64 finaliser.
fn splitmix64(mut value: u64) -> u64 {
    value = value.wrapping_add(0x9e37_79b9_7f4a_7c15);
    value = (value ^ (value >> 30)).wrapping_mul(0xbf58_476d_1ce4_e5b9);
    value = (value ^ (value >> 27)).wrapping_mul(0x94d0_49bb_1331_11eb);
    value ^ (value >> 31)
}

/// Derives one start seed from the root and the start context.
///
/// The result is a pure function of the five inputs: two runs with the same
/// inputs produce the same seed regardless of thread count or scheduling.
pub fn derive_seed(
    root: u64,
    spectrum_id: &str,
    candidate_id: &str,
    start_index: usize,
    phase: &str,
) -> u64 {
    let mut hash = splitmix64(root);
    for byte in spectrum_id
        .bytes()
        .chain(candidate_id.bytes())
        .chain(phase.bytes())
    {
        hash = splitmix64(hash ^ u64::from(byte));
    }
    splitmix64(hash ^ start_index as u64)
}

/// Returns the seed a start uses under the selected policy.
///
/// Under [`SeedPolicy::RootStream`] every start reports the root seed because
/// that is the stream that actually generated the sequence. Under
/// [`SeedPolicy::PerStart`] the result is the derived per-start seed.
pub fn start_seed(
    policy: SeedPolicy,
    root: u64,
    spectrum_id: &str,
    candidate_id: &str,
    start_index: usize,
) -> u64 {
    match policy {
        SeedPolicy::RootStream => root,
        SeedPolicy::PerStart => derive_seed(root, spectrum_id, candidate_id, start_index, "start"),
    }
}
