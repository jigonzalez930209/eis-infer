//! Gate D3.2 wiring: the design evidence attached to the decision.
//!
//! The decision layer already computes the active frequencies, the ΔAICc
//! evidence band and the next-measurement directive; this module surfaces
//! them on the pipeline's decision (the directive message also lands in the
//! recommended actions) so the Markdown/JSON report carries the gate output.

use crate::config::AnalysisConfig;
use eis_core::Spectrum;
use eis_fit::decision::{
    active_frequencies, evidence_band, frequency_directive, top_delta_aicc, Decision,
    DecisionStatus,
};
use eis_fit::stats::{Candidate, RankedCandidate};

/// Attaches the gate D3.2 evidence to `decision`.
///
/// The active frequencies are computed for tied evidence (`Qualified`) as
/// before; the evidence band is always reported when two usable identifiable
/// candidates exist, and the directive (ambiguous evidence only) also joins
/// the recommended actions.
pub(crate) fn surface_design_evidence(
    decision: &mut Decision,
    spectrum: &Spectrum,
    candidates: &[Candidate<'_>],
    ranked: &[RankedCandidate],
    config: &AnalysisConfig,
) {
    if decision.status == DecisionStatus::Qualified && decision.active_frequencies.is_empty() {
        let frequencies = frequencies_of(spectrum);
        decision.active_frequencies = active_frequencies(candidates, ranked, &frequencies, 3);
    }
    let frequencies = frequencies_of(spectrum);
    decision.evidence_band =
        top_delta_aicc(ranked).map(|delta| evidence_band(delta, &config.decision));
    if let Some(directive) = frequency_directive(candidates, ranked, &frequencies, &config.decision)
    {
        if !decision
            .recommended_actions
            .iter()
            .any(|action| action == &directive.message)
        {
            decision.recommended_actions.push(directive.message.clone());
        }
        decision.frequency_directive = Some(directive);
    }
}

/// Measured frequencies in the spectrum's stored order.
fn frequencies_of(spectrum: &Spectrum) -> Vec<f64> {
    spectrum
        .points
        .iter()
        .map(|point| point.frequency_hz)
        .collect()
}
