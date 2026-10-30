//! The hypothesis table on the decision.
//!
//! The ranking says which model wins the information criterion; the table
//! says what else was fitted, how far each alternative is from the selection
//! in the impedance space, and whether the measurement can tell them apart.
//! It is built for every analysis — including a rejection, where "what was
//! tried and why it failed" is the most useful thing the report can carry.

use eis_core::Spectrum;
use eis_fit::decision::{hypothesis_table, Comparison, Decision, NonInferiority};
use eis_fit::stats::{Candidate, RankedCandidate};

/// Attaches the hypothesis table to `decision`.
///
/// The table covers every ranked candidate, discarded ones included. The
/// discrepancies are measured against the model the decision selected; when
/// the decision abstains, the AICc winner is used instead, so an abstention
/// still reports the competition that produced it. The caller's comparison
/// model (when given) joins the table as a flagged row.
///
/// `non_inferiority` states the physical non-inferiority policy: a reference
/// the selection dominates carries the `dominates_reference` flag.
pub(crate) fn surface_hypothesis_table(
    decision: &mut Decision,
    spectrum: &Spectrum,
    candidates: &[Candidate<'_>],
    ranked: &[RankedCandidate],
    comparison: Option<&Comparison<'_>>,
    non_inferiority: &NonInferiority,
) {
    let frequencies = spectrum
        .points
        .iter()
        .map(|point| point.frequency_hz)
        .collect::<Vec<_>>();
    decision.hypotheses = hypothesis_table(
        candidates,
        ranked,
        &frequencies,
        decision.selected.as_deref(),
        comparison,
        non_inferiority,
    );
}
