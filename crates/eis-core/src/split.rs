//! Frequency split plans with explicit train/test indices.
//!
//! The plan is a pure data object: it does not read a spectrum or run the
//! engine. The caller must pass the train indices to every preprocessing,
//! DRT, candidate-generation and fitting step of a predictive experiment.

use serde::{Deserialize, Serialize};
use sha2::{Digest, Sha256};

/// Supported deterministic frequency-split schemes.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub enum SplitScheme {
    /// Every `1/fraction`-th point, evenly spaced.
    Interleaved,
    /// A contiguous block in the middle.
    Block,
    /// The highest-frequency tail.
    HighTail,
    /// The lowest-frequency tail.
    LowTail,
    /// A deterministic pseudo-random holdout over the stored index grid.
    ///
    /// The spectrum is expected to be log-spaced, so a uniform index draw is a
    /// random log-frequency holdout. The seed is part of the plan.
    RandomLogFrequency,
    /// Every point of one frequency decade is held out.
    ///
    /// The seed selects the decade from the populated decades. This scheme
    /// needs the frequencies, so build it with
    /// [`FrequencySplitPlan::from_frequencies`].
    LeaveOneDecadeOut,
}

impl SplitScheme {
    /// Stable lowercase name used in the hash and in reports.
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Interleaved => "interleaved",
            Self::Block => "block",
            Self::HighTail => "high_tail",
            Self::LowTail => "low_tail",
            Self::RandomLogFrequency => "random_log_frequency",
            Self::LeaveOneDecadeOut => "leave_one_decade_out",
        }
    }
}

/// One reproducible frequency split.
#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct FrequencySplitPlan {
    pub scheme: SplitScheme,
    pub fraction_bits: u64,
    /// Seed of the deterministic random-holdout scheme; zero for the
    /// geometric schemes.
    #[serde(default)]
    pub seed: u64,
    pub train_indices: Vec<usize>,
    pub test_indices: Vec<usize>,
    pub split_hash: String,
}

impl FrequencySplitPlan {
    /// Build a split plan from a point count, scheme and held-out fraction.
    ///
    /// `RandomLogFrequency` uses seed zero; use [`Self::with_seed`] to choose
    /// the holdout.
    ///
    /// # Errors
    ///
    /// Returns an error when fewer than 10 points are available, when the
    /// fraction is not strictly between 0 and 1, or when the resulting
    /// training or test set would be empty.
    pub fn new(point_count: usize, scheme: SplitScheme, fraction: f64) -> Result<Self, String> {
        Self::with_seed(point_count, scheme, fraction, 0)
    }

    /// Build a split plan with an explicit random-holdout seed.
    ///
    /// The seed only affects `RandomLogFrequency`; the geometric schemes
    /// ignore it and keep their historical hashes.
    ///
    /// # Errors
    ///
    /// Same conditions as [`Self::new`].
    pub fn with_seed(
        point_count: usize,
        scheme: SplitScheme,
        fraction: f64,
        seed: u64,
    ) -> Result<Self, String> {
        if point_count < 10 {
            return Err("a frequency split needs at least 10 points".to_string());
        }
        if !(0.0 < fraction && fraction < 1.0) {
            return Err("the held-out fraction must be in (0, 1)".to_string());
        }
        let width = ((fraction * point_count as f64).round() as usize).max(2);
        if width >= point_count {
            return Err("the held-out fraction leaves no training points".to_string());
        }
        let test = match scheme {
            SplitScheme::Interleaved => {
                let step = ((1.0 / fraction).round() as usize).max(2);
                (0..point_count).step_by(step).collect::<Vec<_>>()
            }
            SplitScheme::Block => {
                let start = (point_count - width) / 2;
                (start..start + width).collect()
            }
            SplitScheme::HighTail => (point_count - width..point_count).collect(),
            SplitScheme::LowTail => (0..width).collect(),
            SplitScheme::RandomLogFrequency => random_holdout(point_count, width, seed),
            SplitScheme::LeaveOneDecadeOut => {
                return Err(
                    "leave-one-decade-out needs the frequencies; use from_frequencies".to_string(),
                )
            }
        };
        Self::from_test(point_count, scheme, fraction, seed, test)
    }

    /// Build a split plan from the measured frequencies.
    ///
    /// The geometric and random schemes ignore the frequencies and delegate to
    /// [`Self::with_seed`]. `LeaveOneDecadeOut` groups the points by their
    /// `floor(log10 f)` decade and holds out the decade selected by
    /// `seed % populated_decades`; `fraction` is stored but not used by that
    /// scheme.
    ///
    /// # Errors
    ///
    /// Fails when there are fewer than 10 points, when a frequency is not
    /// finite and positive, or when the resulting train or test set is empty.
    pub fn from_frequencies(
        frequencies_hz: &[f64],
        scheme: SplitScheme,
        fraction: f64,
        seed: u64,
    ) -> Result<Self, String> {
        if scheme != SplitScheme::LeaveOneDecadeOut {
            return Self::with_seed(frequencies_hz.len(), scheme, fraction, seed);
        }
        if frequencies_hz.len() < 10 {
            return Err("a frequency split needs at least 10 points".to_string());
        }
        if !(0.0 < fraction && fraction < 1.0) {
            return Err("the held-out fraction must be in (0, 1)".to_string());
        }
        let mut decades: std::collections::BTreeMap<i32, Vec<usize>> =
            std::collections::BTreeMap::new();
        for (index, frequency) in frequencies_hz.iter().enumerate() {
            if !frequency.is_finite() || *frequency <= 0.0 {
                return Err("frequencies must be finite and positive".to_string());
            }
            decades
                .entry(frequency.log10().floor() as i32)
                .or_default()
                .push(index);
        }
        if decades.is_empty() {
            return Err("no frequency decade is populated".to_string());
        }
        let selected = (seed % decades.len() as u64) as usize;
        let test = decades
            .into_values()
            .nth(selected)
            .ok_or_else(|| "the selected frequency decade is empty".to_string())?;
        Self::from_test(frequencies_hz.len(), scheme, fraction, seed, test)
    }

    fn from_test(
        point_count: usize,
        scheme: SplitScheme,
        fraction: f64,
        seed: u64,
        test: Vec<usize>,
    ) -> Result<Self, String> {
        let test_set = test
            .iter()
            .copied()
            .collect::<std::collections::HashSet<_>>();
        let train = (0..point_count)
            .filter(|index| !test_set.contains(index))
            .collect::<Vec<_>>();
        if train.is_empty() || test.is_empty() {
            return Err("the split produced an empty train or test set".to_string());
        }
        let fraction_bits = fraction.to_bits();
        let mut hasher = Sha256::new();
        hasher.update(scheme.as_str().as_bytes());
        hasher.update(fraction_bits.to_le_bytes());
        if matches!(
            scheme,
            SplitScheme::RandomLogFrequency | SplitScheme::LeaveOneDecadeOut
        ) {
            hasher.update(seed.to_le_bytes());
        }
        for index in &train {
            hasher.update(index.to_le_bytes());
        }
        hasher.update(b"|");
        for index in &test {
            hasher.update(index.to_le_bytes());
        }
        let split_hash = format!("{:x}", hasher.finalize());
        Ok(Self {
            scheme,
            fraction_bits,
            seed,
            train_indices: train,
            test_indices: test,
            split_hash,
        })
    }

    /// True when no index appears in both sets.
    pub fn is_disjoint(&self) -> bool {
        let test = self
            .test_indices
            .iter()
            .copied()
            .collect::<std::collections::HashSet<_>>();
        self.train_indices.iter().all(|index| !test.contains(index))
    }

    /// Fraction of all points reserved for test.
    pub fn test_fraction(&self) -> f64 {
        let total = self.train_indices.len() + self.test_indices.len();
        if total == 0 {
            0.0
        } else {
            self.test_indices.len() as f64 / total as f64
        }
    }
}

/// Deterministic uniform holdout over the stored index grid.
fn random_holdout(point_count: usize, width: usize, seed: u64) -> Vec<usize> {
    let mut rng = SplitMix64::new(seed);
    let mut indices = (0..point_count).collect::<Vec<_>>();
    for position in 0..width {
        let swap = position + rng.below(point_count - position);
        indices.swap(position, swap);
    }
    let mut test = indices[..width].to_vec();
    test.sort_unstable();
    test
}

/// Small deterministic PRNG; no extra dependency for one split scheme.
struct SplitMix64 {
    state: u64,
}

impl SplitMix64 {
    fn new(seed: u64) -> Self {
        Self { state: seed }
    }

    fn next(&mut self) -> u64 {
        self.state = self.state.wrapping_add(0x9E37_79B9_7F4A_7C15);
        let mut value = self.state;
        value = (value ^ (value >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
        value = (value ^ (value >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
        value ^ (value >> 31)
    }

    fn below(&mut self, bound: usize) -> usize {
        (self.next() % bound as u64) as usize
    }
}
