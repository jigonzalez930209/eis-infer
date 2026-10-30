//! End-to-end orchestration of the analysis pipeline.

use crate::candidates::{generate_candidates, CandidateOptions};
use crate::config::{AnalysisConfig, AnalysisMode, RunManifest};
use crate::hints::HintReport;
use crate::report::{AnalysisReport, InputSummary};
use crate::trace::Trace;
use eis_core::ingest::{now_iso8601, sha256_hex, ImportedSpectrum};
use eis_core::ParameterOrder;
use eis_fit::decision::{decide_with_noise, Comparison, Decision, DecisionStatus};
use eis_fit::drt::drt;
use eis_fit::fitting::{fit_circuit_with_diagnostics, FitConfig, FitDiagnostics, FitResult};
use eis_fit::kk::lin_kk;
use eis_fit::quality::{
    apply_parameter_ratio, assess_imported, assess_train_sufficiency, TrainSufficiencyConfig,
};
use eis_fit::rng_policy::SeedPolicy;
use eis_fit::stats::rank_candidates;
use eis_fit::uncertainty::analyze_uncertainty;
use eis_ml::{Model, Taxonomy};
use rayon::prelude::*;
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
/// # Errors
///
/// Fails if a sub-analysis (Lin-KK, DRT, fitting setup) cannot run. Fitting
/// failures of individual candidates are recorded as warnings, not errors.
pub fn analyze(
    imported: &ImportedSpectrum,
    config: &AnalysisConfig,
) -> anyhow::Result<AnalysisReport> {
    let started = Instant::now();
    // The manifest must record when the run started, not when it finished.
    let started_at = now_iso8601();
    let prepared = config
        .split
        .as_ref()
        .map(|split| split::prepare_split(imported, split))
        .transpose()?;
    let spectrum = prepared
        .as_ref()
        .map_or(&imported.spectrum, |prepared| &prepared.spectrum);
    // Quality always describes the ingested measurement, never the training
    // subset. A frequency split is a validation device: it removes points by
    // design, so assessing the decimated series would count the removed
    // frequencies as data gaps and the decimation steps as robust outliers,
    // and would reject a valid measurement for an artefact of the experiment.
    let quality = assess_imported(imported, &config.quality);
    // the current contract: the subset left by the split is a separate question. It is
    // assessed on the train indices only and never feeds `data_valid`.
    let train_config = TrainSufficiencyConfig::default();
    let mut train_sufficiency = prepared.as_ref().map(|prepared| {
        assess_train_sufficiency(&imported.spectrum, &prepared.evidence.plan, &train_config)
    });
    let lin_kk = lin_kk(spectrum, &config.kk)?;
    let drt_report = drt(spectrum, &config.drt)?;

    let (model, model_hash) = match &config.model_path {
        Some(path) => {
            let bytes = std::fs::read(path)?;
            (Some(Model::load(path)?), Some(sha256_hex(&bytes)))
        }
        None => (None, None),
    };
    let ml = model
        .as_ref()
        .map(|model| propose(model, spectrum, config.top_k));

    let mut warnings = Vec::new();
    // Index-aligned with `candidates`: `None` marks a candidate whose fit
    // failed, so names and fits can never drift apart after a failure.
    let mut fits: Vec<Option<FitResult>> = Vec::new();
    let mut fit_diagnostics: Vec<Option<FitDiagnostics>> = Vec::new();
    let mut candidates = Vec::new();
    if config.mode != AnalysisMode::Diagnose {
        candidates = generate_candidates(
            spectrum,
            &drt_report,
            model.as_ref(),
            &CandidateOptions {
                top_k: config.top_k,
                max_candidates: config.max_candidates,
                structural_search: config.structural_search,
                max_elements: config.max_elements,
                disabled_sources: config.disabled_sources.clone(),
            },
        );
        // Candidates are independent: fit them in parallel with Rayon.
        let results = candidates
            .par_iter()
            .map(|candidate| {
                let guess = candidate
                    .ranges
                    .iter()
                    .map(|(lo, hi)| (lo * hi).sqrt())
                    .collect::<Vec<_>>();
                let fitting = FitConfig {
                    initial_guesses: initial_guesses(
                        ParameterOrder::from_values(guess),
                        &config.fitting.initial_guesses,
                    ),
                    spectrum_id: imported.provenance.file_name.clone(),
                    candidate_id: candidate.circuit.code.clone(),
                    seed_policy: if config.derived_seeds {
                        SeedPolicy::PerStart
                    } else {
                        SeedPolicy::RootStream
                    },
                    ..config.fitting.clone()
                };
                fit_circuit_with_diagnostics(
                    spectrum,
                    &candidate.circuit,
                    &candidate.ranges,
                    &fitting,
                )
            })
            .collect::<Vec<_>>();
        for (candidate, result) in candidates.iter().zip(results) {
            match result {
                Ok((fit, diagnostics)) => {
                    fits.push(Some(fit));
                    fit_diagnostics.push(Some(diagnostics));
                }
                Err(error) => {
                    warnings.push(format!(
                        "candidate '{}' could not be fitted: {error:#}",
                        candidate.name
                    ));
                    fits.push(None);
                    fit_diagnostics.push(None);
                }
            }
        }
    }

    let candidate_refs = successful_pairs(&candidates, &fits);
    let ranked = rank_candidates(&candidate_refs, false, config.decision.parsimony_delta_aicc);
    // The caller's reference model (a published circuit, a labelled bank's
    // truth) is fitted with the same protocol but kept *out* of the ranking:
    // the engine's selection must be the one it would have chosen without
    // the caller's help, or the comparison would measure nothing.
    let reference_fit = crate::pipeline::reference::fit_reference(
        spectrum,
        &drt_report,
        config,
        &candidates,
        &fits,
    );
    let comparison = reference_fit.as_ref().map(|fit| Comparison {
        name: "reference".to_string(),
        circuit: fit.circuit.clone(),
        fit,
    });
    if config.reference_expression.is_some() && reference_fit.is_none() {
        // A dropped reference must not look like "no reference was given":
        // the comparison would silently be missing from the report.
        warnings.push(format!(
            "the reference circuit '{}' could not be fitted; it is not part of the comparison",
            config.reference_expression.as_deref().unwrap_or_default()
        ));
    }
    let mut decision = if config.mode == AnalysisMode::Diagnose {
        Decision {
            status: DecisionStatus::Rejected,
            abstain: true,
            reason: Some("diagnostic mode: fitting was not run".to_string()),
            selected: None,
            selected_circuit: None,
            recommended_actions: Vec::new(),
            warnings: Vec::new(),
            equivalent_variants: Vec::new(),
            active_frequencies: Vec::new(),
            evidence_band: None,
            frequency_directive: None,
            hypotheses: Vec::new(),
        }
    } else {
        // QC and Lin-KK can invalidate an otherwise good ranking; combining
        // them here keeps Diagnose's own decision untouched.
        let base = decide_with_noise(
            &ranked,
            &config.decision,
            Some(lin_kk.high_frequency_residual),
        );
        // The parameter-ratio clause needs the selected topology, so it runs
        // here and only downgrades the structural report.
        if let (Some(report), Some(selected)) =
            (train_sufficiency.as_mut(), base.selected_circuit.as_deref())
        {
            if let Some(fit) = fits.iter().flatten().find(|fit| fit.circuit == selected) {
                apply_parameter_ratio(report, fit.parameters.len(), &train_config);
            }
        }
        apply_evidence(base, &quality, &lin_kk, train_sufficiency.as_ref())
    };
    // Gate D3.2: the design evidence (active frequencies, ΔAICc band and the
    // next-measurement directive) lands on the decision and the report.
    crate::pipeline::design::surface_design_evidence(
        &mut decision,
        spectrum,
        &candidate_refs,
        &ranked,
        config,
    );
    // The hypothesis table: every fitted candidate with its evidence, its
    // impedance discrepancy against the selection and whether the data can
    // tell them apart.
    // The physical non-inferiority policy: a reference the selection
    // dominates — better fit, inside the noise, and earning the parsimony
    // window in AICc — is not a miss. The threshold is the one the decision
    // itself applies, so the two layers cannot drift apart.
    let non_inferiority = eis_fit::decision::NonInferiority {
        parsimony_delta_aicc: config.decision.parsimony_delta_aicc,
        max_selection_rmse: eis_fit::decision::effective_max_relative_rmse(
            &config.decision,
            Some(lin_kk.high_frequency_residual),
        ),
    };
    crate::pipeline::hypotheses::surface_hypothesis_table(
        &mut decision,
        spectrum,
        &candidate_refs,
        &ranked,
        comparison.as_ref(),
        &non_inferiority,
    );
    // ML agreement: the physics-selected circuit should be among the ML top-K.
    // Class names are not unique, so the ranked entry's circuit discriminates
    // candidates that share a name.
    let mut ml_agreement: Option<bool> = None;
    if let (Some(ml), Some(selected)) = (&ml, &decision.selected) {
        let selected_circuit = selected_candidate_index(
            &ranked,
            &candidates,
            selected,
            decision.selected_circuit.as_deref(),
        )
        .map(|index| candidates[index].circuit.code.clone());
        if let Some(selected_circuit) = selected_circuit {
            let agrees = ml
                .predictions
                .iter()
                .any(|prediction| prediction.circuit == selected_circuit);
            ml_agreement = Some(agrees);
            if !agrees {
                warnings.push("ML top-K does not include the selected circuit".to_string());
                let confident = ml
                    .predictions
                    .first()
                    .is_some_and(|prediction| prediction.probability > 0.5);
                if confident && config.abstain_on_ml_disagreement {
                    decision = reject_ml_disagreement(decision);
                }
            }
        }
    }

    // Uncertainty analysis of the selected candidate.
    let uncertainty = if config.run_uncertainty {
        decision.selected.as_ref().and_then(|selected| {
            let index = selected_candidate_index(
                &ranked,
                &candidates,
                selected,
                decision.selected_circuit.as_deref(),
            )?;
            let candidate = &candidates[index];
            let fit = fits.get(index)?.as_ref()?;
            // The uncertainty variants must perturb the same weighting/robust
            // loss the nominal fit used; the field defaults cover bare configs.
            let mut uncertainty_config = config.uncertainty.clone();
            uncertainty_config.weighting = config.fitting.weighting;
            uncertainty_config.robust = config.fitting.robust;
            match analyze_uncertainty(
                spectrum,
                &candidate.circuit,
                &candidate.ranges,
                fit,
                &uncertainty_config,
            ) {
                Ok(report) => Some(report),
                Err(error) => {
                    warnings.push(format!("uncertainty analysis failed: {error:#}"));
                    None
                }
            }
        })
    } else {
        None
    };

    warnings.extend(quality.warnings.iter().cloned());
    warnings.extend(lin_kk.warnings.iter().cloned());
    warnings.extend(drt_report.warnings.iter().cloned());
    for fit in fits.iter().flatten() {
        warnings.extend(
            fit.warnings
                .iter()
                .map(|warning| format!("{}: {warning}", fit.circuit)),
        );
    }

    let default_taxonomy = Taxonomy::default();
    let taxonomy = model
        .as_ref()
        .map_or(&default_taxonomy, |model| &model.taxonomy);
    let taxonomy_hash = sha256_hex(&serde_json::to_vec(taxonomy)?);
    let config_hash = sha256_hex(&serde_json::to_vec(config)?);
    let full_run_id = sha256_hex(
        format!(
            "{}|{}|{}|{}",
            imported.source_hash(),
            config_hash,
            model_hash.clone().unwrap_or_default(),
            config.fitting.seed
        )
        .as_bytes(),
    );
    let run_id = full_run_id[..16].to_string();

    let (frequency_min_hz, frequency_max_hz) = spectrum
        .points
        .iter()
        .fold((f64::INFINITY, 0.0f64), |(min, max), point| {
            (min.min(point.frequency_hz), max.max(point.frequency_hz))
        });
    let input = InputSummary {
        file_name: imported.provenance.file_name.clone(),
        source_hash: imported.source_hash().to_string(),
        point_count: spectrum.points.len(),
        frequency_min_hz,
        frequency_max_hz,
    };
    let manifest = RunManifest {
        run_id: run_id.clone(),
        library_version: env!("CARGO_PKG_VERSION").to_string(),
        engine_commit: option_env!("EIS_GIT_COMMIT").map(str::to_string),
        parser: imported.provenance.parser.clone(),
        taxonomy_hash,
        model_hash,
        config_hash,
        seeds: vec![config.fitting.seed],
        seed: Some(config.fitting.seed),
        multistarts: Some(config.fitting.multistarts),
        spectrum_id: Some(imported.provenance.file_name.clone()),
        backend: "cpu".to_string(),
        started_at,
        duration_ms: started.elapsed().as_millis() as u64,
        source_hash: imported.source_hash().to_string(),
        file_name: imported.provenance.file_name.clone(),
        reference: config.reference_expression.clone(),
        candidates: crate::config::CandidateManifest {
            count: candidates.len(),
            sources: candidates
                .iter()
                .flat_map(|candidate| candidate.sources.iter())
                .fold(
                    std::collections::BTreeMap::<String, usize>::new(),
                    |mut tally, source| {
                        *tally.entry(source.clone()).or_insert(0) += 1;
                        tally
                    },
                ),
        },
    };

    let mut split_evidence = prepared.as_ref().map(|prepared| prepared.evidence.clone());
    if let Some(evidence) = split_evidence.as_mut() {
        evidence.train_sufficiency = train_sufficiency.clone();
        split::evaluate_test_split(evidence, imported, &fits, &decision, &ranked);
    }
    let top5_uncertainty = if config.top5_uncertainty {
        Some(top5_uncertainty::analyze(
            spectrum,
            &candidates,
            &fits,
            &ranked,
            &config.uncertainty,
        ))
    } else {
        None
    };
    let mut report = AnalysisReport {
        run_id,
        input,
        metadata: imported.metadata.clone(),
        quality,
        lin_kk,
        drt: drt_report,
        ml,
        ranked,
        fits: fits.iter().flatten().cloned().collect(),
        fit_diagnostics: fit_diagnostics.into_iter().flatten().map(Some).collect(),
        uncertainty,
        ml_agreement,
        decision,
        manifest,
        warnings,
        hints: HintReport::default(),
        trace: None,
        split: split_evidence,
        top5_uncertainty,
    };
    report.hints = HintReport::derive(&report);
    if config.trace {
        report.trace = Some(Trace::build(
            &report,
            imported,
            &candidates,
            &fits,
            config.mode,
        ));
    }
    Ok(report)
}

/// Pairs every fitted candidate with its fit, preserving candidate order.
///
mod design;
mod evidence;
mod helpers;
mod hypotheses;
mod reference;
mod split;
mod top5_uncertainty;

use evidence::{apply_evidence, reject_ml_disagreement};
use helpers::{initial_guesses, propose, selected_candidate_index, successful_pairs};

#[cfg(test)]
mod tests;
#[cfg(test)]
mod tests_ranges;
