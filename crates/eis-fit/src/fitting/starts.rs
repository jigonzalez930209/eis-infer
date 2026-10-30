//! Deterministic quasi-random multistart generators.
//!
//! The frozen production strategy is the independent log-uniform stream in
//! `mod.rs`; this module only backs the research alternatives. All sequences
//! are deterministic from the configured seed and dimension count.

mod sobol;
mod sobol_table;

#[cfg(test)]
mod tests;

use crate::fitting::config::StartStrategy;

/// Generates `count` points in the unit hypercube for a research strategy.
///
/// `LogUniform` is handled by the caller because it uses the frozen random
/// stream. The returned points are in `[0, 1)`.
pub(crate) fn unit_points(
    strategy: StartStrategy,
    count: usize,
    dimensions: usize,
    seed: u64,
) -> Vec<Vec<f64>> {
    match strategy {
        StartStrategy::LogUniform => Vec::new(),
        StartStrategy::LatinHypercube => latin_hypercube(count, dimensions, seed),
        StartStrategy::Halton => halton(count, dimensions, seed),
        StartStrategy::Sobol => sobol::sobol(count, dimensions, seed),
        StartStrategy::DifferentialEvolution => Vec::new(),
        StartStrategy::BasinHopping => Vec::new(),
        StartStrategy::CmaEs => Vec::new(),
    }
}

fn latin_hypercube(count: usize, dimensions: usize, seed: u64) -> Vec<Vec<f64>> {
    if count == 0 || dimensions == 0 {
        return Vec::new();
    }
    use rand::seq::SliceRandom;
    use rand::{Rng, SeedableRng};
    use rand_chacha::ChaCha8Rng;

    let mut rng = ChaCha8Rng::seed_from_u64(seed);
    let mut columns = Vec::with_capacity(dimensions);
    for _ in 0..dimensions {
        let mut values = (0..count)
            .map(|index| (index as f64 + rng.gen::<f64>()) / count as f64)
            .collect::<Vec<_>>();
        values.shuffle(&mut rng);
        columns.push(values);
    }
    (0..count)
        .map(|row| columns.iter().map(|column| column[row]).collect())
        .collect()
}

fn halton(count: usize, dimensions: usize, seed: u64) -> Vec<Vec<f64>> {
    if count == 0 || dimensions == 0 {
        return Vec::new();
    }
    const BASES: [u32; 16] = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53];
    let offset = seed % 1_000;
    (1..=count as u64)
        .map(|index| {
            let index = index + offset;
            (0..dimensions)
                .map(|dimension| radical_inverse(index, BASES[dimension % BASES.len()]))
                .collect()
        })
        .collect()
}

fn radical_inverse(mut index: u64, base: u32) -> f64 {
    let mut result = 0.0;
    let mut factor = 1.0 / base as f64;
    while index > 0 {
        result += factor * (index % base as u64) as f64;
        index /= base as u64;
        factor /= base as f64;
    }
    result
}
