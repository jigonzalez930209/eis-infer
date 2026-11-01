//! The evidence for a diffusion element in the parsimony tie-break.
//!
//! The tie-break never promotes a simpler model across a *diffusion* drop
//! (the nrel regression documented in [`super::rank_candidates`]), unless the
//! data cannot tell the two models apart: when the simpler fitted model
//! reproduces the complex one within the noise at every measured frequency,
//! the dropped diffusion element is not evidence of a process, whatever its
//! size (a tail fitted to the noise, a finite element at its lumped limit,
//! a generalised element mimicking a capacitor or an RC arc).
//!
//! The noise is the complex model's own residual level (its relative RMSE);
//! the models are indistinguishable when their largest relative impedance
//! difference stays within [`EVIDENCE_LEVEL`] noise levels (a 2σ criterion).

use crate::fitting::FitResult;
use eis_core::{impedance_discrepancy, Circuit};

/// Noise levels (the fit's relative RMSE) within which two models are
/// indistinguishable, and above which an element is evidence.
pub const EVIDENCE_LEVEL: f64 = 2.0;

/// The noise level used when a fit does not report a finite relative RMSE:
/// the 1 % noise of the synthetic banks.
pub const FALLBACK_NOISE: f64 = 0.01;

/// The noise level of a fit: its relative RMSE, or [`FALLBACK_NOISE`].
pub fn noise_level(fit: &FitResult) -> f64 {
    if fit.relative_rmse.is_finite() && fit.relative_rmse > 0.0 {
        fit.relative_rmse
    } else {
        FALLBACK_NOISE
    }
}

/// Number of diffusion elements of a circuit code; `None` when it does not
/// parse.
pub fn diffusion_count(code: &str) -> Option<usize> {
    let circuit: Circuit = code.parse().ok()?;
    Some(
        circuit
            .elements()
            .iter()
            .filter(|element| element.kind.is_diffusion())
            .count(),
    )
}

/// True when the fitted `simpler` model reproduces the fitted `complex` one
/// within [`EVIDENCE_LEVEL`] noise levels of `complex` at every frequency of
/// its residuals. `false` when either model cannot be evaluated.
pub fn indistinguishable(simpler: &FitResult, complex: &FitResult) -> bool {
    let (Ok(a), Ok(b)) = (
        simpler.circuit.parse::<Circuit>(),
        complex.circuit.parse::<Circuit>(),
    ) else {
        return false;
    };
    let values = |fit: &FitResult| fit.parameters.iter().map(|p| p.value).collect::<Vec<_>>();
    let frequencies = complex
        .residuals
        .iter()
        .map(|point| point.frequency_hz)
        .collect::<Vec<_>>();
    impedance_discrepancy(&a, &values(simpler), &b, &values(complex), &frequencies)
        .is_some_and(|d| d.max_relative <= EVIDENCE_LEVEL * noise_level(complex))
}
