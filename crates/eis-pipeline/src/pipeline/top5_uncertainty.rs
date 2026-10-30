//! Per-model profile/bootstrap for the raw Top-5.

use crate::candidates::Candidate;
use crate::report::{Top5Uncertainty, Top5UncertaintyEntry};
use eis_core::{commutative_signature, equivalence_signature, Circuit, Spectrum};
use eis_fit::fitting::FitResult;
use eis_fit::stats::RankedCandidate;
use eis_fit::uncertainty::{analyze_uncertainty, UncertaintyConfig};
use std::collections::BTreeSet;

/// Runs profile/bootstrap for every unique raw Top-5 model.
///
/// The sensitivity and multiseed blocks are disabled: those are selected-model
/// analyses, while this function adds the per-model profile/bootstrap that the
/// decision contract requires. A model whose uncertainty fails keeps its error
/// string instead of aborting the run.
pub(super) fn analyze(
    spectrum: &Spectrum,
    candidates: &[Candidate],
    fits: &[Option<FitResult>],
    ranked: &[RankedCandidate],
    config: &UncertaintyConfig,
) -> Top5Uncertainty {
    let mut model_config = config.clone();
    model_config.sensitivities = false;
    model_config.stability_seeds = 0;
    let mut models = Vec::new();
    let mut seen = BTreeSet::new();
    for entry in ranked.iter().filter(|entry| entry.discarded.is_none()) {
        let Ok(circuit) = entry.circuit.parse::<Circuit>() else {
            continue;
        };
        let canonical = commutative_signature(&circuit.root);
        if !seen.insert(canonical.clone()) {
            continue;
        }
        let class = equivalence_signature(&circuit.root);
        let rank_raw = models.len() + 1;
        let index = candidates
            .iter()
            .position(|candidate| candidate.circuit.code == entry.circuit);
        let (report, error) = match index {
            Some(index) => match fits.get(index).and_then(Option::as_ref) {
                Some(fit) => match analyze_uncertainty(
                    spectrum,
                    &candidates[index].circuit,
                    &candidates[index].ranges,
                    fit,
                    &model_config,
                ) {
                    Ok(report) => (Some(report), None),
                    Err(error) => (None, Some(error.to_string())),
                },
                None => (None, Some("fit_not_available".to_string())),
            },
            None => (None, Some("candidate_not_available".to_string())),
        };
        models.push(Top5UncertaintyEntry {
            circuit: entry.circuit.clone(),
            canonical,
            class,
            rank_raw,
            report,
            error,
        });
        if models.len() == 5 {
            break;
        }
    }
    Top5Uncertainty { models }
}
