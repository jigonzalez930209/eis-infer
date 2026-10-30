//! Helpers of the analysis pipeline: the candidate bookkeeping, the engine
//! merge, the manifest section and the ML proposal summary.
//!
//! They live apart from `pipeline.rs` so the orchestration stays readable
//! and every file stays inside the 500-line budget of `AGENTS.md`.

use crate::candidates::Candidate;
use crate::report::{selected_ranked_entry, MlPrediction, MlProposal};
use eis_core::{ParameterOrder, Spectrum};
use eis_fit::fitting::FitResult;
use eis_fit::stats::{Candidate as RankCandidate, RankedCandidate};
use eis_ml::Model;

/// The candidates whose fit succeeded, paired with their fit.
///
/// `fits` is index-aligned with `candidates`: `None` marks a candidate whose
/// fit failed. Pairing by position (instead of zipping a compact list of
/// successes) keeps the names and the fits aligned after a failure.
pub(crate) fn successful_pairs<'a>(
    candidates: &'a [Candidate],
    fits: &'a [Option<FitResult>],
) -> Vec<RankCandidate<'a>> {
    candidates
        .iter()
        .zip(fits)
        .filter_map(|(candidate, fit)| {
            fit.as_ref().map(|fit| RankCandidate {
                name: &candidate.name,
                fit,
            })
        })
        .collect()
}

/// Appends engine candidates that are not already present.
///
/// [`crate::candidates::generate_candidates`] already applied its own budget
/// (`max_candidates` plus the evidence budget it granted itself:
/// parallel-first, inductive tails, structural search), so that list is
/// authoritative here. A second truncation to `max_candidates` would cut
/// evidenced candidates and starve the engine proposals, which arrive last
/// (frozen500 `inductive_rc` regression and engine starvation,
pub(crate) fn initial_guesses(
    data_guess: ParameterOrder<f64>,
    user_guesses: &[ParameterOrder<f64>],
) -> Vec<ParameterOrder<f64>> {
    let mut guesses = Vec::with_capacity(user_guesses.len() + 1);
    guesses.push(data_guess);
    guesses.extend(user_guesses.iter().cloned());
    guesses
}

/// Index of the candidate the decision selected in `candidates`.
///
/// The decision carries the selected **circuit code**; the name is not
/// unique in the pool (the ML taxonomy and the heuristics share names), so
/// the code is what identifies the model the decision actually chose. The
/// name-based resolution is the fallback for a decision that predates the
/// code (or a hand-built one).
pub(crate) fn selected_candidate_index(
    ranked: &[RankedCandidate],
    candidates: &[Candidate],
    selected: &str,
    selected_circuit: Option<&str>,
) -> Option<usize> {
    if let Some(code) = selected_circuit {
        if let Some(index) = candidates
            .iter()
            .position(|candidate| candidate.circuit.code == code)
        {
            return Some(index);
        }
    }
    let entry = selected_ranked_entry(ranked, Some(selected), selected_circuit)?;
    candidates.iter().position(|candidate| {
        candidate.name == entry.name && candidate.circuit.code == entry.circuit
    })
}

/// Builds the ML proposal summary for a spectrum.
pub(crate) fn propose(model: &Model, spectrum: &Spectrum, top_k: usize) -> MlProposal {
    let probabilities = model.predict(spectrum);
    let mut indices = (0..probabilities.len()).collect::<Vec<_>>();
    indices.sort_by(|&a, &b| probabilities[b].total_cmp(&probabilities[a]));
    let predictions = indices
        .iter()
        .take(top_k)
        .map(|&index| MlPrediction {
            class: model.taxonomy.classes[index].name.clone(),
            circuit: model.taxonomy.classes[index].circuit.clone(),
            probability: probabilities[index],
        })
        .collect::<Vec<_>>();
    let entropy = -probabilities
        .iter()
        .filter(|probability| **probability > 0.0)
        .map(|probability| probability * probability.ln())
        .sum::<f32>();
    MlProposal {
        top_k: predictions
            .iter()
            .map(|prediction| prediction.class.clone())
            .collect(),
        predictions,
        entropy,
    }
}
