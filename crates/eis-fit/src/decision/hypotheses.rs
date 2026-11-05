//! The hypothesis table: every fitted candidate with the evidence behind it.
//!
//! The ranking answers "which model wins the information criterion"; this
//! table answers "and what else was on the table, and can the data tell them
//! apart?". Every fitted candidate becomes one row carrying its ΔAICc, its
//! Akaike weight, its identifiability, and — the decisive quantity — the
//! impedance-space discrepancy against the selection: how far its response
//! departs from the selection's over the measured window, and at which
//! frequency that departure peaks.
//!
//! A candidate whose discrepancy stays below the selection's own residual is
//! *indistinguishable*: the measurement cannot separate it from the selected
//! model, so the choice between them is a convention, not a finding. That
//! distinction is what separates "the engine chose correctly" from "the data
//! could not have told".
//!
//! The table can also carry a [`Comparison`]: a model the caller wants
//! measured against the selection (a published circuit, a labelled bank's
//! truth). It is fitted with the same protocol but deliberately kept *out* of
//! the ranking, so the engine's own answer cannot be changed by a model the
//! caller handed over — otherwise the comparison would measure nothing.
//!
//! The table also states the **physical non-inferiority** of a reference: a
//! reference the selection *dominates* — the selection converged inside the
//! noise, fits the measurement better and earns the parsimony window in
//! AICc — is not a miss. The flag `dominates_reference` keeps that trace next
//! to the published model.

use crate::fitting::FitResult;
use crate::stats::{statistics, Candidate, RankedCandidate};
use eis_core::discrepancy::{is_indistinguishable, response_discrepancy};
use eis_core::{equivalence_signature, Circuit};
use num_complex::Complex64;
use serde::{Deserialize, Serialize};

/// One row of the hypothesis table.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Hypothesis {
    /// Candidate name (unique inside a run).
    pub name: String,
    /// Circuit code of the fitted model.
    pub circuit: String,
    /// Physical equivalence class of the model
    /// (`eis_core::equivalence_signature`: `C`/`CPE` capacitive,
    /// `W`/`Wo`/`Ws`/`Gerischer` diffusion).
    pub class: String,
    /// ΔAICc against the selection; `0` for the selection itself. A negative
    /// value means the model fits *better* than the selection.
    #[serde(with = "crate::stats::aicc_serde")]
    pub delta_aicc: f64,
    /// Akaike weight. The ranked rows carry the normalized weight among the
    /// valid candidates; a comparison row carries the relative weight
    /// `exp(-ΔAICc/2)` against the selection.
    pub weight: f64,
    /// Modulus-relative RMSE of the fit.
    pub relative_rmse: f64,
    /// Number of free parameters.
    pub parameters: usize,
    /// Whether the parameters are identifiable (Fisher triage).
    pub identifiable: bool,
    /// Whether the optimizer converged.
    pub converged: bool,
    /// Reason the candidate was excluded from the ranking, when it was.
    pub discarded: Option<String>,
    /// Largest impedance discrepancy against the selection, relative to the
    /// selection's modulus. `None` when the model could not be simulated.
    pub max_discrepancy: Option<f64>,
    /// Frequency (Hz) where that discrepancy peaks (the `ω*` of this pair).
    pub discrepancy_hz: Option<f64>,
    /// Whether the data cannot separate this model from the selection: its
    /// discrepancy never exceeds the selection's own relative RMSE.
    pub indistinguishable: bool,
    /// Whether this row is the model the caller asked to compare the
    /// measurement against (a published model, a labelled bank's truth).
    pub is_reference: bool,
    /// Whether this row is the model the decision selected. The selection is
    /// the discrepancy's origin, so it is never flagged indistinguishable
    /// against itself; the flag states the identity explicitly.
    pub is_selection: bool,
    /// Whether the selection *dominates* the reference model this row
    /// carries: the selection fits inside the measurement's noise threshold,
    /// fits the measurement better (lower relative RMSE) and earns the
    /// parsimony window in AICc over the reference.
    ///
    /// The flag lives on the reference row, next to the published model, so
    /// the report keeps the trace of *why* a reference was not a miss: the
    /// engine's answer is a **better description of the same measurement**,
    /// not a different one. It is `false` for every
    /// row that is not a reference.
    ///
    /// The optimizer's convergence flag is deliberately not part of the
    /// criterion: a fit stopped by the iteration cap that beats every
    /// converged fit competes in the ranking, and it dominates a reference
    /// exactly as much as a certified one does.
    #[serde(default)]
    pub dominates_reference: bool,
}

/// The physical non-inferiority policy.
///
/// A reference model — a published circuit, a labelled bank's truth — that
/// the selection *dominates* is not a miss. The engine found a model that
/// describes the measurement better than the published one, and the
/// engine must not punish that: the paradox it avoids is a selection whose
/// residual is so low that the published model falls outside the band of
/// indistinguishability and is computed as a failure even though it is
/// physically equivalent for the measurement.
///
/// The policy states how much better the selection must be before the
/// reference counts as dominated.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct NonInferiority {
    /// ΔAICc window of the parsimony tie-break: the margin the selection
    /// must earn over the reference in AICc before it dominates it. The
    /// shipped policy is 8.0.
    pub parsimony_delta_aicc: f64,
    /// Maximum relative RMSE of the selection for the dominance to count: the
    /// selection must fit inside the measurement's noise level, so a
    /// selection that does not describe the measurement at all can never
    /// dominate anything.
    ///
    /// The threshold is the one `decide_with_noise` applies, so the
    /// criterion and the decision it qualifies cannot drift apart.
    pub max_selection_rmse: f64,
}

impl Default for NonInferiority {
    fn default() -> Self {
        Self {
            parsimony_delta_aicc: super::DEFAULT_PARSIMONY_DELTA_AICC,
            max_selection_rmse: 0.1,
        }
    }
}

/// A model fitted outside the ranking, measured against the selection.
///
/// The comparison is the caller's own model: a published circuit, a
/// literature circuit, the truth of a labelled bank. It is fitted with the
/// same protocol as the ranked candidates so the two are comparable, and it
/// never enters the ranking, so the engine's selection is exactly the one it
/// would have chosen without the caller's help.
pub struct Comparison<'a> {
    /// Name of the comparison model.
    pub name: String,
    /// Circuit code of the comparison model.
    pub circuit: String,
    /// The fit of the comparison model.
    pub fit: &'a FitResult,
}

/// Builds the hypothesis table over every ranked candidate.
///
/// `candidates` supplies the fitted parameters (the ranking alone carries
/// only the statistics), `ranked` the order and the AICc values, and
/// `frequencies` the measured window the discrepancies are computed over.
///
/// The discrepancies are measured against the model the decision selected
/// (`selected`); when the name is absent or unknown the first valid entry is
/// used. The optional `comparison` is appended as a flagged row — unless the
/// generator already proposed the same circuit, in which case that row is
/// flagged instead and no second fit is duplicated in the report.
///
/// `non_inferiority` states the physical non-inferiority policy: a reference
/// the selection *dominates* carries the `dominates_reference` flag, so the
/// functional criterion can tell "the data cannot separate them" from "the
/// engine's answer is a better description of the same measurement".
///
/// Candidates are returned in ranking order, discarded ones included, because
/// "this was tried and rejected because …" is part of the evidence.
///
/// Returns an empty table when the ranking holds no valid entry: without a
/// selection there is nothing to compare against.
pub fn hypothesis_table(
    candidates: &[Candidate<'_>],
    ranked: &[RankedCandidate],
    frequencies: &[f64],
    selected: Option<&str>,
    comparison: Option<&Comparison<'_>>,
    non_inferiority: &NonInferiority,
) -> Vec<Hypothesis> {
    let selection = selection_entry(ranked, selected);
    let Some(selection) = selection else {
        return Vec::new();
    };
    let selection_response = response_of(candidates, selection, frequencies);
    let selection_aicc = selection.statistics.aicc;
    let selection_rmse = selection.relative_rmse;

    let mut rows = ranked
        .iter()
        .map(|entry| {
            let is_the_selection =
                entry.name == selection.name && entry.circuit == selection.circuit;
            let response = response_of(candidates, entry, frequencies);
            let discrepancy = match (&selection_response, &response) {
                (Some(selection), Some(response)) => {
                    response_discrepancy(response, selection, frequencies)
                }
                _ => None,
            };
            let is_reference = comparison.is_some_and(|model| model.circuit == entry.circuit);
            Hypothesis {
                name: entry.name.clone(),
                circuit: entry.circuit.clone(),
                class: equivalence_class(&entry.circuit),
                delta_aicc: entry.statistics.aicc - selection_aicc,
                weight: entry.weight,
                relative_rmse: entry.relative_rmse,
                parameters: entry.statistics.parameters,
                identifiable: entry.identifiable,
                converged: entry.converged,
                discarded: entry.discarded.clone(),
                max_discrepancy: discrepancy.map(|value| value.max_relative),
                discrepancy_hz: discrepancy.map(|value| value.frequency_hz),
                indistinguishable: !is_the_selection
                    && discrepancy
                        .as_ref()
                        .is_some_and(|value| is_indistinguishable(value, selection_rmse)),
                is_reference,
                is_selection: is_the_selection,
                // A reference already inside the ranking is judged by the
                // same rule as the comparison row below.
                dominates_reference: is_reference
                    && selection_dominates(
                        selection,
                        entry.statistics.aicc,
                        entry.relative_rmse,
                        non_inferiority,
                    ),
            }
        })
        .collect::<Vec<_>>();

    // The comparison model joins the table as its own row when the ranking
    // does not already hold its circuit.
    if let Some(model) = comparison {
        if !rows.iter().any(|row| row.circuit == model.circuit) {
            rows.push(comparison_row(
                model,
                selection,
                &selection_response,
                frequencies,
                ranked,
                non_inferiority,
            ));
        }
    }
    rows
}

/// Whether the selection physically dominates a reference model.
///
/// The selection dominates the reference when it describes the measurement
/// better on every count the engine measures:
///
/// - it fits inside the measurement's noise threshold — the very threshold
///   `decide_with_noise` applies, so the selection is a description the
///   decision accepted;
/// - it fits better than the reference (a lower modulus-relative RMSE);
/// - and it earns the parsimony window in AICc, so the improvement is
///   larger than the evidence can separate from a tie.
///
/// The AICc comparison is the decisive one: two models within the window
/// are not separated by the evidence, so the selection may not claim
/// dominance over the reference on the strength of a tie.
///
/// The optimizer's own convergence flag is **not** part of the criterion: a
/// fit stopped by the iteration cap that beats every converged fit competes
/// in the ranking (`docs/DATA.md`), and it dominates a reference
/// exactly as much as a certified one does.
fn selection_dominates(
    selection: &RankedCandidate,
    reference_aicc: f64,
    reference_rmse: f64,
    policy: &NonInferiority,
) -> bool {
    let selection_aicc = selection.statistics.aicc;
    if !selection_aicc.is_finite() || !reference_aicc.is_finite() {
        return false;
    }
    selection.relative_rmse <= policy.max_selection_rmse
        && selection.relative_rmse < reference_rmse
        && selection_aicc <= reference_aicc - policy.parsimony_delta_aicc
}

/// The row of a model fitted outside the ranking.
fn comparison_row(
    model: &Comparison<'_>,
    selection: &RankedCandidate,
    selection_response: &Option<Vec<Complex64>>,
    frequencies: &[f64],
    ranked: &[RankedCandidate],
    non_inferiority: &NonInferiority,
) -> Hypothesis {
    let model_statistics = statistics(
        model.fit.residuals.len(),
        model.fit.parameters.len(),
        model.fit.ranking_rss(),
    );
    let delta_aicc = model_statistics.aicc - selection.statistics.aicc;
    let response = response_of_fit(model.fit, frequencies);
    let discrepancy = match (selection_response, &response) {
        (Some(selection), Some(response)) => response_discrepancy(response, selection, frequencies),
        _ => None,
    };
    // The weight the comparison would carry if it were a candidate: the
    // Akaike weights of the valid candidates and of the comparison,
    // normalized together. The relative exponential alone is unreadable
    // when the comparison fits far better than the selection.
    let weight = normalized_weight(model_statistics.aicc, ranked);
    Hypothesis {
        name: model.name.clone(),
        circuit: model.circuit.clone(),
        class: equivalence_class(&model.circuit),
        delta_aicc,
        weight,
        relative_rmse: model.fit.relative_rmse,
        parameters: model.fit.parameters.len(),
        identifiable: model
            .fit
            .parameters
            .iter()
            .all(|parameter| parameter.identifiable),
        converged: model.fit.converged,
        discarded: None,
        max_discrepancy: discrepancy.map(|value| value.max_relative),
        discrepancy_hz: discrepancy.map(|value| value.frequency_hz),
        indistinguishable: discrepancy
            .as_ref()
            .is_some_and(|value| is_indistinguishable(value, selection.relative_rmse)),
        is_reference: true,
        is_selection: false,
        dominates_reference: selection_dominates(
            selection,
            model_statistics.aicc,
            model.fit.relative_rmse,
            non_inferiority,
        ),
    }
}

/// The Akaike weight a model would carry if it joined the valid candidates.
///
/// The valid candidates and the model are weighted together by
/// `exp(-ΔAICc/2)` and normalized, so the result is the share of the
/// evidence the model would take. A model that fits far better than the
/// selection takes almost all of it, which the relative exponential alone
/// would express as an unreadable number.
fn normalized_weight(aicc: f64, ranked: &[RankedCandidate]) -> f64 {
    let mut best = aicc;
    for entry in ranked.iter().filter(|entry| entry.discarded.is_none()) {
        if entry.statistics.aicc.is_finite() {
            best = best.min(entry.statistics.aicc);
        }
    }
    if !best.is_finite() {
        return 0.0;
    }
    let mut sum = 0.0f64;
    for entry in ranked.iter().filter(|entry| entry.discarded.is_none()) {
        if entry.statistics.aicc.is_finite() {
            sum += (-0.5 * (entry.statistics.aicc - best)).exp();
        }
    }
    let model = (-0.5 * (aicc - best)).exp();
    if sum + model <= 0.0 {
        return 0.0;
    }
    model / (sum + model)
}

/// The ranked entry the table compares against.
///
/// Prefers the entry named by `selected`; falls back to the first valid
/// entry when the name is absent or not present in the ranking.
fn selection_entry<'a>(
    ranked: &'a [RankedCandidate],
    selected: Option<&str>,
) -> Option<&'a RankedCandidate> {
    if let Some(name) = selected {
        let named = ranked
            .iter()
            .find(|entry| entry.name == name && entry.discarded.is_none());
        if let Some(entry) = named {
            return Some(entry);
        }
    }
    ranked.iter().find(|entry| entry.discarded.is_none())
}

/// Impedance response of a ranked candidate at its fitted parameters.
///
/// Returns `None` when the candidate is not in the pool, its code does not
/// parse, or its parameter vector does not match the circuit's parameter
/// count.
fn response_of(
    candidates: &[Candidate<'_>],
    entry: &RankedCandidate,
    frequencies: &[f64],
) -> Option<Vec<Complex64>> {
    let candidate = candidates
        .iter()
        .find(|candidate| candidate.name == entry.name && candidate.fit.circuit == entry.circuit)?;
    response_of_fit(candidate.fit, frequencies)
}

/// Impedance response of a fit at its estimated parameters.
fn response_of_fit(fit: &FitResult, frequencies: &[f64]) -> Option<Vec<Complex64>> {
    let circuit: Circuit = fit.circuit.parse().ok()?;
    let parameters = fit
        .parameters
        .iter()
        .map(|estimate| estimate.value)
        .collect::<Vec<_>>();
    if parameters.len() != circuit.param_count() {
        return None;
    }
    Some(circuit.simulate(frequencies, &parameters))
}

/// Physical equivalence class of a circuit code, or the empty string when it
/// does not parse.
fn equivalence_class(circuit: &str) -> String {
    circuit
        .parse::<Circuit>()
        .map(|circuit| equivalence_signature(&circuit.root))
        .unwrap_or_default()
}
