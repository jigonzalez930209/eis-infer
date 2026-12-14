//! Emission of the descriptive confidence set and model-set decision.
//!
//! The block is derived from the stored the result contract report and a one-seed aggregate; it
//! never refits or reranks. Keeping it in its own module protects the 500-line
//! budget of `report/model/mod.rs`.

use super::analysis::{
    AggregatedTop5, CompetitionConditions, ConfidenceCriteria, ConfidenceSet, DecisionCriteria,
    ModelSetDecision, SeedEvidence,
};
use super::ResultSchema;

/// Builds the confidence set and decision for one report.
///
/// `absolute_fit_limit` is the effective relative-RMSE limit used by the
/// `LibraryInsufficient` gate; `data_valid` records whether the measurement
/// passed QC and Lin-KK; `train_sufficient` records whether the training
/// subset supports the fit (false only when a split left it insufficient).
pub(crate) fn decision_for_spectrum(
    report: &ResultSchema,
    aggregate: &AggregatedTop5,
    data_valid: bool,
    train_sufficient: bool,
    absolute_fit_limit: f64,
) -> (ConfidenceSet, ModelSetDecision) {
    let criteria = DecisionCriteria {
        absolute_fit_limit: Some(absolute_fit_limit),
        ..DecisionCriteria::default()
    };
    decision_for_spectrum_with(report, aggregate, data_valid, train_sufficient, criteria)
}

/// Recomputes the descriptive decision from a stored report under explicit
/// criteria. It never refits and never reranks.
pub fn decision_for_spectrum_with(
    report: &ResultSchema,
    aggregate: &AggregatedTop5,
    data_valid: bool,
    train_sufficient: bool,
    mut criteria: DecisionCriteria,
) -> (ConfidenceSet, ModelSetDecision) {
    let confidence_criteria = ConfidenceCriteria {
        delta_aicc_window: criteria
            .topology_support_window
            .unwrap_or(ConfidenceCriteria::default().delta_aicc_window),
        ..ConfidenceCriteria::default()
    };
    let confidence = ConfidenceSet::from_report(report, Some(aggregate), confidence_criteria);
    let prediction = report
        .split
        .as_ref()
        .and_then(|split| split.support_prediction.as_ref());
    criteria.residuals_independent = report.decision.residuals_independent.unwrap_or(true);
    criteria.drift_corrected = report.decision.drift_corrected.unwrap_or(false);
    criteria.calibration_identifiable = report
        .calibration
        .as_ref()
        .is_none_or(|calibration| calibration.identifiable);
    criteria.accuracy_primary = report
        .decision
        .accuracy_primary
        .clone()
        .zip(report.decision.instrument_accuracy);
    let decision = ModelSetDecision::from_aggregate(
        aggregate,
        Some(&confidence),
        prediction,
        data_valid,
        train_sufficient,
        criteria,
    );
    (confidence, decision)
}

/// Evaluates every competition condition of the cascade on a stored report,
/// with the same support set, error-model flag and instrument-accuracy primary
/// as `decision_for_spectrum_with`. It never refits and never reranks.
pub fn competition_conditions_with(
    report: &ResultSchema,
    aggregate: &AggregatedTop5,
    mut criteria: DecisionCriteria,
) -> Option<CompetitionConditions> {
    let prediction = report
        .split
        .as_ref()
        .and_then(|split| split.support_prediction.as_ref());
    criteria.residuals_independent = report.decision.residuals_independent.unwrap_or(true);
    criteria.drift_corrected = report.decision.drift_corrected.unwrap_or(false);
    criteria.calibration_identifiable = report
        .calibration
        .as_ref()
        .is_none_or(|calibration| calibration.identifiable);
    criteria.accuracy_primary = report
        .decision
        .accuracy_primary
        .clone()
        .zip(report.decision.instrument_accuracy);
    ModelSetDecision::competition_conditions(aggregate, prediction, &criteria)
}

/// Adds the optional decision block to a the result contract report in place.
pub(crate) fn attach_to(
    report: &mut ResultSchema,
    data_valid: bool,
    train_sufficient: bool,
    absolute_fit_limit: f64,
) {
    let evidence = SeedEvidence::from_report(report);
    let aggregate = AggregatedTop5::from_evidence(
        report.spectrum_id.clone(),
        report.dataset_hash.clone(),
        &[evidence],
        report.ranking.raw_top5.k.max(1),
    );
    let (confidence, decision) = decision_for_spectrum(
        report,
        &aggregate,
        data_valid,
        train_sufficient,
        absolute_fit_limit,
    );
    report.confidence_set = Some(confidence);
    report.model_set_decision = Some(decision);
}
