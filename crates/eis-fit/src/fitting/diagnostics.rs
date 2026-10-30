//! Multistart diagnostics attached to one fitted candidate.
//!
//! the legacy report kept only the winning fit. These records preserve the screening basis,
//! the per-start costs and the winning iteration diagnostics without changing
//! the optimizer's search or the frozen decision.

use super::basins::{BasinSummary, BasinThresholdCount};
use crate::weighting::Weighting;
use eis_core::Circuit;
use serde::{Deserialize, Serialize};

/// One screening start of a multistart fit.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct StartSummary {
    /// Zero-based position in the deterministic start sequence.
    pub start_index: usize,
    /// Root seed of the stream that generated the starts.
    pub root_seed: u64,
    /// Seed used by this start under the configured policy.
    pub start_seed: u64,
    /// Cost after the screening phase.
    pub screening_cost: f64,
    /// Cost after refinement for a refined start; the screening cost otherwise.
    pub final_cost: f64,
    /// The start was among the `refine_starts` deepest basins.
    pub refined: bool,
    pub converged: bool,
    pub stalled: bool,
    pub iterations: usize,
    /// Initial parameters for the first few starts, in DSL units.
    pub initial_parameters: Option<Vec<f64>>,
    /// Final parameters for the first few starts, in DSL units.
    pub final_parameters: Option<Vec<f64>>,
}

/// Per-candidate multistart diagnostics.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct FitDiagnostics {
    pub circuit: String,
    pub starts_requested: usize,
    pub starts_observed: usize,
    pub starts_valid: usize,
    pub starts_converged: usize,
    /// Starts with a distinct parameter vector after screening.
    pub unique_solutions: usize,
    /// Legacy approximation: one basin per unique screening solution.
    pub approximate_basins: usize,
    /// Clusters of screening solutions at the normalized-distance threshold.
    #[serde(default)]
    pub basin_count: usize,
    /// Basins with at least 10 % of the valid starts.
    #[serde(default)]
    pub supported_basins: usize,
    /// More than one basin; the multistart found a multimodal cost.
    #[serde(default)]
    pub multimodal: bool,
    /// Normalized-distance threshold used by the clustering.
    #[serde(default)]
    pub basin_threshold: f64,
    /// Basin membership and mass, sorted by cheapest cost.
    #[serde(default)]
    pub basins: Vec<BasinSummary>,
    /// Cluster count at the diagnostic threshold sweep.
    #[serde(default)]
    pub basin_sweep: Vec<BasinThresholdCount>,
    /// Numerical rank of the weighted Jacobian over the free parameters,
    /// reconstructed from the fitted response at the measured points.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub jacobian_rank: Option<usize>,
    /// Parameter covariance in relative units: entry `[i][j]` approximates
    /// `Cov(ln θ_i, ln θ_j)`. Fixed parameters keep a zero row and column.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub relative_covariance: Option<Vec<Vec<f64>>>,
    /// Gradient norm at the winning iterate when the optimizer recorded it.
    pub gradient_norm: Option<f64>,
    /// Last step norm at the winning iterate.
    pub step_norm: Option<f64>,
    /// Last accepted objective decrease at the winning iterate.
    pub objective_delta: Option<f64>,
    pub starts: Vec<StartSummary>,
    pub note: String,
}

impl FitDiagnostics {
    /// Reconstructs the sensitivity evidence of one fit.
    ///
    /// The Jacobian rank comes from the fitted response at the measured
    /// points, with the same weighting and fixed mask as the fit. The relative
    /// covariance is the natural covariance divided element-wise by the
    /// parameter values, the first-order log-space approximation.
    pub(super) fn sensitivity(
        circuit: &Circuit,
        parameters: &[f64],
        frequencies: &[f64],
        impedances: &[num_complex::Complex64],
        weighting: Weighting,
        fixed: &[bool],
        covariance: Option<&[Vec<f64>]>,
    ) -> (Option<usize>, Option<Vec<Vec<f64>>>) {
        let points = frequencies
            .iter()
            .zip(impedances)
            .map(|(&frequency, impedance)| (frequency, impedance.re, impedance.im))
            .collect::<Vec<_>>();
        let rank = crate::covariance::jacobian_rank_from_fit(
            circuit, parameters, &points, weighting, fixed, 1e-10,
        );
        let relative = covariance
            .and_then(|matrix| crate::covariance::relative_covariance(matrix, parameters, fixed));
        (rank, relative)
    }
}
