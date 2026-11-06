//! Nonlinear fitting of equivalent circuits with a two-phase multistart and
//! local Levenberg-Marquardt refinement.
//!
//! The multistart runs in two phases: a **screening** phase refines every
//! start for a few iterations, so the basins are ranked cheaply, and a
//! **refinement** phase deepens the best ones with the full iteration
//! budget. The Jacobian is analytic, so a Levenberg-Marquardt iteration
//! evaluates the objective twice instead of `k + 2` times
//!.

mod basins;
mod certification;
mod config;
mod diagnostics;
mod global;
mod jacobian;
mod lm;
mod ranges;
mod report;
mod starts;
mod trust;
mod widen;

pub use basins::{BasinClustering, BasinSummary, BasinThresholdCount};
pub use certification::{certify_fit, CertificationConfig, CertificationStatus, FitCertification};
pub use config::{FitConfig, RobustLoss, StartStrategy};
pub use diagnostics::{FitDiagnostics, StartSummary};
pub use ranges::data_ranges;

#[cfg(test)]
mod tests;

use crate::rng_policy::{start_seed, SeedPolicy};
use crate::weighting::Weighting;
use eis_core::{canonicalize_series_time_constants, Circuit, Spectrum};
use lm::{optimize, Problem, Transform};
use rand::{Rng, SeedableRng};
use rand_chacha::ChaCha8Rng;
use report::{apply_fixed, assemble, parameter_names, ReportInputs};
use serde::{Deserialize, Serialize};
use widen::{relative_rmse as relative_rmse_of, widen_ranges};

/// Estimate of one circuit parameter.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ParameterEstimate {
    pub name: String,
    pub value: f64,
    /// Standard error from the local covariance, when computable.
    pub std_error: Option<f64>,
    /// 95 % confidence interval from the local covariance, when computable.
    pub ci95: Option<(f64, f64)>,
    /// Relative standard error below the threshold and away from the bounds.
    pub identifiable: bool,
    /// Value within 0.1 % of a bound.
    pub at_bound: bool,
    /// Names of parameters with absolute correlation above the threshold.
    pub correlated_with: Vec<String>,
}

/// Residuals of one measured point.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ResidualPoint {
    pub frequency_hz: f64,
    pub residual_re: f64,
    pub residual_im: f64,
    /// `|Z - Ẑ| / |Z|`.
    pub relative: f64,
}

/// Result of fitting one circuit candidate.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct FitResult {
    pub circuit: String,
    pub parameters: Vec<ParameterEstimate>,
    pub converged: bool,
    /// The optimizer reached a **stationary point it could not certify**:
    /// no step improved the cost at any damping level.
    ///
    /// It is not an incomplete fit — the objective could not be reduced
    /// further from there — but it is also not a certified convergence, so
    /// the distinction is reported.
    #[serde(default)]
    pub stalled: bool,
    /// Objective evaluations consumed by the whole multistart (the
    /// screening phase and the refinement phase share the budget).
    pub evaluations: usize,
    /// Levenberg-Marquardt iterations of the refinement phase's best
    /// multistart.
    pub iterations: usize,
    /// Weighted residual sum of squares over the `2n` scalar residuals.
    pub rss: f64,
    /// `sqrt(rss / 2n)`.
    pub rmse: f64,
    /// RMS of the relative complex residuals.
    pub relative_rmse: f64,
    pub residuals: Vec<ResidualPoint>,
    /// Approximate condition number of `JᵀJ` at the optimum.
    pub condition_estimate: Option<f64>,
    /// Parameter covariance in natural units at the optimum: entry `[i][j]` is
    /// `Cov(θ_i, θ_j)` in the units of the DSL parameters.
    ///
    /// The matrix is `k × k`, symmetric, and has a zero row and column for
    /// every fixed parameter. It is the covariance behind each
    /// [`ParameterEstimate::std_error`] and the only input the uncertainty
    /// propagation needs. `None` when the normal matrix was singular or there
    /// were not enough residual degrees of freedom.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub covariance: Option<Vec<Vec<f64>>>,
    pub warnings: Vec<String>,
    /// [`FitConfig::ranking_floor_relative`] of the fit.
    #[serde(default)]
    pub ranking_floor_relative: f64,
    /// [`FitConfig::effective_fraction`] of the fit.
    #[serde(
        default = "config::unit_fraction",
        skip_serializing_if = "config::is_unit"
    )]
    pub effective_fraction: f64,
    /// [`FitConfig::nominal_small_sample`] of the fit.
    #[serde(default, skip_serializing_if = "std::ops::Not::not")]
    pub nominal_small_sample: bool,
}

impl FitResult {
    /// The RSS the information criteria rank on: the fit's RSS plus the
    /// ranking floor over its `2n` scalar residuals.
    pub fn ranking_rss(&self) -> f64 {
        self.rss + 2.0 * self.residuals.len() as f64 * self.ranking_floor_relative.powi(2)
    }

    /// The information criteria the ranking uses: those of the ranking RSS,
    /// counting [`Self::effective_fraction`] of the observations.
    pub fn ranking_statistics(&self) -> crate::stats::ModelStatistics {
        crate::stats::statistics_effective(
            self.residuals.len(),
            self.parameters.len(),
            self.ranking_rss(),
            self.effective_fraction,
            self.nominal_small_sample,
        )
    }
}

/// Fits a circuit to a spectrum with multistart and local refinement.
///
/// Every parameter range must be strictly positive and ordered. Initial
/// guesses are interpreted in parameter space and clamped into the ranges.
/// The evaluation budget in `config` is shared by all multistarts, in both
/// phases.
///
/// # Errors
///
/// Fails if the number of ranges does not match the circuit parameter count,
/// if an initial guess or the fixed list has the wrong length, if a range is
/// invalid, or if no multistart could be evaluated.
pub fn fit_circuit(
    spectrum: &Spectrum,
    circuit: &Circuit,
    ranges: &[(f64, f64)],
    config: &FitConfig,
) -> anyhow::Result<FitResult> {
    fit_circuit_with_diagnostics(spectrum, circuit, ranges, config).map(|(fit, _)| fit)
}

/// Fits a circuit and returns the fit plus the multistart diagnostics.
///
/// This is the diagnostic counterpart of [`fit_circuit`]. The fit is
/// identical; the extra value records the screening starts and the counts the
/// the result contract needs.
///
/// # Errors
///
/// Same conditions as [`fit_circuit`].
pub fn fit_circuit_with_diagnostics(
    spectrum: &Spectrum,
    circuit: &Circuit,
    ranges: &[(f64, f64)],
    config: &FitConfig,
) -> anyhow::Result<(FitResult, FitDiagnostics)> {
    anyhow::ensure!(
        ranges.len() == circuit.param_count(),
        "circuit {} has {} parameters but {} ranges were given",
        circuit.code,
        circuit.param_count(),
        ranges.len()
    );
    anyhow::ensure!(
        config.multistarts > 0,
        "multistarts must be greater than zero"
    );
    anyhow::ensure!(
        config.max_evaluations > 0,
        "max_evaluations must be greater than zero"
    );
    for (index, guess) in config.initial_guesses.iter().enumerate() {
        anyhow::ensure!(
            guess.len() == circuit.param_count(),
            "initial guess {index} has {} values but circuit {} has {} parameters",
            guess.len(),
            circuit.code,
            circuit.param_count()
        );
    }
    anyhow::ensure!(
        config.fixed.is_empty() || config.fixed.len() == circuit.param_count(),
        "fixed vector has {} values but circuit {} has {} parameters",
        config.fixed.len(),
        circuit.code,
        circuit.param_count()
    );
    // Fixed parameters keep their value: their optimizer step is zero.
    let fixed_values = ranges
        .iter()
        .enumerate()
        .map(|(index, &(lo, hi))| {
            config
                .fixed
                .as_slice()
                .get(index)
                .and_then(|value| *value)
                .map(|value| value.clamp(lo, hi))
        })
        .collect::<Vec<_>>();
    let fixed_mask = fixed_values.iter().map(Option::is_some).collect::<Vec<_>>();
    let transform = Transform::new(ranges)?;

    let mut points = spectrum.points.clone();
    points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    let frequencies = points
        .iter()
        .map(|point| point.frequency_hz)
        .collect::<Vec<_>>();
    let impedances = points.iter().map(|point| point.z()).collect::<Vec<_>>();
    let data_weights = match config.weighting {
        Weighting::Unit => vec![1.0; points.len()],
        Weighting::Modulus => {
            let floor = config.modulus_floor_ohm.unwrap_or(0.0).max(0.0);
            impedances
                .iter()
                .map(|z| 1.0 / z.norm().hypot(floor).max(1e-300))
                .collect()
        }
    };

    // Explicit guesses first, then the configured deterministic multistarts.
    let mut starts = config
        .initial_guesses
        .iter()
        .map(|guess| transform.to_u(guess.as_slice()))
        .collect::<Vec<_>>();
    match config.start_strategy {
        StartStrategy::LogUniform => {
            // The frozen v1 stream: independent log-uniform draws.
            let mut rng = ChaCha8Rng::seed_from_u64(config.seed);
            while starts.len() < config.multistarts {
                let mut derived_rng;
                let rng_ref = if config.seed_policy == SeedPolicy::PerStart {
                    derived_rng = ChaCha8Rng::seed_from_u64(start_seed(
                        SeedPolicy::PerStart,
                        config.seed,
                        &config.spectrum_id,
                        &config.candidate_id,
                        starts.len(),
                    ));
                    &mut derived_rng
                } else {
                    &mut rng
                };
                let mut guess = ranges
                    .iter()
                    .map(|&(lo, hi)| 10f64.powf(rng_ref.gen_range(lo.log10()..hi.log10())))
                    .collect::<Vec<_>>();
                apply_fixed(&mut guess, &fixed_values);
                starts.push(transform.to_u(&guess));
            }
        }
        strategy => {
            let remaining = config.multistarts.saturating_sub(starts.len());
            let points = starts::unit_points(strategy, remaining, ranges.len(), config.seed);
            for point in points {
                let mut guess = ranges
                    .iter()
                    .zip(point)
                    .map(|(&(lo, hi), unit)| {
                        let lo = lo.log10();
                        let hi = hi.log10();
                        10f64.powf(lo + unit * (hi - lo))
                    })
                    .collect::<Vec<_>>();
                apply_fixed(&mut guess, &fixed_values);
                starts.push(transform.to_u(&guess));
            }
        }
    }
    for start in &mut starts {
        let mut guess = transform.to_params(start);
        apply_fixed(&mut guess, &fixed_values);
        *start = transform.to_u(&guess);
    }

    let (mut best, mut evaluations, start_summaries, unique_solutions, clustering, basin_sweep) = {
        let mut problem = Problem::new(
            circuit,
            &frequencies,
            &impedances,
            &data_weights,
            &transform,
            config.robust,
            config.max_evaluations,
        );
        if global::is_global(config.start_strategy) {
            let base = starts
                .first()
                .cloned()
                .unwrap_or_else(|| vec![0.0; ranges.len()]);
            starts = global::global_starts(
                config.start_strategy,
                &mut problem,
                &starts,
                config.multistarts.max(4),
                ranges.len(),
                config.seed,
                &fixed_mask,
                &base,
            );
        }
        // Phase 1 (screening): every start is refined for a few iterations,
        // so the basins are ranked cheaply.
        let screening = FitConfig {
            max_iterations: config.screening_iterations,
            ..config.clone()
        };
        let mut basins: Vec<(usize, lm::LmOutcome)> = Vec::with_capacity(starts.len());
        for (index, start) in starts.iter().enumerate() {
            if problem.budget_exhausted() {
                break;
            }
            basins.push((
                index,
                optimize(&mut problem, start, &fixed_mask, &screening),
            ));
        }
        basins.sort_by(|(_, left), (_, right)| left.cost.total_cmp(&right.cost));
        let mut summaries: Vec<Option<StartSummary>> = (0..starts.len()).map(|_| None).collect();
        let mut unique = std::collections::BTreeSet::new();
        for (index, basin) in &basins {
            unique.insert(
                basin
                    .u
                    .iter()
                    .map(|value| format!("{value:.12e}"))
                    .collect::<Vec<_>>()
                    .join(","),
            );
            let sampled = *index < 8;
            summaries[*index] = Some(StartSummary {
                start_index: *index,
                root_seed: config.seed,
                start_seed: start_seed(
                    config.seed_policy,
                    config.seed,
                    &config.spectrum_id,
                    &config.candidate_id,
                    *index,
                ),
                screening_cost: basin.cost,
                final_cost: basin.cost,
                refined: false,
                converged: basin.converged,
                stalled: basin.stalled,
                iterations: basin.iterations,
                initial_parameters: sampled.then(|| transform.to_params(&starts[*index])),
                final_parameters: sampled.then(|| transform.to_params(&basin.u)),
            });
        }
        // Phase 2 (refinement): the best basins are deepened with the full
        // iteration budget. A refinement never costs more than the basin it
        // starts from, so the screening's own best is only the fallback for
        // the case where the budget ran out before any refinement.
        let mut best: Option<lm::LmOutcome> = None;
        for (index, basin) in basins.iter().take(config.refine_starts) {
            if problem.budget_exhausted() {
                break;
            }
            let refined = optimize(&mut problem, &basin.u, &fixed_mask, config);
            if let Some(record) = summaries[*index].as_mut() {
                record.refined = true;
                record.final_cost = refined.cost;
                record.converged = refined.converged;
                record.stalled = refined.stalled;
                record.iterations = refined.iterations;
            }
            if best
                .as_ref()
                .is_none_or(|current| refined.cost < current.cost)
            {
                best = Some(refined);
            }
        }
        if best.is_none() {
            best = basins.first().map(|(_, basin)| basin.clone());
        }
        let best = best.ok_or_else(|| anyhow::anyhow!("no multistart could be evaluated"))?;
        let points = basins
            .iter()
            .map(|(index, basin)| basins::BasinPoint {
                start_index: *index,
                u: basin.u.clone(),
                params: transform.to_params(&basin.u),
                cost: basin.cost,
            })
            .collect::<Vec<_>>();
        let clustering = basins::cluster(&points);
        let basin_sweep = basins::sweep(&points);
        let evaluations = problem.evaluations();
        let summaries = summaries.into_iter().flatten().collect::<Vec<_>>();
        (
            best,
            evaluations,
            summaries,
            unique.len(),
            clustering,
            basin_sweep,
        )
    };

    let names = parameter_names(circuit);
    let mut ranges_used = ranges.to_vec();
    let params = transform.to_params(&best.u);
    let rel = relative_rmse_of(circuit, &frequencies, &impedances, &params);
    if rel > widen::REL_RMSE_GATE {
        if let Some(wide) = widen_ranges(&ranges_used, &params, &names, &fixed_mask) {
            let remaining = config.max_evaluations.saturating_sub(evaluations);
            if remaining > 0 {
                let wide_transform = Transform::new(&wide)?;
                let mut polish = Problem::new(
                    circuit,
                    &frequencies,
                    &impedances,
                    &data_weights,
                    &wide_transform,
                    config.robust,
                    remaining,
                );
                let start = wide_transform.to_u(&params);
                let outcome = optimize(&mut polish, &start, &fixed_mask, config);
                evaluations += polish.evaluations();
                if outcome.cost < best.cost {
                    best = outcome;
                    ranges_used = wide;
                }
            }
        }
    }

    let transform = Transform::new(&ranges_used)?;
    let mut params = transform.to_params(&best.u);
    canonicalize_series_time_constants(circuit, &mut params);
    apply_fixed(&mut params, &fixed_values);
    best.u = transform.to_u(&params);

    let leftover = config
        .max_evaluations
        .saturating_sub(evaluations)
        .max(params.len() + 2);
    let mut problem = Problem::new(
        circuit,
        &frequencies,
        &impedances,
        &data_weights,
        &transform,
        config.robust,
        leftover,
    );
    let clustering = clustering.unwrap_or(BasinClustering {
        threshold: basins::BASIN_THRESHOLD,
        basins: Vec::new(),
        supported_basins: 0,
        multimodal: false,
    });
    let fit = assemble(ReportInputs {
        circuit,
        frequencies: &frequencies,
        impedances: &impedances,
        transform: &transform,
        problem: &mut problem,
        best: &best,
        params: &params,
        names: &names,
        fixed_mask: &fixed_mask,
        evaluations,
        config,
    });
    let (jacobian_rank, relative_covariance) = FitDiagnostics::sensitivity(
        circuit,
        &params,
        &frequencies,
        &impedances,
        config.weighting,
        &fixed_mask,
        fit.covariance.as_deref(),
    );
    let diagnostics = FitDiagnostics {
        circuit: circuit.code.clone(),
        starts_requested: config.multistarts,
        starts_observed: start_summaries.len(),
        starts_valid: start_summaries
            .iter()
            .filter(|start| start.final_cost.is_finite())
            .count(),
        starts_converged: start_summaries.iter().filter(|start| start.converged).count(),
        unique_solutions,
        approximate_basins: unique_solutions,
        basin_count: clustering.basins.len(),
        supported_basins: clustering.supported_basins,
        multimodal: clustering.multimodal,
        basin_threshold: clustering.threshold,
        basins: clustering.basins,
        basin_sweep,
        jacobian_rank,
        relative_covariance,
        gradient_norm: best.gradient_norm,
        step_norm: best.step_norm,
        objective_delta: best.objective_delta,
        starts: start_summaries,
        note: "Screening outcomes; final_cost is the refined cost for refined starts and the screening cost otherwise. Basins are clustered at the normalized log-range threshold.".to_string(),
    };
    Ok((fit, diagnostics))
}
