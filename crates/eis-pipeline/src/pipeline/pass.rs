//! One pass of the analysis pipeline: quality control, candidates, fits,
//! ranking, evidence and the report.

use super::*;
use crate::report::model::CalibrationEvidence;

/// One pass of the analysis pipeline with the configuration's seed.
pub(super) fn analyze_pass(
    imported: &ImportedSpectrum,
    config: &AnalysisConfig,
    calibration: Option<CalibrationEvidence>,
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
    // A measurement that changed linearly during the sweep is analysed
    // divided by that drift (`drift`); a change the correction does not remove
    // leaves the measurement invalid.
    let corrected = drift::corrected_for_drift(imported, &lin_kk, &config.kk)?;
    let (imported, mut lin_kk) = match &corrected {
        Some(corrected) => (&corrected.imported, corrected.report.clone()),
        None => (imported, lin_kk),
    };
    // The Lin-KK error profile separates the stochastic error of the
    // residuals from their structured deviation. It decides whether a
    // decaying residual is a measurement, is reported (never on a spectrum
    // without measurement noise: its residual measures the ladder), grades
    // the measurement against the declared instrument accuracy, and enters
    // the fit only under a non-proportional error model.
    let profile =
        eis_fit::kk::kk_error_profile(&imported.spectrum, &config.kk, Some(lin_kk.terms))?;
    accuracy::measured_at_declared_accuracy(
        &mut lin_kk,
        config.instrument_accuracy,
        profile.as_ref().map(|profile| profile.stochastic),
    );
    lin_kk.error_profile = profile.filter(|_| !lin_kk.noise_free);
    lin_kk.validity = Some(eis_fit::kk::KkValidity::grade(
        &lin_kk,
        config.instrument_accuracy,
    ));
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
    let error_profile = lin_kk
        .error_profile
        .clone()
        .filter(|_| config.error_model != crate::config::ErrorModel::Proportional);
    let profile_warning = error_profile.as_ref().map(|profile| {
        format!(
            "error profile: stochastic {:.3} % (high {:.3}, mid {:.3}, low {:.3}), structured {:.3} % (high {:.3}, mid {:.3}, low {:.3}), per component of |Z|",
            100.0 * profile.stochastic,
            100.0 * profile.high.stochastic,
            100.0 * profile.mid.stochastic,
            100.0 * profile.low.stochastic,
            100.0 * profile.structured,
            100.0 * profile.high.structured,
            100.0 * profile.mid.structured,
            100.0 * profile.low.structured,
        )
    });
    let adjusted_config;
    let config = if lin_kk.noise_free
        || effective_fraction < 1.0
        || config.accuracy_floor > 0.0
        || error_profile.is_some()
    {
        let mut adjusted = config.clone();
        if lin_kk.noise_free {
            adjusted.fitting.ranking_floor_relative = eis_fit::kk::NOISE_FREE_RANKING_FLOOR;
        }
        // The declared accuracy is a floor on the per-component relative
        // residual (the RSS sums both components of each point).
        let accuracy = config.accuracy_floor / std::f64::consts::SQRT_2;
        adjusted.fitting.ranking_floor_relative =
            adjusted.fitting.ranking_floor_relative.max(accuracy);
        adjusted.fitting.effective_fraction = effective_fraction;
        adjusted.fitting.nominal_small_sample = config.nominal_small_sample;
        adjusted.fitting.profile_overdispersion = config.profile_overdispersion;
        if let Some(profile) = &error_profile {
            use crate::config::ErrorModel;
            match config.error_model {
                ErrorModel::Proportional => {}
                ErrorModel::KkShape => {
                    adjusted.fitting.point_sigma = profile
                        .points
                        .iter()
                        .map(|&(frequency, sigma)| (frequency, sigma / profile.stochastic))
                        .collect();
                }
                ErrorModel::KkKnown => {
                    adjusted.fitting.point_sigma = profile.points.clone();
                    adjusted.fitting.known_variance = true;
                }
                ErrorModel::KkKnownGlobal => {
                    adjusted.fitting.point_sigma = vec![(1.0, profile.stochastic)];
                    adjusted.fitting.known_variance = true;
                }
            }
        }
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
                    ideal_two_arc: config.ideal_reserve(),
                    ideal_variants: config.ideal_variants,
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
        let library = generated.len();
        let neighbourhood = config.neighbour_search && config.candidates.is_empty();
        pool = if config.search_passes <= 1 {
            let mut pool = search_pool(&context, generated);
            if neighbourhood {
                pool.keep_evidenced_neighbours(library);
            }
            pool
        } else {
            let passes = (0..config.search_passes)
                .map(|pass| {
                    let mut adjusted = config.clone();
                    if pass > 0 {
                        adjusted.fitting.seed = super::pass_seed(config.fitting.seed, pass);
                    }
                    let context = FitContext {
                        config: &adjusted,
                        ..context
                    };
                    search_pool(&context, generated.clone())
                })
                .collect::<Vec<_>>();
            let (mut pool, library) = FitPool::union(passes, library);
            if neighbourhood {
                pool.keep_evidenced_neighbours(library);
            }
            pool
        };
        if config.candidates.is_empty()
            && accuracy::resolves_below_accuracy(&lin_kk, config.accuracy_rule())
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
        .then(|| {
            accuracy::accuracy_reduction(
                &mut ranked,
                &lin_kk,
                config.accuracy_rule(),
                config.accuracy_all_candidates,
            )
        })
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
    warnings.extend(profile_warning);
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
        calibration,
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

/// One search over the library: the library fits, the nesting repair and,
/// when enabled, the neighbourhood rounds. The neighbours stay unfiltered:
/// the caller keeps those with evidence over the library once the pool is
/// final (merged over passes or not).
fn search_pool(context: &FitContext<'_>, generated: Vec<Candidate>) -> FitPool {
    let config = context.config;
    let mut pool = FitPool::default();
    let warm = vec![Vec::new(); generated.len()];
    // Candidates are independent: they are fitted in parallel.
    pool.fit_and_extend(context, generated, warm);
    if config.nesting_repair {
        let surviving = pool.repair_nesting(context);
        pool.warnings
            .extend(surviving.into_iter().map(|(outer, inner)| {
                format!("nesting inversion: '{outer}' fits worse than its submodel '{inner}'")
            }));
    }
    if config.neighbour_search && config.candidates.is_empty() {
        pool.run_rounds(context);
    }
    pool
}
