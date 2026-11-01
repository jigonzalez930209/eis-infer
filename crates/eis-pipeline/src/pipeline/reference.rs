//! The caller's reference model: a circuit measured against the selection.
//!
//! The reference is the model the caller wants compared with the
//! measurement — a published circuit, a literature circuit, the truth of a
//! labelled bank. It is fitted with the same protocol and the same
//! data-derived ranges as the ranked candidates, so the two are directly
//! comparable, and it deliberately stays *out* of the ranking: the engine's
//! selection must be the one it would have chosen without the caller's
//! model, or the comparison would measure nothing.

use crate::candidates::Candidate;
use crate::config::AnalysisConfig;
use eis_core::{Circuit, ParameterOrder, Spectrum};
use eis_fit::drt::DrtReport;
use eis_fit::fitting::{fit_circuit, FitConfig, FitResult};

/// Fits the caller's reference circuit, outside the candidate pool.
///
/// When the generator already proposed the same circuit, its fit is reused:
/// the circuit, the ranges and the protocol are identical, so the fit would
/// be the same and the comparison exactly consistent with the ranking.
///
/// Returns `None` when no reference was configured, when its code does not
/// parse, or when the fit fails.
pub(crate) fn fit_reference(
    spectrum: &Spectrum,
    drt_report: &DrtReport,
    config: &AnalysisConfig,
    candidates: &[Candidate],
    fits: &[Option<FitResult>],
) -> Option<FitResult> {
    let code = config.reference_expression.as_deref()?;
    let circuit: Circuit = code.parse().ok()?;
    if let Some(index) = candidates
        .iter()
        .position(|candidate| candidate.circuit.code == circuit.code)
    {
        return fits.get(index)?.clone();
    }
    let ranges = crate::candidates::data_ranges(&circuit, spectrum, drt_report);
    let guess = ranges
        .iter()
        .map(|(lo, hi)| (lo * hi).sqrt())
        .collect::<Vec<_>>();
    let fitting = FitConfig {
        initial_guesses: crate::pipeline::helpers::initial_guesses(
            ParameterOrder::from_values(guess),
            &config.fitting.initial_guesses,
        ),
        ..config.fitting.clone()
    };
    fit_circuit(spectrum, &circuit, &ranges, &fitting).ok()
}
