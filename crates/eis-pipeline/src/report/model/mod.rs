//! the legacy report → the result contract result contract.
//!
//! The conversion is deliberately lossless where the legacy report has the information and
//! explicit where it does not. Missing diagnostics are `null`, and the
//! `migration.missing_fields` list names them; the converter never invents a
//! gradient, a per-start record or a stability run.

pub mod analysis;
mod contract;
mod error;
pub(crate) mod model_set;
mod multistarts;
mod top5;

pub use analysis::{
    aggregate_reports, reconstruct_top5_from_ranking, AggregatedModel, AggregatedTop5,
    CandidateSetFingerprint, ConfidenceCriteria, ConfidenceMember, ConfidenceSet, DecisionCriteria,
    DecisionState, FeatureConsensusEntry, LoadedReport, LoadedReports, PredictionPoint,
    PredictionSample, PredictionSeries, SeedEvidence, SeedTransition, SkippedReport,
    SpectrumModelSet, Top5AnalysisReport, Top5ExternalComparison, Top5FeatureConsensus,
    Top5PredictionEnvelope, Top5StabilitySummary, TransitionCause, WinnerChain, WinnerTransition,
};
pub use contract::{
    BasinSweepEntry, CalibrationEvidence, CandidateDefinition, CandidateSection, DecisionResult,
    FitAttempt, FitSection, FittedCandidate, MigrationInfo, MultistartSummary, RankedModel,
    RankingEntry, RankingResult, ResultSchema, StabilitySummary, StageChange, StartDiagnostic,
    TerminationReason, TopKModels, SCHEMA_VERSION,
};
pub use error::{ErrorCode, ErrorContext, TypedError};
pub use model_set::{competition_conditions_with, decision_for_spectrum_with};

use crate::report::AnalysisReport;
use eis_core::{commutative_signature, Circuit};
use eis_fit::decision::{effective_max_relative_rmse, DecisionConfig, DecisionStatus};
use eis_fit::fitting::FitResult;
use multistarts::multistart_summary;
use sha2::{Digest, Sha256};
use std::collections::BTreeMap;
use std::path::Path;
use top5::top_five;

impl ResultSchema {
    /// Builds the result contract from a the legacy report without refitting or reranking.
    pub fn from_analysis(report: &AnalysisReport) -> Self {
        let sources = source_map(report);
        let mut definitions: BTreeMap<String, CandidateDefinition> = BTreeMap::new();
        for entry in &report.ranked {
            definitions.insert(
                entry.circuit.clone(),
                CandidateDefinition {
                    name: entry.name.clone(),
                    circuit: entry.circuit.clone(),
                    sources: sources.get(&entry.circuit).cloned().unwrap_or_default(),
                },
            );
        }
        for fit in &report.fits {
            definitions
                .entry(fit.circuit.clone())
                .or_insert_with(|| CandidateDefinition {
                    name: fit.circuit.clone(),
                    circuit: fit.circuit.clone(),
                    sources: sources.get(&fit.circuit).cloned().unwrap_or_default(),
                });
        }
        let definitions = definitions.into_values().collect::<Vec<_>>();
        let attempts = report
            .fits
            .iter()
            .enumerate()
            .map(|(index, fit)| {
                fit_attempt(
                    fit,
                    report.fit_diagnostics.get(index).and_then(Option::as_ref),
                )
            })
            .collect::<Vec<_>>();
        let fitted = report
            .fits
            .iter()
            .map(|fit| fitted_candidate(fit, &definitions))
            .collect::<Vec<_>>();
        let ranking = ranking_result(report);
        let decision = decision_result(report);
        let error = typed_error(report);
        let missing = missing_fields(report);
        let mut schema = Self {
            schema_version: SCHEMA_VERSION.to_string(),
            engine_commit: report.manifest.engine_commit.clone(),
            library_version: report.manifest.library_version.clone(),
            config_hash: report.manifest.config_hash.clone(),
            dataset_hash: report.input.source_hash.clone(),
            run_id: report.run_id.clone(),
            spectrum_id: report
                .manifest
                .spectrum_id
                .clone()
                .unwrap_or_else(|| report.input.file_name.clone()),
            seed: report
                .manifest
                .seed
                .or_else(|| report.manifest.seeds.first().copied()),
            candidate: CandidateSection { definitions },
            fit: FitSection { attempts, fitted },
            ranking,
            decision,
            multistarts: multistart_summary(report),
            split: report.split.clone(),
            calibration: report.calibration.clone(),
            top5_uncertainty: report.top5_uncertainty.clone(),
            confidence_set: None,
            model_set_decision: None,
            stability: StabilitySummary {
                available: false,
                runs: 0,
                modal_top1: None,
                modal_top1_frequency: None,
                modal_class: None,
                modal_class_frequency: None,
                topology_entropy: None,
                normalized_entropy: None,
                modal_margin: None,
                production_seed_matches_modal: None,
                note: "A single the legacy report run has no seed ensemble; stability is a separate campaign."
                    .to_string(),
            },
            error,
            migration: MigrationInfo {
                from_schema: "1".to_string(),
                missing_fields: missing,
                notes: "Options are null when the legacy report did not preserve the field; no value is invented."
                    .to_string(),
            },
        };
        // A measurement that changed during the sweep is not valid data for
        // any circuit, but the run still states its best circuit: the state
        // says not to trust it, the decision is not withdrawn.
        let data_valid = report.quality.usable_for_fitting
            && report.lin_kk.status != "fail"
            && !report.lin_kk.sweep_drift;
        let train_sufficient = report
            .split
            .as_ref()
            .and_then(|split| split.train_sufficiency.as_ref())
            .is_none_or(|report| report.is_usable());
        let absolute_limit = effective_max_relative_rmse(
            &DecisionConfig::default(),
            Some(report.lin_kk.high_frequency_residual),
        );
        schema.decision.data_valid = Some(data_valid);
        // The information criterion assumes independent errors. Serially
        // correlated residuals (the Lin-KK runs test, on a spectrum that
        // carries noise) leave its ranking overconfident, unless their
        // structured part is below the declared instrument accuracy (graded
        // validity `sub_instrument_bias`).
        schema.decision.residuals_independent = Some(
            report.lin_kk.noise_free
                || report
                    .lin_kk
                    .residual_runs_z
                    .is_none_or(|z| z >= eis_fit::kk::STRUCTURED_RUNS_Z)
                || report.lin_kk.validity == Some(eis_fit::kk::KkValidity::SubInstrumentBias),
        );
        if report.lin_kk.corrected_drift.is_some() {
            schema.decision.drift_corrected = Some(true);
        }
        schema.decision.effective_max_relative_rmse = Some(absolute_limit);
        if let Some(selection) = &report.accuracy_selection {
            schema.decision.accuracy_primary = Some(selection.circuit.clone());
            schema.decision.instrument_accuracy = Some(selection.accuracy);
        }
        // On a spectrum without measurement noise the decision state asks for
        // an exact reproduction: a library circuit that only approximates the
        // spectrum is not its generating circuit.
        let state_fit_limit = if report.lin_kk.noise_free {
            eis_fit::kk::NOISE_FREE_EXACT_FIT
        } else {
            absolute_limit
        };
        model_set::attach_to(&mut schema, data_valid, train_sufficient, state_fit_limit);
        schema
    }

    /// Reads a the result contract report.
    ///
    /// # Errors
    ///
    /// Fails when the file is missing or invalid JSON.
    pub fn load_json(path: impl AsRef<Path>) -> anyhow::Result<Self> {
        let text = std::fs::read_to_string(path)?;
        Ok(serde_json::from_str(&text)?)
    }

    /// Writes the result contract report as deterministic pretty JSON.
    ///
    /// # Errors
    ///
    /// Fails when the file cannot be created or serialized.
    pub fn save_json(&self, path: impl AsRef<Path>) -> anyhow::Result<()> {
        std::fs::write(path, self.to_deterministic_json()?)?;
        Ok(())
    }

    /// Deterministic pretty JSON for golden comparisons.
    ///
    /// # Errors
    ///
    /// Fails only if serde cannot serialize the value.
    pub fn to_deterministic_json(&self) -> anyhow::Result<String> {
        Ok(serde_json::to_string_pretty(self)?)
    }
}

fn finite(value: f64) -> Option<f64> {
    value.is_finite().then_some(value)
}

fn source_map(report: &AnalysisReport) -> BTreeMap<String, Vec<String>> {
    let mut map = BTreeMap::new();
    if let Some(trace) = &report.trace {
        for candidate in &trace.candidates {
            let mut sources = candidate.sources.clone();
            sources.sort();
            sources.dedup();
            map.insert(candidate.circuit.clone(), sources);
        }
    }
    map
}

fn fit_attempt(
    fit: &FitResult,
    diagnostics: Option<&eis_fit::fitting::FitDiagnostics>,
) -> FitAttempt {
    let certification =
        eis_fit::fitting::certify_fit(fit, &eis_fit::fitting::CertificationConfig::default());
    let certification_status = match certification.status {
        eis_fit::fitting::CertificationStatus::Certified => "certified",
        eis_fit::fitting::CertificationStatus::Uncertified => "uncertified",
        eis_fit::fitting::CertificationStatus::Failed => "failed",
        eis_fit::fitting::CertificationStatus::Unknown => "unknown",
    };
    let at_bound = fit
        .parameters
        .iter()
        .filter(|parameter| parameter.at_bound)
        .map(|parameter| parameter.name.clone())
        .collect::<Vec<_>>();
    let all_finite = fit.rss.is_finite() && fit.rmse.is_finite() && fit.relative_rmse.is_finite();
    let singular = fit
        .condition_estimate
        .is_some_and(|condition| condition > 1e12)
        || fit
            .warnings
            .iter()
            .any(|warning| warning.to_lowercase().contains("singular"));
    let line_search = fit
        .warnings
        .iter()
        .any(|warning| warning.to_lowercase().contains("line search"));
    FitAttempt {
        circuit: fit.circuit.clone(),
        termination_reason: termination(fit, all_finite),
        optimizer_terminated: fit.converged || fit.stalled || !all_finite,
        fit_certified: certification.status == eis_fit::fitting::CertificationStatus::Certified,
        certification: certification_status.to_string(),
        certification_reasons: certification.reasons,
        iteration_count: Some(fit.iterations),
        function_evaluation_count: Some(fit.evaluations),
        gradient_norm: diagnostics.and_then(|item| item.gradient_norm),
        step_norm: diagnostics.and_then(|item| item.step_norm),
        objective_delta: diagnostics.and_then(|item| item.objective_delta),
        active_bound_count: at_bound.len(),
        active_bound_parameters: at_bound,
        normal_matrix_condition_estimate: fit.condition_estimate.and_then(finite),
        jacobian_rank: diagnostics.and_then(|item| item.jacobian_rank),
        nan_or_overflow: !all_finite,
        singular_normal_matrix: singular,
        line_search_failure: line_search,
        rss: finite(fit.rss),
        relative_rmse: finite(fit.relative_rmse),
        warnings: fit.warnings.clone(),
    }
}

fn termination(fit: &FitResult, finite: bool) -> TerminationReason {
    if !finite {
        return TerminationReason::InvalidObjective;
    }
    if fit.converged {
        return TerminationReason::ConvergedObjective;
    }
    if fit.stalled {
        return TerminationReason::Stalled;
    }
    if fit.evaluations >= 100_000 {
        return TerminationReason::MaxEvaluations;
    }
    if fit.iterations >= 100 {
        return TerminationReason::MaxIterations;
    }
    TerminationReason::Unknown
}

fn fitted_candidate(fit: &FitResult, definitions: &[CandidateDefinition]) -> FittedCandidate {
    let definition = definitions.iter().find(|item| item.circuit == fit.circuit);
    FittedCandidate {
        name: definition
            .map(|item| item.name.clone())
            .unwrap_or_else(|| fit.circuit.clone()),
        circuit: fit.circuit.clone(),
        sources: definition
            .map(|item| item.sources.clone())
            .unwrap_or_default(),
        parameters: fit.parameters.clone(),
        covariance_available: fit.covariance.is_some(),
        warnings: fit.warnings.clone(),
    }
}

fn candidate_set_hash(values: impl IntoIterator<Item = String>) -> String {
    let mut sorted = values.into_iter().collect::<Vec<_>>();
    sorted.sort();
    let mut hasher = Sha256::new();
    for value in sorted {
        hasher.update(value.as_bytes());
        hasher.update(b"\0");
    }
    format!("{:x}", hasher.finalize())
}

pub(super) fn canonical_candidate(code: &str) -> String {
    code.parse::<Circuit>()
        .map(|circuit| commutative_signature(&circuit.root))
        .unwrap_or_else(|_| code.to_string())
}

fn ranking_result(report: &AnalysisReport) -> RankingResult {
    let (raw_top5, policy_top5) = top_five(report);
    let leader = report
        .ranked
        .iter()
        .filter(|entry| entry.converged && entry.discarded.is_none())
        .map(|entry| entry.statistics.aicc)
        .fold(f64::INFINITY, f64::min);
    let entries = report
        .ranked
        .iter()
        .enumerate()
        .map(|(index, entry)| RankingEntry {
            rank: index + 1,
            name: entry.name.clone(),
            circuit: entry.circuit.clone(),
            aicc: finite(entry.statistics.aicc),
            delta_aicc: finite(entry.statistics.aicc - leader),
            weight: finite(entry.weight),
            relative_rmse: finite(entry.relative_rmse),
            parameters: entry.statistics.parameters,
            converged: entry.converged,
            identifiable: entry.identifiable,
            worst_relative_error: entry.worst_relative_error,
            discarded: entry.discarded.clone(),
        })
        .collect::<Vec<_>>();
    let raw_objective = report
        .ranked
        .iter()
        .filter(|entry| entry.statistics.rss.is_finite())
        .min_by(|left, right| left.statistics.rss.total_cmp(&right.statistics.rss))
        .map(|entry| entry.name.clone());
    let raw_aicc = report
        .ranked
        .iter()
        .filter(|entry| entry.converged && entry.discarded.is_none())
        .min_by(|left, right| left.statistics.aicc.total_cmp(&right.statistics.aicc))
        .map(|entry| entry.name.clone());
    let post = report
        .decision
        .selected_circuit
        .clone()
        .or_else(|| report.decision.selected.clone());
    let returned = if report.decision.abstain {
        None
    } else {
        report
            .decision
            .selected_circuit
            .clone()
            .or_else(|| report.decision.selected.clone())
    };
    let mut changes = Vec::new();
    if raw_objective != raw_aicc {
        changes.push(StageChange {
            stage: "aicc_ranking".to_string(),
            from: raw_objective.clone(),
            to: raw_aicc.clone(),
            reason: "AICc penalises the parameter count of the objective winner".to_string(),
        });
    }
    if raw_aicc != post {
        changes.push(StageChange {
            stage: "decision_policy".to_string(),
            from: raw_aicc.clone(),
            to: post.clone(),
            reason: report
                .decision
                .reason
                .clone()
                .unwrap_or_else(|| "parsimony or identifiability rule".to_string()),
        });
    }
    RankingResult {
        raw_objective_winner: raw_objective,
        raw_aicc_winner: raw_aicc,
        post_parsimony_winner: post,
        returned_decision: returned,
        candidate_set_hash_raw: Some(candidate_set_hash(
            report.ranked.iter().map(|entry| entry.circuit.clone()),
        )),
        candidate_set_hash_canonical: Some(candidate_set_hash(
            report
                .ranked
                .iter()
                .map(|entry| canonical_candidate(&entry.circuit)),
        )),
        raw_top5,
        policy_top5,
        entries,
        stage_changes: changes,
    }
}

fn decision_result(report: &AnalysisReport) -> DecisionResult {
    let status = match report.decision.status {
        DecisionStatus::Valid => "valid",
        DecisionStatus::Qualified => "qualified",
        DecisionStatus::Rejected => "rejected",
    };
    DecisionResult {
        status: status.to_string(),
        abstain: report.decision.abstain,
        selected: report.decision.selected.clone(),
        selected_circuit: report.decision.selected_circuit.clone(),
        reason: report.decision.reason.clone(),
        warnings: report.decision.warnings.clone(),
        equivalent_variants: report.decision.equivalent_variants.clone(),
        active_frequencies: report
            .decision
            .active_frequencies
            .iter()
            .copied()
            .filter(|value| value.is_finite())
            .collect(),
        data_valid: None,
        residuals_independent: None,
        drift_corrected: None,
        accuracy_primary: None,
        instrument_accuracy: None,
        effective_max_relative_rmse: None,
    }
}

fn typed_error(report: &AnalysisReport) -> Option<TypedError> {
    if !report.decision.abstain {
        return None;
    }
    let message = report
        .decision
        .reason
        .clone()
        .unwrap_or_else(|| "decision rejected".to_string());
    let lower = message.to_lowercase();
    let code = if lower.contains("no candidate") {
        ErrorCode::NoCandidates
    } else if lower.contains("no convergent") || lower.contains("all fits") {
        ErrorCode::AllFitsFailed
    } else {
        ErrorCode::ThresholdRejection
    };
    Some(
        TypedError::new(code, message)
            .with("status", "rejected")
            .with("run_id", report.run_id.clone()),
    )
}

fn missing_fields(report: &AnalysisReport) -> Vec<String> {
    let mut missing = vec!["stability_runs".to_string()];
    if report.fit_diagnostics.iter().all(Option::is_none) {
        missing.extend(
            ["gradient_norm", "step_norm", "objective_delta"]
                .iter()
                .map(|field| (*field).to_string()),
        );
    }
    missing
}
