//! Profile-likelihood identifiability of the supported models.

use super::*;

/// AICc window above the best model inside which the identifiability is
/// decided by the profile likelihood; the same window bounds the
/// topology-dependence check of the decision state, so the models it compares
/// carry the same kind of evidence.
pub(super) const PROFILE_SUPPORT_WINDOW: f64 = 8.0;

/// At most this many supported models are profiled.
pub(super) const PROFILE_MODELS: usize = 5;

/// Replaces the local identifiability of the supported models (the
/// non-discarded models within [`PROFILE_SUPPORT_WINDOW`] AICc units of the
/// best, at most [`PROFILE_MODELS`]) by the profile-likelihood check
/// ([`eis_fit::uncertainty::profile_identifiability`]). The local relative
/// standard error is a quadratic approximation that a one-sided or flat
/// valley defeats. A change of verdict is recorded as a warning.
pub(super) fn profile_supported(
    spectrum: &eis_core::Spectrum,
    config: &AnalysisConfig,
    candidates: &[Candidate],
    fits: &mut [Option<FitResult>],
    warnings: &mut Vec<String>,
) {
    let ranked = rank_candidates(
        &successful_pairs(candidates, fits),
        false,
        config.decision.parsimony_delta_aicc,
    );
    let valid = ranked
        .iter()
        .filter(|entry| entry.discarded.is_none())
        .collect::<Vec<_>>();
    let Some(best) = valid
        .iter()
        .map(|entry| entry.statistics.aicc)
        .reduce(f64::min)
    else {
        return;
    };
    let supported = valid
        .iter()
        .filter(|entry| entry.statistics.aicc <= best + PROFILE_SUPPORT_WINDOW)
        .take(PROFILE_MODELS)
        .map(|entry| entry.circuit.clone())
        .collect::<Vec<_>>();
    let all = |fit: &FitResult| {
        fit.parameters
            .iter()
            .all(|parameter| parameter.identifiable)
    };
    for circuit in supported {
        let Some(index) = fits
            .iter()
            .position(|fit| fit.as_ref().is_some_and(|fit| fit.circuit == circuit))
        else {
            continue;
        };
        let candidate = &candidates[index];
        let Some(fit) = fits[index].as_mut() else {
            continue;
        };
        let flags = eis_fit::uncertainty::profile_identifiability(
            spectrum,
            &candidate.circuit,
            &candidate.ranges,
            fit,
            &config.fitting,
        );
        if flags.len() != fit.parameters.len() {
            continue;
        }
        let local = all(fit);
        for (parameter, flag) in fit.parameters.iter_mut().zip(&flags) {
            parameter.identifiable = *flag && !parameter.at_bound;
        }
        let profiled = all(fit);
        if profiled != local {
            warnings.push(format!(
                "model '{}': profile likelihood gives identifiable = {profiled} (local estimate: {local})",
                fit.circuit
            ));
        }
    }
}
