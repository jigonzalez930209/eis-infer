//! Deterministic Sobol sequence with a seeded digital shift.
//!
//! The sequence is a base-2 `(t, m, s)`-net. The digital shift is an XOR with
//! a per-dimension 32-bit word drawn from `ChaCha8Rng`; it preserves the net
//! structure while making the configured seed meaningful. Integer operations
//! only: the same seed and dimension count give the same points.

use rand::{RngCore, SeedableRng};
use rand_chacha::ChaCha8Rng;

use super::sobol_table::{MAX_DIMENSIONS, ROWS};

/// Domain tag that separates the Sobol stream from the other strategies.
const DOMAIN_TAG: u64 = 0x534f_424f_4c5f_0001;

/// Number of representable Sobol points before the 32-bit state repeats.
const PERIOD_BITS: usize = 32;

/// Generates `count` Sobol points in the unit hypercube.
///
/// Dimensions above [`MAX_DIMENSIONS`] fall back to the deterministic Halton
/// sequence, because the checked-in polynomial table stops at 32. The result
/// is always in `[0, 1)` and has `count` rows, each with `dimensions` columns.
pub(super) fn sobol(count: usize, dimensions: usize, seed: u64) -> Vec<Vec<f64>> {
    if dimensions > MAX_DIMENSIONS {
        // The fallback keeps the API total instead of panicking on a large
        // `--max-elements` request.
        return super::halton(count, dimensions, seed);
    }
    let shift = digital_shift(dimensions, seed);
    sobol_sequence(count, dimensions, Some(&shift))
}

/// Builds the first `count` points with an optional digital shift.
///
/// `shift` has one 32-bit word per dimension; `None` exposes the unshifted
/// sequence for golden-value tests. The sequence is indexed from 1, so the
/// first point is `(0.5, 0.5, ...)`.
pub(super) fn sobol_sequence(
    count: usize,
    dimensions: usize,
    shift: Option<&[u32]>,
) -> Vec<Vec<f64>> {
    sobol_sequence_from(1, count, dimensions, shift)
}

/// Test-only unshifted block that starts at index 0, where the `(t, m, s)`-net
/// stratification property is defined.
#[cfg(test)]
pub(super) fn sobol_reference_block(count: usize, dimensions: usize) -> Vec<Vec<f64>> {
    sobol_sequence_from(0, count, dimensions, None)
}

/// Builds `count` points starting at `start`.
///
/// Index 0 is the all-zero point; production skips it so the log transform
/// never starts exactly at a parameter bound. The shift is applied after the
/// Gray-code update and preserves the net structure.
fn sobol_sequence_from(
    start: usize,
    count: usize,
    dimensions: usize,
    shift: Option<&[u32]>,
) -> Vec<Vec<f64>> {
    if count == 0 || dimensions == 0 || dimensions > MAX_DIMENSIONS {
        return Vec::new();
    }
    debug_assert!(shift.is_none_or(|words| words.len() == dimensions));

    let directions = (1..=dimensions).map(direction_numbers).collect::<Vec<_>>();
    let mut state = vec![0u32; dimensions];
    let mut points = Vec::with_capacity(count);
    for step in 0..count {
        let index = start + step;
        if index == 0 {
            points.push(vec![0.0; dimensions]);
            continue;
        }
        let bit = index.trailing_zeros() as usize;
        if bit >= PERIOD_BITS {
            // The 32-bit generator repeats after 2^32 points; stop instead of
            // emitting a duplicate cycle.
            break;
        }
        for (dimension, direction) in directions.iter().enumerate() {
            state[dimension] ^= direction[bit];
        }
        let point = state
            .iter()
            .enumerate()
            .map(|(dimension, value)| {
                let value = match shift {
                    Some(words) => value ^ words[dimension],
                    None => *value,
                };
                f64::from(value) / 4_294_967_296.0
            })
            .collect();
        points.push(point);
    }
    points
}

/// Rebuilds the 32 direction numbers of one dimension.
///
/// Dimension 1 is the van der Corput sequence; the other dimensions use the
/// Joe–Kuo polynomial row and the standard recurrence.
fn direction_numbers(dimension: usize) -> [u32; PERIOD_BITS] {
    let mut values = [0u32; PERIOD_BITS];
    if dimension == 1 {
        for (index, value) in values.iter_mut().enumerate() {
            *value = 1u32 << (PERIOD_BITS - 1 - index);
        }
        return values;
    }

    let row = &ROWS[dimension - 2];
    let degree = row.initial.len();
    for (index, value) in values.iter_mut().take(degree).enumerate() {
        *value = row.initial[index] << (PERIOD_BITS - 1 - index);
    }
    for index in degree..PERIOD_BITS {
        let mut value = values[index - degree] ^ (values[index - degree] >> degree);
        for coefficient in 1..degree {
            if (row.coefficient >> (degree - 1 - coefficient)) & 1 == 1 {
                value ^= values[index - coefficient];
            }
        }
        values[index] = value;
    }
    values
}

/// Draws one 32-bit digital-shift word per dimension.
fn digital_shift(dimensions: usize, seed: u64) -> Vec<u32> {
    let mut rng = ChaCha8Rng::seed_from_u64(seed ^ DOMAIN_TAG);
    (0..dimensions).map(|_| rng.next_u32()).collect()
}
