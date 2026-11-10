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

/// AICc window above the best model inside which the identifiability is
/// decided by the profile likelihood; the same window bounds the
/// topology-dependence check of the decision state, so the models it compares
/// carry the same kind of evidence.
const PROFILE_SUPPORT_WINDOW: f64 = 8.0;
/// At most this many supported models are profiled.
const PROFILE_MODELS: usize = 5;

/// Replaces the local identifiability of the supported models (the
/// non-discarded models within [`PROFILE_SUPPORT_WINDOW`] AICc units of the
/// best, at most [`PROFILE_MODELS`]) by the profile-likelihood check
/// ([`eis_fit::uncertainty::profile_identifiability`]). The local relative
/// standard error is a quadratic approximation that a one-sided or flat
/// valley defeats. A change of verdict is recorded as a warning.
fn profile_supported(
    spectrum: &eis_core::Spectrum,
    config: &AnalysisConfig,
    candidates: &[Candidate],
    fits: &mut [Option<FitResult>],
    warnings: &mut Vec<String>,
) {
    let ranked = rank_candidates(
        &successful_pairs(candidates, fits),
        false,
        config.decision.parsimony_delta_aicc,
    );
    let valid = ranked
        .iter()
        .filter(|entry| entry.discarded.is_none())
        .collect::<Vec<_>>();
    let Some(best) = valid
        .iter()
        .map(|entry| entry.statistics.aicc)
        .reduce(f64::min)
    else {
        return;
    };
    let supported = valid
        .iter()
        .filter(|entry| entry.statistics.aicc <= best + PROFILE_SUPPORT_WINDOW)
        .take(PROFILE_MODELS)
        .map(|entry| entry.circuit.clone())
        .collect::<Vec<_>>();
    let all = |fit: &FitResult| {
        fit.parameters
            .iter()
            .all(|parameter| parameter.identifiable)
    };
    for circuit in supported {
        let Some(index) = fits
            .iter()
            .position(|fit| fit.as_ref().is_some_and(|fit| fit.circuit == circuit))
        else {
            continue;
        };
        let candidate = &candidates[index];
        let Some(fit) = fits[index].as_mut() else {
            continue;
        };
        let flags = eis_fit::uncertainty::profile_identifiability(
            spectrum,
            &candidate.circuit,
            &candidate.ranges,
            fit,
            &config.fitting,
        );
        if flags.len() != fit.parameters.len() {
            continue;
        }
        let local = all(fit);
        for (parameter, flag) in fit.parameters.iter_mut().zip(&flags) {
            parameter.identifiable = *flag && !parameter.at_bound;
        }
        let profiled = all(fit);
        if profiled != local {
            warnings.push(format!(
                "model '{}': profile likelihood gives identifiable = {profiled} (local estimate: {local})",
                fit.circuit
            ));
        }
    }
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
    let passes = config.consensus_passes.max(1);
    if passes == 1 {
        return analyze_pass(imported, config);
    }
    let mut reports = Vec::with_capacity(passes);
    for pass in 0..passes {
        let mut adjusted = config.clone();
        adjusted.consensus_passes = 1;
        if pass > 0 {
            adjusted.fitting.seed = pass_seed(config.fitting.seed, pass);
        }
        reports.push(analyze_pass(imported, &adjusted)?);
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
fn pass_seed(seed: u64, pass: usize) -> u64 {
    // SplitMix64 finaliser of the seed offset by the pass.
    let mut z = seed.wrapping_add((pass as u64).wrapping_mul(0x9E37_79B9_7F4A_7C15));
    z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
    z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
    z ^ (z >> 31)
}

/// One pass of the analysis pipeline with the configuration's seed.
fn analyze_pass(
    imported: &ImportedSpectrum,
    config: &AnalysisConfig,
) -> anyhow::Result<AnalysisReport> {
    config.validate_elements()?;
    let started = Instant::now();
    // The manifest must record when the run started, not when it finished.
    let started_at = now_iso8601();
    // Quality always describes the ingested measurement, never the training
    // subset. A frequency split is a validation device: it removes points by
    // design, so assessing the decimated series would count the removed
    // frequencies as data gaps and the decimation steps as robust outliers,
    // and would reject a valid measurement for an artefact of the experiment.
    let quality = assess_imported(imported, &config.quality);
    // Lin-KK, like quality control, judges the measurement and therefore runs
    // on the full ingested spectrum, not on the training subset of a split.
    // When it fails at one edge only, the analysis continues on the
    // consistent band (`kk_band`), and the report records the cut.
    let full_kk = lin_kk(&imported.spectrum, &config.kk)?;
    let band = kk_band::consistent_band(imported, &full_kk, &config.kk)?;
    let (imported, lin_kk) = match &band {
        Some(band) => (&band.imported, band.report.clone()),
        None => (imported, full_kk),
    };
    let prepared = config
        .split
        .as_ref()
        .map(|split| split::prepare_split(imported, split))
        .transpose()?;
    let spectrum = prepared
        .as_ref()
        .map_or(&imported.spectrum, |prepared| &prepared.spectrum);
    // the current contract: the subset left by the split is a separate question. It is
    // assessed on the train indices only and never feeds `data_valid`.
    let train_config = TrainSufficiencyConfig::default();
    let mut train_sufficiency = prepared.as_ref().map(|prepared| {
        assess_train_sufficiency(&imported.spectrum, &prepared.evidence.plan, &train_config)
    });
    // On a spectrum without measurement noise the information criteria rank
    // on a floor: an exact fit's RSS measures the optimiser, not the data.
    // On a noisy one they count only the observations the serial correlation
    // of the Lin-KK residuals leaves independent.
    let correlated = lin_kk
        .residual_runs_z
        .is_some_and(|z| z < eis_fit::kk::STRUCTURED_RUNS_Z);
    let effective_fraction = match config.effective_sample {
        EffectiveSample::Always => true,
        EffectiveSample::Correlated => correlated,
        EffectiveSample::Off => false,
    }
    .then_some(lin_kk.effective_sample_fraction)
    .flatten()
    .map_or(1.0, |fraction| {
        fraction.max(config.effective_fraction_floor).min(1.0)
    });
    let adjusted_config;
    let config = if lin_kk.noise_free || effective_fraction < 1.0 {
        let mut adjusted = config.clone();
        if lin_kk.noise_free {
            adjusted.fitting.ranking_floor_relative = eis_fit::kk::NOISE_FREE_RANKING_FLOOR;
        }
        adjusted.fitting.effective_fraction = effective_fraction;
        adjusted.fitting.nominal_small_sample = config.nominal_small_sample;
        adjusted_config = adjusted;
        &adjusted_config
    } else {
        config
    };
    // The fit keeps the proportional error model. The Lin-KK report carries
    // an estimate of an additive noise floor, and `FitConfig::modulus_floor_ohm`
    // can apply one explicitly, but it is not applied by default: on the
    // labelled synthetic banks (proportional noise) the estimated floor
    // lowered the top-1 truth from 342 to 314 of 512 spectra.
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

    let mut pool = FitPool::default();
    if config.mode != AnalysisMode::Diagnose {
        let generated = if config.candidates.is_empty() {
            generate_candidates(
                spectrum,
                &drt_report,
                model.as_ref(),
                &CandidateOptions {
                    top_k: config.top_k,
                    max_candidates: config.max_candidates,
                    structural_search: config.structural_search,
                    max_elements: config.max_elements,
                    disabled_sources: config.disabled_sources.clone(),
                    extended_diffusion: config.extended_diffusion,
                    ideal_two_arc: config.instrument_accuracy > 0.0,
                },
            )
        } else {
            fixed_candidates(&config.candidates, spectrum, &drt_report)?
        };
        let context = FitContext {
            spectrum,
            drt: &drt_report,
            spectrum_id: &imported.provenance.file_name,
            config,
        };
        let warm = vec![Vec::new(); generated.len()];
        // Candidates are independent: they are fitted in parallel.
        pool.fit_and_extend(&context, generated, warm);
        if config.nesting_repair {
            let surviving = pool.repair_nesting(&context);
            pool.warnings
                .extend(surviving.into_iter().map(|(outer, inner)| {
                    format!("nesting inversion: '{outer}' fits worse than its submodel '{inner}'")
                }));
        }
        if config.neighbour_search && config.candidates.is_empty() {
            pool.explore_neighbourhood(&context);
        }
        if config.candidates.is_empty()
            && accuracy::resolves_below_accuracy(&lin_kk, config.instrument_accuracy)
        {
            pool.fit_accuracy_submodels(&context);
        }
    }
    // Index-aligned with `candidates`: `None` marks a candidate whose fit
    // failed, so names and fits can never drift apart after a failure.
    let FitPool {
        candidates,
        mut fits,
        diagnostics: fit_diagnostics,
        mut warnings,
    } = pool;

    if config.profile_primary && config.mode != AnalysisMode::Diagnose {
        profile_supported(spectrum, config, &candidates, &mut fits, &mut warnings);
    }
    let candidate_refs = successful_pairs(&candidates, &fits);
    let mut ranked = rank_candidates(&candidate_refs, false, config.decision.parsimony_delta_aicc);
    let accuracy_selection = (config.mode != AnalysisMode::Diagnose)
        .then(|| accuracy::accuracy_reduction(&mut ranked, &lin_kk, config.instrument_accuracy))
        .flatten();
    if let Some(selection) = &accuracy_selection {
        warnings.push(selection.warning());
    }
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
            uncertainty_config.modulus_floor_ohm = config.fitting.modulus_floor_ohm;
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
        accuracy_selection,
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
pub mod accuracy;
mod design;
mod evidence;
mod fit_pool;
mod helpers;
mod hypotheses;
mod kk_band;
mod neighbourhood;
mod nesting_repair;
mod reference;
mod split;
mod top5_uncertainty;

use evidence::{apply_evidence, reject_ml_disagreement};
use fit_pool::{FitContext, FitPool};
use helpers::{propose, selected_candidate_index, successful_pairs};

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
