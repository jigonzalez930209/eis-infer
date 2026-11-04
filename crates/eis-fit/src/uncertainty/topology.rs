//! Topology-switching residual bootstrap.
//!
//! The standard bootstrap holds the circuit fixed and reports parameter
//! distributions. This diagnostic resamples the residuals of a reference fit
//! and refits every supplied candidate topology on each synthetic spectrum.
//! The output is the distribution of winning topologies, not a calibrated
//! probability.

use super::UncertaintyConfig;
use crate::fitting::{fit_circuit, FitConfig, FitResult};
use eis_core::{Circuit, ParameterOrder, Point, Spectrum};
use rand::{Rng, SeedableRng};
use rand_chacha::ChaCha8Rng;
use rayon::prelude::*;
use serde::{Deserialize, Serialize};
use std::collections::BTreeMap;

/// One candidate topology with its ranges and nominal parameters.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct TopologyCandidate {
    /// Human-readable candidate name.
    pub name: String,
    /// Candidate circuit.
    pub circuit: Circuit,
    /// Per-parameter `(lower, upper)` bounds in natural units.
    pub ranges: Vec<(f64, f64)>,
    /// Starting parameters in depth-first parameter order.
    pub nominal: Vec<f64>,
}

/// Distribution of winning topologies across residual-bootstrap samples.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct TopologyBootstrapReport {
    /// Requested bootstrap samples.
    pub requested: usize,
    /// Samples where at least one candidate produced a converged fit.
    pub successful: usize,
    /// Candidate names in input order.
    pub candidates: Vec<String>,
    /// Number of samples won by each candidate.
    pub winner_counts: BTreeMap<String, usize>,
    /// `winner_counts / successful`; empty when no sample succeeded.
    pub winner_fractions: BTreeMap<String, f64>,
    pub warnings: Vec<String>,
    /// Descriptive note; the report is not a calibrated probability.
    pub note: String,
}

/// Runs a topology-switching residual bootstrap.
///
/// Residuals are taken from the candidate at `reference_index`, resampled with
/// replacement and added to its fitted response. Each synthetic spectrum is
/// fitted once per candidate from that candidate's nominal parameters. The
/// winning topology is the lowest AICc among the converged fits.
///
/// # Errors
///
/// Fails when `candidates` is empty, `reference_index` is out of bounds, or a
/// candidate's ranges/nominal parameters do not match its circuit.
pub fn topology_bootstrap(
    spectrum: &Spectrum,
    candidates: &[TopologyCandidate],
    reference_index: usize,
    config: &UncertaintyConfig,
) -> anyhow::Result<TopologyBootstrapReport> {
    anyhow::ensure!(!candidates.is_empty(), "no candidate topologies supplied");
    anyhow::ensure!(
        reference_index < candidates.len(),
        "reference index {} out of bounds for {} candidates",
        reference_index,
        candidates.len()
    );
    for candidate in candidates {
        anyhow::ensure!(
            candidate.ranges.len() == candidate.circuit.param_count(),
            "candidate {} has {} ranges for {} parameters",
            candidate.name,
            candidate.ranges.len(),
            candidate.circuit.param_count()
        );
        anyhow::ensure!(
            candidate.nominal.len() == candidate.circuit.param_count(),
            "candidate {} has {} nominal parameters for {} parameters",
            candidate.name,
            candidate.nominal.len(),
            candidate.circuit.param_count()
        );
    }

    let mut points = spectrum.points.clone();
    points.sort_by(|left, right| left.frequency_hz.total_cmp(&right.frequency_hz));
    let reference = &candidates[reference_index];
    let fitted = points
        .iter()
        .map(|point| {
            reference
                .circuit
                .impedance(point.frequency_hz, &reference.nominal)
        })
        .collect::<Vec<_>>();
    let residuals = points
        .iter()
        .zip(&fitted)
        .map(|(point, fit)| point.z() - fit)
        .collect::<Vec<_>>();
    let samples = if config.bootstrap_samples == 0 {
        Vec::new()
    } else {
        (0..config.bootstrap_samples)
            .into_par_iter()
            .filter_map(|sample| {
                let mut rng = ChaCha8Rng::seed_from_u64(
                    config.seed ^ (sample as u64).wrapping_mul(0x9e37_79b9_7f4a_7c15),
                );
                let resampled = (0..points.len())
                    .map(|index| {
                        let donor = rng.gen_range(0..points.len());
                        let z = fitted[index] + residuals[donor];
                        Point {
                            frequency_hz: points[index].frequency_hz,
                            z_re: z.re,
                            z_im: z.im,
                        }
                    })
                    .collect::<Vec<_>>();
                let synthetic = Spectrum::new(resampled).ok()?;
                let winner = candidates
                    .iter()
                    .filter_map(|candidate| {
                        let fit_config = FitConfig {
                            multistarts: 1,
                            initial_guesses: vec![ParameterOrder::from_values(
                                candidate.nominal.clone(),
                            )],
                            seed: rng.gen(),
                            max_evaluations: 20_000,
                            weighting: config.weighting,
                            modulus_floor_ohm: config.modulus_floor_ohm,
                            robust: config.robust,
                            ..FitConfig::default()
                        };
                        let fit = fit_circuit(
                            &synthetic,
                            &candidate.circuit,
                            &candidate.ranges,
                            &fit_config,
                        )
                        .ok()?;
                        if !fit.converged {
                            return None;
                        }
                        Some((aicc(&fit, points.len()), candidate.name.clone()))
                    })
                    .min_by(|left, right| {
                        left.0
                            .total_cmp(&right.0)
                            .then_with(|| left.1.cmp(&right.1))
                    })
                    .map(|(_, name)| name)?;
                Some(winner)
            })
            .collect::<Vec<_>>()
    };

    let successful = samples.len();
    let mut winner_counts: BTreeMap<String, usize> = BTreeMap::new();
    for winner in &samples {
        *winner_counts.entry(winner.clone()).or_default() += 1;
    }
    let winner_fractions = winner_counts
        .iter()
        .map(|(name, count)| {
            (
                name.clone(),
                if successful == 0 {
                    0.0
                } else {
                    *count as f64 / successful as f64
                },
            )
        })
        .collect();
    let mut warnings = Vec::new();
    if successful * 2 < config.bootstrap_samples {
        warnings.push(format!(
            "only {successful} of {} topology-bootstrap samples converged",
            config.bootstrap_samples
        ));
    }
    if successful == 0 {
        warnings.push("no candidate topology converged in any sample".to_string());
    }
    Ok(TopologyBootstrapReport {
        requested: config.bootstrap_samples,
        successful,
        candidates: candidates
            .iter()
            .map(|candidate| candidate.name.clone())
            .collect(),
        winner_counts,
        winner_fractions,
        warnings,
        note: "Residual-bootstrap distribution of winning topologies; descriptive, not a calibrated probability."
            .to_string(),
    })
}

/// AICc from the fit RSS and the number of free parameters.
fn aicc(fit: &FitResult, points: usize) -> f64 {
    let n = (2 * points) as f64;
    let k = fit.parameters.len() as f64;
    if !fit.rss.is_finite() || fit.rss <= 0.0 || n <= k + 1.0 {
        return f64::INFINITY;
    }
    n * (fit.rss / n).ln() + 2.0 * k + 2.0 * k * (k + 1.0) / (n - k - 1.0)
}
