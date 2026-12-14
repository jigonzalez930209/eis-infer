//! End-to-end orchestration of the analysis pipeline.

use crate::candidates::{fixed_candidates, generate_candidates, Candidate, CandidateOptions};
use crate::config::{AnalysisConfig, AnalysisMode, EffectiveSample, RunManifest};
use crate::hints::HintReport;
use crate::report::{AnalysisReport, InputSummary};
use crate::trace::Trace;
use eis_core::ingest::{now_iso8601, sha256_hex, ImportedSpectrum};
use eis_fit::decision::{decide_with_noise, Comparison, Decision, DecisionStatus};
use eis_fit::drt::drt;
use eis_fit::fitting::FitResult;
use eis_fit::kk::lin_kk;
use eis_fit::quality::{
    apply_parameter_ratio, assess_imported, assess_train_sufficiency, TrainSufficiencyConfig,
};
use eis_fit::stats::rank_candidates;
use eis_fit::uncertainty::analyze_uncertainty;
use eis_ml::{Model, Taxonomy};
use std::path::Path;
use std::time::Instant;

/// Loads an instrument file and the metadata sidecar (explicit path or
/// `<input>.metadata.json` next to the data).
///
/// # Errors
///
/// Fails if the file cannot be ingested or the sidecar JSON is invalid.
pub fn load_imported(
    path: impl AsRef<Path>,
    config: &AnalysisConfig,
) -> anyhow::Result<ImportedSpectrum> {
    let path = path.as_ref();
    let mut imported = ImportedSpectrum::from_csv_path(path, &config.ingest)?;
    // Metadata sidecar: explicit path or `<input>.metadata.json` next to the data.
    let sidecar = config.metadata_path.clone().or_else(|| {
        let candidate = path.with_extension("metadata.json");
        candidate.exists().then_some(candidate)
    });
    if let Some(sidecar) = sidecar {
        imported.metadata = eis_core::ingest::SpectrumMetadata::from_json(sidecar)?;
    }
    Ok(imported)
}

/// Loads an instrument file and runs the analysis pipeline.
///
/// # Errors
///
/// Fails if the file cannot be ingested, a sub-analysis fails or the model
/// artifact (when given) is invalid.
pub fn analyze_path(
    path: impl AsRef<Path>,
    config: &AnalysisConfig,
) -> anyhow::Result<AnalysisReport> {
    let imported = load_imported(path, config)?;
    analyze(&imported, config)
}

/// Runs the analysis pipeline on an already imported spectrum.
///
/// With [`AnalysisConfig::consensus_passes`] above one, the whole analysis
/// runs once per pass, each with its own seed (pass 0 keeps the run's seed),
/// and the report of the **most frequent selected topology** is returned:
/// ties go to the lowest AICc of the selected model. Which basin a
/// multistart reaches, and which neighbour the search discovers, depend on
/// the seed; the mode of a few independent searches depends on it far less
/// than any one of them.
///
/// # Errors
///
/// Fails if a sub-analysis (Lin-KK, DRT, fitting setup) cannot run. Fitting
/// failures of individual candidates are recorded as warnings, not errors.
pub fn analyze(
    imported: &ImportedSpectrum,
    config: &AnalysisConfig,
) -> anyhow::Result<AnalysisReport> {
    let (calibrated, calibration) = calibration::calibrate_imported(imported, config)?;
    let passes = config.consensus_passes.max(1);
    if passes == 1 {
        return analyze_pass(&calibrated, config, calibration);
    }
    let mut reports = Vec::with_capacity(passes);
    for pass in 0..passes {
        let mut adjusted = config.clone();
        adjusted.consensus_passes = 1;
        if pass > 0 {
            adjusted.fitting.seed = pass_seed(config.fitting.seed, pass);
        }
        reports.push(analyze_pass(&calibrated, &adjusted, calibration.clone())?);
    }
    let topology = |report: &AnalysisReport| {
        report
            .decision
            .selected_circuit
            .as_deref()
            .and_then(|code| code.parse::<eis_core::Circuit>().ok())
            .map(|circuit| eis_core::commutative_signature(&circuit.root))
    };
    let selected_aicc = |report: &AnalysisReport| {
        report
            .decision
            .selected_circuit
            .as_deref()
            .and_then(|code| report.ranked.iter().find(|entry| entry.circuit == code))
            .map_or(f64::INFINITY, |entry| entry.statistics.aicc)
    };
    let votes = reports.iter().map(topology).collect::<Vec<_>>();
    let count = |vote: &Option<String>| votes.iter().filter(|other| *other == vote).count();
    let winner = (0..passes)
        .min_by(|&a, &b| {
            count(&votes[b])
                .cmp(&count(&votes[a]))
                .then(selected_aicc(&reports[a]).total_cmp(&selected_aicc(&reports[b])))
                .then(a.cmp(&b))
        })
        .unwrap_or(0);
    let agreeing = count(&votes[winner]);
    let mut report = reports.swap_remove(winner);
    report.warnings.push(format!(
        "consensus: {agreeing} of {passes} search passes selected this topology (pass {winner} reported)"
    ));
    Ok(report)
}

/// The seed of pass `pass` (> 0), derived from the run's seed.
pub(super) fn pass_seed(seed: u64, pass: usize) -> u64 {
    // SplitMix64 finaliser of the seed offset by the pass.
    let mut z = seed.wrapping_add((pass as u64).wrapping_mul(0x9E37_79B9_7F4A_7C15));
    z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
    z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
    z ^ (z >> 31)
}

/// Pairs every fitted candidate with its fit, preserving candidate order.
///
pub mod accuracy;
mod calibration;
mod design;
mod drift;
mod evidence;
mod fit_pool;
mod helpers;
mod hypotheses;
mod kk_band;
mod neighbourhood;
mod nesting_repair;
mod pass;
mod pool_union;
mod profile;
mod reference;
mod split;
mod top5_uncertainty;

use evidence::{apply_evidence, reject_ml_disagreement};
use fit_pool::{FitContext, FitPool};
use helpers::{propose, selected_candidate_index, successful_pairs};
use pass::analyze_pass;
use profile::profile_supported;

#[cfg(test)]
mod tests;
#[cfg(test)]
mod tests_accuracy;
#[cfg(test)]
mod tests_neighbourhood;
#[cfg(test)]
mod tests_nesting;
#[cfg(test)]
mod tests_ranges;
