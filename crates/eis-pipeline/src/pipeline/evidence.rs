//! Evidence combination: quality control, Lin-KK and the ML veto.
//!
//! `apply_evidence` folds the QC/Lin-KK verdicts into the ranking decision
//! (roadmap §23) and `reject_ml_disagreement` vetoes a strong ML/physics
//! disagreement while preserving the physical evidence.

use eis_fit::decision::{Decision, DecisionStatus};
use eis_fit::kk::KkReport;
use eis_fit::quality::{QualityReport, TrainSufficiencyReport};

/// Combines QC, Lin-KK and train sufficiency with the ranking decision.
///
/// A spectrum marked unusable for fitting or a failed Lin-KK validation forces
/// `Rejected` with an explicit reason and recommended actions, preserving the
/// decision's own warnings. An insufficient training subset (the current contract) also
/// rejects the selection, but with a distinct reason and without touching the
/// measurement verdict: the data is valid, the experiment is not. Otherwise the
/// decision is returned unchanged.
pub(crate) fn apply_evidence(
    decision: Decision,
    quality: &QualityReport,
    kk: &KkReport,
    train_sufficiency: Option<&TrainSufficiencyReport>,
) -> Decision {
    let mut reasons = Vec::new();
    if !quality.usable_for_fitting {
        reasons.push("quality control: spectrum unusable for fitting".to_string());
    }
    // `KkReport.status` is the string `pass`/`conditional_pass`/`fail`.
    if kk.status == "fail" {
        reasons.push("Lin-KK validation failed".to_string());
    }
    if let Some(report) = train_sufficiency {
        if !report.is_usable() {
            let detail = if report.reason_codes.is_empty() {
                "insufficient training subset".to_string()
            } else {
                report.reason_codes.join(", ")
            };
            reasons.push(format!("train subset insufficient: {detail}"));
        }
    }
    if reasons.is_empty() {
        return decision;
    }
    let reason = reasons.join("; ");
    let mut warnings = decision.warnings;
    warnings.push(reason.clone());
    let quality_rejected = !quality.usable_for_fitting || kk.status == "fail";
    Decision {
        status: DecisionStatus::Rejected,
        abstain: true,
        reason: Some(reason),
        selected: None,
        selected_circuit: None,
        recommended_actions: if quality_rejected {
            vec![
                "review data quality and consistency".to_string(),
                "collect replicates".to_string(),
                "extend the frequency range".to_string(),
            ]
        } else {
            vec![
                "use a wider split fraction or a scheme that keeps the band".to_string(),
                "collect replicates".to_string(),
                "extend the frequency range".to_string(),
            ]
        },
        warnings,
        equivalent_variants: decision.equivalent_variants,
        active_frequencies: Vec::new(),
        evidence_band: None,
        frequency_directive: None,
        // The table is what the operator needs most in a rejection: it
        // shows what was tried and how far each alternative was from the
        // selection.
        hypotheses: decision.hypotheses,
    }
}

/// Rejects an ML/physics disagreement while preserving the physical evidence.
///
/// The previous warnings, recommended actions, active frequencies, evidence
/// band, directive and hypothesis table are carried into the rejected
/// decision, and the veto reason is added both as the decision reason and as
/// a warning.
pub(crate) fn reject_ml_disagreement(decision: Decision) -> Decision {
    let reason = "strong disagreement between ML and physical evidence";
    let mut warnings = decision.warnings;
    warnings.push(reason.to_string());
    let mut recommended_actions = decision.recommended_actions;
    recommended_actions.push("collect replicates to separate the topologies".to_string());
    recommended_actions.push("extend the frequency range".to_string());
    Decision {
        status: DecisionStatus::Rejected,
        abstain: true,
        reason: Some(reason.to_string()),
        selected: None,
        selected_circuit: None,
        recommended_actions,
        warnings,
        equivalent_variants: decision.equivalent_variants,
        active_frequencies: decision.active_frequencies,
        evidence_band: decision.evidence_band,
        frequency_directive: decision.frequency_directive,
        hypotheses: decision.hypotheses,
    }
}
