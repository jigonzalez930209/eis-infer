//! Instrument-accuracy parsimony.
//!
//! The information criteria judge a model against the measurement noise. On a
//! clean measurement the noise can sit an order of magnitude below the
//! instrument's accuracy: the AICc then attributes every systematic deviation
//! of the instrument (lead inductance, gain and phase error, a capacitor's
//! dielectric loss) to the cell, and a network built from three discrete parts
//! is reported as a five-element circuit with non-identifiable extras.
//!
//! When the Lin-KK residual is far below the accuracy, the selection is the
//! simplest submodel of the AICc winner (a chain of reductions and CPE-to-C
//! specialisations, `candidates::nesting::extends`) whose fit stays within the
//! accuracy. Spectra as noisy as the accuracy, and spectra without measurement
//! noise, are untouched.

use std::collections::HashSet;

use eis_core::{commutative_signature, series_spine, Circuit, ElementKind};
use eis_fit::kk::KkReport;
use eis_fit::stats::{rank_candidates, RankedCandidate};
use serde::{Deserialize, Serialize};

use super::fit_pool::{FitContext, FitPool};
use super::helpers::successful_pairs;
use crate::candidates::nesting::{extends, submodels};
use crate::candidates::{data_ranges, Candidate};

/// Default relative accuracy of a potentiostat over its mid band (0.3 % of
/// |Z|), the order of magnitude commercial instruments specify.
pub const DEFAULT_INSTRUMENT_ACCURACY: f64 = 0.003;

/// The rule applies only when the Lin-KK residual is at most this fraction of
/// the accuracy: only then can the data resolve structure the instrument
/// cannot vouch for.
pub const RESOLUTION_FRACTION: f64 = 0.25;

/// Smallest stochastic error (per component, fraction of |Z|, from the
/// Lin-KK error profile) of a measured spectrum. A model-generated spectrum
/// whose residual still falls with the ladder has a stochastic error at the
/// ladder's level: at most 3.7e-5 on the 52 exact spectra of test 3, against
/// at least 1.3e-4 on 268 clean measured spectra (mustafa Hioki, galeotti,
/// buchicchio). The floor is the log-midpoint of the two.
pub const MEASURED_STOCHASTIC_FLOOR: f64 = 7e-5;

/// Submodels of the AICc winner fitted for the rule, at most.
pub const SUBMODEL_LIMIT: usize = 96;

/// A declared instrument accuracy says the spectrum was measured. Lin-KK
/// calls a spectrum noise-free on two grounds: a residual below the scale no
/// instrument reaches ([`eis_fit::kk::NOISE_FREE_RANKING_FLOOR`]), or a small
/// residual still falling with the ladder. The second is also what a
/// measurement far cleaner than the ladder's resolution looks like (a
/// high-precision cell tester); asking a library circuit to reproduce such a
/// spectrum to [`eis_fit::kk::NOISE_FREE_EXACT_FIT`] would contradict the
/// declared instrument, so it is treated as measured, provided the residuals
/// carry stochastic error a measurement has (`stochastic`, from the Lin-KK
/// error profile, at least [`MEASURED_STOCHASTIC_FLOOR`]): an exact,
/// model-generated spectrum keeps its flag even under a declared accuracy.
/// Returns true when the flag was cleared.
pub fn measured_at_declared_accuracy(
    lin_kk: &mut KkReport,
    accuracy: f64,
    stochastic: Option<f64>,
) -> bool {
    let measured = accuracy > 0.0
        && lin_kk.noise_free
        && lin_kk.relative_rms >= eis_fit::kk::NOISE_FREE_RANKING_FLOOR
        && stochastic.is_some_and(|sigma| sigma >= MEASURED_STOCHASTIC_FLOOR);
    if measured {
        lin_kk.noise_free = false;
        lin_kk.warnings.push(format!(
            "Lin-KK residual {:.1e} still falls with the ladder, but the instrument accuracy is declared: the spectrum is treated as measured",
            lin_kk.relative_rms
        ));
    }
    measured
}

/// True when the measurement resolves structure below the instrument
/// accuracy: it carries measurement noise, passes Lin-KK, and its Lin-KK
/// residual is at most [`RESOLUTION_FRACTION`] of the accuracy.
pub fn resolves_below_accuracy(lin_kk: &KkReport, accuracy: f64) -> bool {
    accuracy > 0.0
        && !lin_kk.noise_free
        && lin_kk.status != "fail"
        && lin_kk.relative_rms <= RESOLUTION_FRACTION * accuracy
}

impl FitPool {
    /// Fits the submodels of the current AICc winner (its reductions and
    /// CPE-to-capacitor specialisations, `nesting::submodels`) that the pool
    /// lacks, so the rule can find the simplest one within the accuracy
    /// whatever the library proposed. Returns the number fitted.
    pub(super) fn fit_accuracy_submodels(&mut self, context: &FitContext<'_>) -> usize {
        let winner = {
            let pairs = successful_pairs(&self.candidates, &self.fits);
            let ranked =
                rank_candidates(&pairs, false, context.config.decision.parsimony_delta_aicc);
            match ranked.first().filter(|entry| entry.discarded.is_none()) {
                Some(entry) => entry.circuit.clone(),
                None => return 0,
            }
        };
        let Ok(outer) = winner.parse::<Circuit>() else {
            return 0;
        };
        let present = self
            .candidates
            .iter()
            .map(|candidate| commutative_signature(&candidate.circuit.root))
            .collect::<HashSet<_>>();
        let keep_series = has_series_resistance(&outer);
        let missing = submodels(&outer, usize::MAX)
            .into_iter()
            .filter(|circuit| !keep_series || has_series_resistance(circuit))
            .filter(|circuit| !present.contains(&commutative_signature(&circuit.root)))
            .take(SUBMODEL_LIMIT)
            .map(|circuit| Candidate {
                name: format!("submodel {}", circuit.code),
                ranges: data_ranges(&circuit, context.spectrum, context.drt),
                circuit,
                sources: vec!["accuracy".to_string()],
            })
            .collect::<Vec<_>>();
        let count = missing.len();
        let warm = vec![Vec::new(); count];
        self.fit_and_extend(context, missing, warm);
        count
    }
}

/// Minimum declared accuracy at which the all-candidates scope is allowed.
///
/// The scope is a measured-data policy for a chain whose accuracy is at least
/// this large. At the high-precision default (0.3 %) the AICc ordering carries
/// real information about CPE/C and distributed-element differences; searching
/// every candidate within 0.3 % over-simplifies the synthetic spectra. At 1 %
/// and above, structure below the accuracy is not attributed to the cell.
pub const ALL_CANDIDATES_MIN_ACCURACY: f64 = 0.01;

/// Whether the all-candidates accuracy scope is active at this declared
/// accuracy. The scope is a measured-data policy; below the 1 % floor the
/// nested/default accuracy rule is used unchanged.
pub fn all_candidates_active(accuracy: f64) -> bool {
    accuracy >= ALL_CANDIDATES_MIN_ACCURACY
}

/// The selection made at instrument accuracy.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct AccuracySelection {
    /// The submodel selected (circuit code).
    pub circuit: String,
    /// The AICc winner it replaced.
    pub aicc_winner: String,
    /// The instrument accuracy applied (fraction of |Z|).
    pub accuracy: f64,
    /// Relative RMSE of the selected submodel.
    pub relative_rmse: f64,
    /// Its AICc above the winner's.
    pub delta_aicc: f64,
}

impl AccuracySelection {
    /// The report warning that records the selection.
    pub fn warning(&self) -> String {
        format!(
            "structure below the instrument accuracy: '{}' fits within {:.2} % of |Z| \
             (relative RMSE {:.2e}); the extra structure of the AICc winner '{}' \
             (ΔAICc {:.1}) is not attributed to the cell",
            self.circuit,
            100.0 * self.accuracy,
            self.relative_rmse,
            self.aicc_winner,
            self.delta_aicc,
        )
    }
}

/// Moves the simplest submodel of the AICc winner that fits within the
/// instrument accuracy to the top of the ranking, when the measurement
/// resolves structure below the accuracy. Returns the record of the move, or
/// `None` when the rule does not apply.
pub fn accuracy_reduction(
    ranked: &mut Vec<RankedCandidate>,
    lin_kk: &KkReport,
    accuracy: f64,
    all_candidates: bool,
) -> Option<AccuracySelection> {
    if accuracy <= 0.0 {
        return None;
    }
    if all_candidates && all_candidates_active(accuracy) {
        // Declared-accuracy constrained parsimony: the simplest certified
        // model that fits within the accuracy, without requiring it to be a
        // submodel of the AICc winner. The AICc winner can be a different
        // topology (a two-arc model for a one-arc measurement); the nested
        // rule would then miss the simpler built circuit.
        return reduce_all_within(ranked, accuracy);
    }
    resolves_below_accuracy(lin_kk, accuracy)
        .then(|| reduce_within(ranked, accuracy))
        .flatten()
}

/// The move for the all-candidates scope: among every converged candidate
/// within `accuracy`, choose the one with the fewest parameters, then the
/// fewest non-ideal elements, then the lowest AICc. The series-resistance
/// guard is kept: a model without the ohmic series element is not a physical
/// competitor for a measured cell.
pub(super) fn reduce_all_within(
    ranked: &mut Vec<RankedCandidate>,
    accuracy: f64,
) -> Option<AccuracySelection> {
    let winner = ranked.first().filter(|entry| entry.discarded.is_none())?;
    let aicc_winner = winner.circuit.clone();
    let winner_aicc = winner.statistics.aicc;
    let best = ranked
        .iter()
        .enumerate()
        .filter_map(|(index, entry)| {
            let circuit = entry.circuit.parse::<Circuit>().ok()?;
            (entry.discarded.is_none()
                && entry.converged
                && entry.relative_rmse <= accuracy
                && has_series_resistance(&circuit)
                && has_reactive_element(&circuit))
            .then(|| (index, non_ideal_elements(&circuit), entry))
        })
        .min_by(|(_, a_extra, a), (_, b_extra, b)| {
            a.statistics
                .parameters
                .cmp(&b.statistics.parameters)
                .then(a_extra.cmp(b_extra))
                .then(a.statistics.aicc.total_cmp(&b.statistics.aicc))
        })?;
    // If the AICc winner is already the simplest model within accuracy, there
    // is no move. This is the difference from the nested rule: the all-
    // candidates scope must not promote a more complex alternative merely
    // because the winner is excluded from the comparison.
    if best.0 == 0 {
        return None;
    }
    let chosen = ranked.remove(best.0);
    let selection = AccuracySelection {
        circuit: chosen.circuit.clone(),
        aicc_winner,
        accuracy,
        relative_rmse: chosen.relative_rmse,
        delta_aicc: chosen.statistics.aicc - winner_aicc,
    };
    ranked.insert(0, chosen);
    Some(selection)
}

/// True when a resistor sits on the series spine: the ohmic resistance every
/// measured cell has (electrolyte, contacts, leads).
fn has_series_resistance(circuit: &Circuit) -> bool {
    circuit
        .elements()
        .iter()
        .zip(series_spine(circuit))
        .any(|(element, on_spine)| on_spine && element.kind == ElementKind::R)
}

/// True when the circuit has a reactive element (C, L, CPE, distributed or
/// any non-resistor). A frequency-independent resistor is never a physical
/// answer for a measured spectrum that carries reactance; excluding it from
/// the all-candidates accuracy rule prevents a small arc being flattened to
/// `R0` below the declared accuracy.
fn has_reactive_element(circuit: &Circuit) -> bool {
    circuit
        .elements()
        .iter()
        .any(|element| element.kind != ElementKind::R)
}

/// Elements other than ideal resistors, capacitors and inductors.
fn non_ideal_elements(circuit: &Circuit) -> usize {
    circuit
        .elements()
        .iter()
        .filter(|element| {
            !matches!(
                element.kind,
                ElementKind::R | ElementKind::C | ElementKind::L
            )
        })
        .count()
}

/// The move itself: among the converged submodels of the leader within
/// `accuracy`, the one with the fewest parameters, then the fewest non-ideal
/// elements, then the lowest AICc. A submodel keeps the leader's series
/// resistance: without it a distributed element degenerates into one (a
/// Gerischer of vanishing time constant is a resistor) and the "simpler"
/// model is the same network in disguise.
pub(super) fn reduce_within(
    ranked: &mut Vec<RankedCandidate>,
    accuracy: f64,
) -> Option<AccuracySelection> {
    let winner = ranked.first().filter(|entry| entry.discarded.is_none())?;
    let outer: Circuit = winner.circuit.parse().ok()?;
    let keep_series = has_series_resistance(&outer);
    let index = ranked
        .iter()
        .enumerate()
        .skip(1)
        .filter_map(|(index, entry)| {
            let inner = entry.circuit.parse::<Circuit>().ok()?;
            (entry.discarded.is_none()
                && entry.converged
                && entry.relative_rmse <= accuracy
                && (!keep_series || has_series_resistance(&inner))
                && extends(&outer, &inner))
            .then(|| (index, non_ideal_elements(&inner), entry))
        })
        .min_by(|(_, a_extra, a), (_, b_extra, b)| {
            a.statistics
                .parameters
                .cmp(&b.statistics.parameters)
                .then(a_extra.cmp(b_extra))
                .then(a.statistics.aicc.total_cmp(&b.statistics.aicc))
        })
        .map(|(index, _, _)| index)?;
    let chosen = ranked.remove(index);
    let selection = AccuracySelection {
        circuit: chosen.circuit.clone(),
        aicc_winner: ranked[0].circuit.clone(),
        accuracy,
        relative_rmse: chosen.relative_rmse,
        delta_aicc: chosen.statistics.aicc - ranked[0].statistics.aicc,
    };
    ranked.insert(0, chosen);
    Some(selection)
}
