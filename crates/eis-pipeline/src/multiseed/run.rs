//! Execution and aggregation of the deterministic multiseed panel.

use super::types::*;
use crate::artifacts::write_artifacts;
use crate::config::{AnalysisConfig, ArtifactLevel};
use crate::pipeline::analyze;
use crate::report::model::analysis::{
    AggregatedModel, AggregatedTop5, DecisionState, SeedEvidence,
};
use anyhow::{ensure, Result};
use eis_core::ingest::ImportedSpectrum;
use rayon::prelude::*;
use std::collections::BTreeMap;
use std::path::Path;

/// Runs the frozen panel and writes the per-seed reports and the consensus.
pub fn run_multiseed(
    imported: &ImportedSpectrum,
    config: &AnalysisConfig,
    seeds: &[u64],
    output: &Path,
) -> Result<MultiseedReport> {
    ensure!(!seeds.is_empty(), "the seed panel cannot be empty");
    let unique: std::collections::BTreeSet<_> = seeds.iter().copied().collect();
    ensure!(
        unique.len() == seeds.len(),
        "the seed panel contains duplicate seeds"
    );
    ensure!(
        config.fitting.multistarts > 0,
        "the scientific consensus requires a positive multistart budget"
    );
    std::fs::create_dir_all(output)?;
    let runs: Vec<Result<(u64, SeedEvidence, String, String), SeedFailure>> = seeds
        .par_iter()
        .map(|&seed| {
            let mut seed_config = config.clone();
            seed_config.fitting.seed = seed;
            seed_config.artifacts = ArtifactLevel::Report;
            let result = (|| {
                let report = analyze(imported, &seed_config)?;
                let schema = report.schema();
                let evidence = SeedEvidence::from_report(&schema);
                let directory = output.join(format!("seed-{seed:03}"));
                write_artifacts(&report, &imported.spectrum, &directory, &seed_config)?;
                Ok((seed, evidence, schema.spectrum_id, schema.dataset_hash))
            })();
            result.map_err(|error: anyhow::Error| SeedFailure {
                seed,
                error: error.to_string(),
            })
        })
        .collect();
    let mut evidence = Vec::new();
    let mut failures = Vec::new();
    let mut spectrum_id = String::new();
    let mut dataset_hash = String::new();
    for result in runs {
        match result {
            Ok((_, seed_evidence, id, hash)) => {
                if spectrum_id.is_empty() {
                    spectrum_id = id;
                    dataset_hash = hash;
                }
                evidence.push(seed_evidence);
            }
            Err(failure) => failures.push(failure),
        }
    }
    if spectrum_id.is_empty() {
        spectrum_id = imported.provenance.file_name.clone();
        if spectrum_id.is_empty() {
            spectrum_id = "unknown".to_string();
        }
    }
    let consensus = consensus_from_evidence(
        &spectrum_id,
        &dataset_hash,
        seeds,
        &evidence,
        &failures,
        config.fitting.multistarts,
        config.top_k,
        panel_label(seeds),
    );
    let report = MultiseedReport {
        schema_version: "1.0.0".to_string(),
        protocol: PROTOCOL.to_string(),
        spectrum_id,
        dataset_hash,
        consensus,
    };
    report.write(output)?;
    Ok(report)
}

/// Builds a consensus from already collected seed evidence.
///
/// This is the pure aggregation entry point used by the tests and by
/// retrospective analyses of stored reports.
#[allow(clippy::too_many_arguments)]
pub fn consensus_from_evidence(
    spectrum_id: &str,
    dataset_hash: &str,
    seeds: &[u64],
    evidence: &[SeedEvidence],
    failures: &[SeedFailure],
    starts_per_seed: usize,
    k: usize,
    panel: &str,
) -> MultiseedConsensus {
    let aggregate = AggregatedTop5::from_evidence(spectrum_id, dataset_hash, evidence, k);
    let runs_requested = seeds.len();
    let runs_successful = evidence.len();
    let top1_counts = top1_counts(evidence);
    let (modal, modal_count) = top1_counts
        .first()
        .map_or((None, 0), |(name, count)| (Some(name.clone()), *count));
    let second = top1_counts.get(1).map_or(0, |(_, count)| *count);
    let modal_frequency = fraction(modal_count, runs_requested);
    let modal_margin = fraction(modal_count.saturating_sub(second), runs_requested);
    let models = consensus_models(&aggregate.models, evidence, runs_requested);
    let certification = modal
        .as_deref()
        .and_then(|name| models.iter().find(|model| model.canonical == name))
        .map_or(0.0, |model| model.certification_rate);
    let jaccard = aggregate.stability.median_jaccard;
    let prediction_spread = aggregate.prediction.spread;
    let prediction_class = if aggregate.prediction.runs == 0 {
        None
    } else {
        Some(
            if prediction_spread.is_some_and(|value| value <= 0.2) {
                "predictively_equivalent"
            } else {
                "prediction_unstable"
            }
            .to_string(),
        )
    };
    let decision = classify(
        modal.as_deref(),
        runs_requested,
        runs_successful,
        modal_frequency,
        jaccard.unwrap_or(0.0),
        certification,
        prediction_spread,
        !failures.is_empty(),
        !models.is_empty(),
    );
    MultiseedConsensus {
        protocol: PROTOCOL.to_string(),
        panel: panel.to_string(),
        seeds: seeds.to_vec(),
        starts_per_seed,
        runs_requested,
        runs_successful,
        runs_failed: failures.len(),
        failures: failures.to_vec(),
        primary_model: decision.primary_model.clone(),
        primary_is_unique_claim: false,
        modal_frequency,
        modal_margin,
        entropy: aggregate.stability.top1_entropy,
        normalized_entropy: aggregate.stability.top1_normalized_entropy,
        top5_jaccard_median: jaccard,
        candidate_set_stability: candidate_set_stability(evidence),
        aicc_order_stability: aggregate.stability.median_kendall_tau,
        causes: causes(&aggregate.stability.transition_causes),
        prediction_class,
        models,
        decision,
    }
}

#[allow(clippy::too_many_arguments)]
fn classify(
    modal: Option<&str>,
    runs_requested: usize,
    runs_successful: usize,
    modal_frequency: f64,
    jaccard: f64,
    certification: f64,
    prediction_spread: Option<f64>,
    has_failures: bool,
    has_models: bool,
) -> ConsensusDecision {
    let mut reasons = Vec::new();
    if has_failures {
        reasons.push("seed_run_failure".to_string());
        return ConsensusDecision {
            state: DecisionState::OptimizationUnresolved,
            reason_codes: reasons,
            primary_model: None,
            calibrated_probability: false,
            note: "one or more seed runs failed; the consensus is not promotional".to_string(),
        };
    }
    if !has_models || runs_successful == 0 {
        reasons.push("no_consensus".to_string());
        return ConsensusDecision {
            state: DecisionState::NoConsensus,
            reason_codes: reasons,
            primary_model: None,
            calibrated_probability: false,
            note: "no canonical model was available".to_string(),
        };
    }
    let prediction_ok = prediction_spread.is_none_or(|value| value <= 0.2);
    if modal_frequency >= 0.8 && jaccard >= 0.8 && certification >= 0.9 && prediction_ok {
        reasons.push("stable_consensus".to_string());
        return ConsensusDecision {
            state: DecisionState::StableSelection,
            reason_codes: reasons,
            primary_model: modal.map(str::to_string),
            calibrated_probability: false,
            note: "the modal model is stable and certified across the panel".to_string(),
        };
    }
    if modal_frequency < 0.5 {
        reasons.push("no_consensus".to_string());
        if jaccard < 0.8 {
            reasons.push("top5_jaccard_below_limit".to_string());
        }
        if certification < 0.9 {
            reasons.push("certification_below_limit".to_string());
        }
        return ConsensusDecision {
            state: DecisionState::NoConsensus,
            reason_codes: reasons,
            primary_model: None,
            calibrated_probability: false,
            note: "the panel does not support a primary model".to_string(),
        };
    }
    reasons.push("ambiguous_consensus".to_string());
    if jaccard < 0.8 {
        reasons.push("top5_jaccard_below_limit".to_string());
    }
    if certification < 0.9 {
        reasons.push("certification_below_limit".to_string());
    }
    if prediction_spread.is_some_and(|value| value > 0.2) {
        reasons.push("prediction_unstable".to_string());
    }
    if prediction_spread.is_some_and(|value| value <= 0.2) {
        reasons.push("predictively_equivalent".to_string());
    }
    if runs_successful < runs_requested {
        reasons.push("failure_adjusted_denominator".to_string());
    }
    ConsensusDecision {
        state: DecisionState::AmbiguousSelection,
        reason_codes: reasons,
        primary_model: modal.map(str::to_string),
        calibrated_probability: false,
        note: "a descriptive primary model is reported with its alternatives".to_string(),
    }
}

fn consensus_models(
    aggregate_models: &[AggregatedModel],
    evidence: &[SeedEvidence],
    runs_requested: usize,
) -> Vec<ConsensusModel> {
    aggregate_models
        .iter()
        .map(|model| {
            let aicc = aicc_values(evidence, &model.canonical);
            ConsensusModel {
                canonical: model.canonical.clone(),
                class: model.class.clone(),
                circuit: model.circuit.clone(),
                parameters: model.parameters,
                top1_frequency: fraction(model.top1_count, runs_requested),
                top5_frequency: fraction(model.seed_count, runs_requested),
                median_rank: model.median_rank_raw,
                median_aicc: model.median_aicc,
                aicc_iqr: iqr(&aicc),
                certification_rate: fraction(model.certified_count, model.seed_count.max(1)),
                test_rmse_median: model.median_prediction_rmse,
                parameter_interpretation: if model.identifiable_count == 0 {
                    "not_identifiable"
                } else if model.identifiable_count < model.seed_count {
                    "topology_dependent"
                } else {
                    "within_model_stable"
                }
                .to_string(),
            }
        })
        .collect()
}

fn panel_label(seeds: &[u64]) -> &'static str {
    if seeds == STANDARD_SEEDS {
        "standard"
    } else if seeds == CRITICAL_SEEDS {
        "critical"
    } else {
        "custom"
    }
}

fn top1_counts(evidence: &[SeedEvidence]) -> Vec<(String, usize)> {
    let mut counts: BTreeMap<String, usize> = BTreeMap::new();
    for seed in evidence {
        if let Some(model) = seed.raw_top5.models.first() {
            *counts.entry(model.canonical.clone()).or_default() += 1;
        }
    }
    let mut values: Vec<_> = counts.into_iter().collect();
    values.sort_by(|left, right| right.1.cmp(&left.1).then_with(|| left.0.cmp(&right.0)));
    values
}

fn aicc_values(evidence: &[SeedEvidence], canonical: &str) -> Vec<f64> {
    evidence
        .iter()
        .flat_map(|seed| seed.raw_top5.models.iter())
        .filter(|model| model.canonical == canonical)
        .filter_map(|model| model.aicc)
        .filter(|value| value.is_finite())
        .collect()
}

fn iqr(values: &[f64]) -> Option<f64> {
    let low = quantile(values, 0.25)?;
    let high = quantile(values, 0.75)?;
    Some(high - low)
}

fn quantile(values: &[f64], q: f64) -> Option<f64> {
    if values.is_empty() {
        return None;
    }
    let mut sorted = values.to_vec();
    sorted.sort_by(f64::total_cmp);
    let position = q.clamp(0.0, 1.0) * (sorted.len() - 1) as f64;
    let lower = position.floor() as usize;
    let upper = position.ceil() as usize;
    if lower == upper {
        Some(sorted[lower])
    } else {
        let weight = position - lower as f64;
        Some(sorted[lower] * (1.0 - weight) + sorted[upper] * weight)
    }
}

fn fraction(count: usize, denominator: usize) -> f64 {
    if denominator == 0 {
        0.0
    } else {
        count as f64 / denominator as f64
    }
}

fn candidate_set_stability(evidence: &[SeedEvidence]) -> Option<f64> {
    if evidence.len() < 2 {
        return None;
    }
    let mut equal = 0usize;
    let mut total = 0usize;
    for left in 0..evidence.len() {
        for right in (left + 1)..evidence.len() {
            total += 1;
            if evidence[left].fingerprint.raw_hash == evidence[right].fingerprint.raw_hash {
                equal += 1;
            }
        }
    }
    (total > 0).then_some(equal as f64 / total as f64)
}

fn causes(counts: &BTreeMap<String, usize>) -> BTreeMap<String, f64> {
    let total: usize = counts.values().sum();
    let mut result = BTreeMap::new();
    for (name, count) in counts {
        let key = match name.as_str() {
            "no_change" => "stable",
            "information_criterion_reorder" => "aicc_order_change",
            "candidate_generation_difference" => "candidate_set_change",
            "unresolved" => "unresolved",
            other => other,
        };
        *result.entry(key.to_string()).or_default() += fraction(*count, total);
    }
    result
}
