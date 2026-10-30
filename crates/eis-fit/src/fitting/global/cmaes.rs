//! Deterministic diagonal-covariance CMA-ES start generator.
//!
//! This is sep-CMA-ES, not full CMA-ES: the covariance matrix is diagonal, so
//! no Cholesky or eigendecomposition is needed. The population is evaluated
//! sequentially against the shared budget, and every proposal is returned in
//! optimizer coordinates for the normal screening and LM refinement phases.

use super::{copy_fixed, cost, normal, U_BOUND};
use crate::fitting::lm::Problem;
use rand::SeedableRng;
use rand_chacha::ChaCha8Rng;

/// Domain tag that separates the CMA-ES stream from the other strategies.
const DOMAIN_TAG: u64 = 0x434d_415f_4553_0001;

/// Lower and upper clamp of the global step size.
const SIGMA_RANGE: (f64, f64) = (1e-8, 1e3);

/// Lower and upper clamp of the diagonal covariance entries.
const VARIANCE_RANGE: (f64, f64) = (1e-12, 1e6);

/// Runs sep-CMA-ES and returns proposals in generation order.
///
/// Explicit seeds are kept first. The function stops as soon as the shared
/// evaluation budget is exhausted and never mutates a fixed coordinate.
#[allow(clippy::too_many_arguments)]
pub(super) fn cmaes_starts(
    problem: &mut Problem<'_>,
    seeds: &[Vec<f64>],
    count: usize,
    dimensions: usize,
    seed: u64,
    fixed: &[bool],
    base: &[f64],
) -> Vec<Vec<f64>> {
    if dimensions == 0 || count == 0 {
        return Vec::new();
    }
    let free = (0..dimensions)
        .filter(|index| !fixed.get(*index).copied().unwrap_or(false))
        .count();
    if free == 0 {
        return seeds.iter().take(count).cloned().collect();
    }

    let mut rng = ChaCha8Rng::seed_from_u64(seed ^ DOMAIN_TAG);
    let mut state = SepCma::new(base, fixed, dimensions);
    if let Some(first) = seeds.iter().find(|member| member.len() == dimensions) {
        state.mean.clone_from(first);
        copy_fixed(&mut state.mean, base, fixed);
    }

    let lambda = ((4.0 + 3.0 * (free as f64).ln()).floor() as usize).max(4);
    let mu = (lambda / 2).max(1);
    let weights = weights(mu);
    let mueff = 1.0 / weights.iter().map(|weight| weight * weight).sum::<f64>();
    let params = Params::new(free as f64, mueff);

    let mut proposals: Vec<Vec<f64>> = seeds
        .iter()
        .filter(|member| member.len() == dimensions)
        .take(count)
        .cloned()
        .collect();
    while proposals.len() < count {
        if problem.budget_exhausted() {
            break;
        }
        let candidates = state.ask(lambda, &mut rng, fixed, base);
        let mut scored = Vec::with_capacity(candidates.len());
        for candidate in candidates {
            if problem.budget_exhausted() {
                break;
            }
            let value = cost(problem, &candidate);
            scored.push((value, candidate));
        }
        if scored.is_empty() {
            break;
        }
        scored.sort_by(|left, right| left.0.total_cmp(&right.0));
        for (_, candidate) in &scored {
            if proposals.len() < count {
                proposals.push(candidate.clone());
            }
        }
        state.tell(&scored, &weights, &params, fixed, base);
    }
    proposals
}

/// One sep-CMA-ES state: mean, diagonal covariance and evolution paths.
struct SepCma {
    mean: Vec<f64>,
    variance: Vec<f64>,
    sigma: f64,
    path_sigma: Vec<f64>,
    path_c: Vec<f64>,
    generation: usize,
}

impl SepCma {
    /// Builds the state at the base point with unit variance on free axes.
    fn new(base: &[f64], fixed: &[bool], dimensions: usize) -> Self {
        let mean = (0..dimensions)
            .map(|index| base.get(index).copied().unwrap_or(0.0))
            .collect::<Vec<_>>();
        let variance = (0..dimensions)
            .map(|index| {
                if fixed.get(index).copied().unwrap_or(false) {
                    0.0
                } else {
                    1.0
                }
            })
            .collect();
        let mut state = Self {
            mean,
            variance,
            sigma: 1.0,
            path_sigma: vec![0.0; dimensions],
            path_c: vec![0.0; dimensions],
            generation: 0,
        };
        copy_fixed(&mut state.mean, base, fixed);
        state
    }

    /// Samples `lambda` candidates around the current mean.
    fn ask(
        &self,
        lambda: usize,
        rng: &mut ChaCha8Rng,
        fixed: &[bool],
        base: &[f64],
    ) -> Vec<Vec<f64>> {
        (0..lambda)
            .map(|_| {
                let mut candidate = self
                    .mean
                    .iter()
                    .zip(&self.variance)
                    .map(|(mean, variance)| {
                        (mean + self.sigma * variance.sqrt() * normal(rng)).clamp(-U_BOUND, U_BOUND)
                    })
                    .collect::<Vec<_>>();
                copy_fixed(&mut candidate, base, fixed);
                candidate
            })
            .collect()
    }

    /// Updates the mean, step size and diagonal covariance from the ranking.
    fn tell(
        &mut self,
        scored: &[(f64, Vec<f64>)],
        weights: &[f64],
        params: &Params,
        fixed: &[bool],
        base: &[f64],
    ) {
        let used = scored.len().min(weights.len());
        if used == 0 {
            return;
        }
        let mut weights = weights[..used].to_vec();
        let total = weights.iter().sum::<f64>();
        if total <= 0.0 {
            return;
        }
        for weight in &mut weights {
            *weight /= total;
        }
        let mueff = 1.0 / weights.iter().map(|weight| weight * weight).sum::<f64>();
        let old_mean = self.mean.clone();
        for dimension in 0..self.mean.len() {
            self.mean[dimension] = scored[..used]
                .iter()
                .zip(&weights)
                .map(|((_, candidate), weight)| weight * candidate[dimension])
                .sum();
        }
        copy_fixed(&mut self.mean, base, fixed);

        for (dimension, old) in old_mean.iter().enumerate() {
            if fixed.get(dimension).copied().unwrap_or(false) {
                self.variance[dimension] = 0.0;
                self.path_sigma[dimension] = 0.0;
                self.path_c[dimension] = 0.0;
                continue;
            }
            let step = (self.mean[dimension] - old) / self.sigma;
            self.path_sigma[dimension] = (1.0 - params.cs) * self.path_sigma[dimension]
                + (params.cs * (2.0 - params.cs) * mueff).sqrt() * step;
        }
        let norm = self
            .path_sigma
            .iter()
            .map(|value| value * value)
            .sum::<f64>()
            .sqrt();
        self.generation += 1;
        let free = self
            .variance
            .iter()
            .filter(|variance| **variance > 0.0)
            .count()
            .max(1) as f64;
        let denominator = (1.0 - (1.0 - params.cs).powi(2 * self.generation as i32)).sqrt();
        let hsig = if norm / denominator < (1.4 + 2.0 / (free + 1.0)) * params.chi {
            1.0
        } else {
            0.0
        };

        for (dimension, old) in old_mean.iter().enumerate() {
            if fixed.get(dimension).copied().unwrap_or(false) {
                continue;
            }
            let step = (self.mean[dimension] - old) / self.sigma;
            self.path_c[dimension] = (1.0 - params.cc) * self.path_c[dimension]
                + hsig * (params.cc * (2.0 - params.cc) * mueff).sqrt() * step;
            let rank_mu = scored[..used]
                .iter()
                .zip(&weights)
                .map(|((_, candidate), weight)| {
                    let delta = (candidate[dimension] - old) / self.sigma;
                    weight * delta * delta
                })
                .sum::<f64>();
            let path = self.path_c[dimension];
            let updated = (1.0 - params.c1 - params.cmu) * self.variance[dimension]
                + params.c1
                    * (path * path
                        + (1.0 - hsig) * params.cc * (2.0 - params.cc) * self.variance[dimension])
                + params.cmu * rank_mu;
            self.variance[dimension] = updated.clamp(VARIANCE_RANGE.0, VARIANCE_RANGE.1);
        }

        let factor = (params.cs / params.ds) * (norm / params.chi - 1.0);
        self.sigma = (self.sigma * factor.exp()).clamp(SIGMA_RANGE.0, SIGMA_RANGE.1);
    }
}

/// Standard CMA-ES constants for a given dimension and `mu_eff`.
struct Params {
    cs: f64,
    ds: f64,
    cc: f64,
    c1: f64,
    cmu: f64,
    chi: f64,
}

impl Params {
    /// Computes the constants exactly once per fit.
    fn new(dimensions: f64, mueff: f64) -> Self {
        let n = dimensions.max(1.0);
        let cs = (mueff + 2.0) / (n + mueff + 5.0);
        let ds = 1.0 + 2.0 * (((mueff - 1.0) / (n + 1.0)).sqrt() - 1.0).max(0.0) + cs;
        let cc = (4.0 + mueff / n) / (n + 4.0 + 2.0 * mueff / n);
        let c1 = 2.0 / ((n + 1.3).powi(2) + mueff);
        let cmu = (1.0 - c1).min(2.0 * (mueff - 2.0 + 1.0 / mueff) / ((n + 2.0).powi(2) + mueff));
        let chi = n.sqrt() * (1.0 - 1.0 / (4.0 * n) + 1.0 / (21.0 * n * n));
        Self {
            cs,
            ds,
            cc,
            c1,
            cmu,
            chi,
        }
    }
}

/// Positive, normalized log-rank weights.
fn weights(mu: usize) -> Vec<f64> {
    let raw = (0..mu)
        .map(|index| (mu as f64 + 0.5).ln() - ((index + 1) as f64).ln())
        .collect::<Vec<_>>();
    let total = raw.iter().sum::<f64>();
    raw.into_iter().map(|weight| weight / total).collect()
}
