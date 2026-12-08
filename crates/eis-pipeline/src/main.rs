//! Command-line interface of the analysis pipeline.

mod cli;
mod commands;
mod hypotheses;

use clap::Parser;
use cli::{Cli, Cmd};
use eis_pipeline::{AnalysisConfig, AnalysisReport, SplitConfig};
use hypotheses::print_hypotheses;
use std::path::Path;

fn main() -> anyhow::Result<()> {
    match Cli::parse().command {
        Cmd::Analyze {
            input,
            output,
            model,
            metadata,
            calibration,
            require_calibration,
            reference_expression,
            split_scheme,
            split_fraction,
            split_seed,
            kk_robust,
            mode,
            no_uncertainty,
            top5_uncertainty,
            bootstrap_samples,
            profile_points,
            stability_seeds,
            no_sensitivity,
            drt_terms_per_decade,
            drt_method,
            drt_rbf_centers_per_decade,
            drt_rbf_width_decades,
            drt_peak_threshold,
            drt_min_persistence,
            drt_no_inductance,
            drt_regularization,
            trace,
            artifacts,
            manifest,
            parsimony_delta_aicc,
            drt_tau_extension,
            multistarts,
            refine_starts,
            max_evaluations,
            neighbour_starts,
            neighbour_rounds,
            consensus_passes,
            search_passes,
            start_strategy,
            seed,
            derived_seeds,
            weighting,
            identifiability_ratio,
            no_structural,
            no_neighbours,
            candidates,
            extended_diffusion,
            no_anomalous_inductor,
            no_ideal_variants,
            accuracy_floor,
            no_nesting_repair,
            instrument_accuracy,
            accuracy_parts,
            accuracy_all_candidates,
            effective_sample,
            error_model,
            effective_fraction_floor,
            effective_small_sample,
            profile_overdispersion,
            max_elements,
            top_k,
            max_candidates,
            no_drt_source,
            no_heuristic_source,
        } => {
            let mut config = AnalysisConfig::for_mode(mode.into());
            config.model_path = model;
            config.metadata_path = metadata;
            config.calibration = calibration;
            config.require_calibration = require_calibration;
            config.reference_expression = reference_expression;
            if let Some(scheme) = split_scheme {
                anyhow::ensure!(
                    split_fraction.is_finite() && split_fraction > 0.0 && split_fraction < 1.0,
                    "the split fraction must be in (0, 1)"
                );
                config.split = Some(SplitConfig {
                    scheme: scheme.into(),
                    fraction: split_fraction,
                    seed: split_seed,
                });
            }
            if no_uncertainty {
                config.run_uncertainty = false;
            }
            config.top5_uncertainty = top5_uncertainty;
            if kk_robust {
                config.kk.robust = true;
            }
            if let Some(value) = bootstrap_samples {
                config.uncertainty.bootstrap_samples = value;
            }
            if let Some(value) = profile_points {
                config.uncertainty.profile_points = value;
            }
            if let Some(value) = stability_seeds {
                config.uncertainty.stability_seeds = value;
            }
            if no_sensitivity {
                config.uncertainty.sensitivities = false;
            }
            if let Some(value) = drt_terms_per_decade {
                anyhow::ensure!(value > 0, "DRT terms per decade must be positive");
                config.drt.terms_per_decade = value;
            }
            if let Some(value) = drt_method {
                config.drt.method = value.into();
            }
            if let Some(value) = drt_rbf_centers_per_decade {
                anyhow::ensure!(value > 0, "RBF centers per decade must be positive");
                config.drt.rbf_centers_per_decade = value;
            }
            if let Some(value) = drt_rbf_width_decades {
                anyhow::ensure!(
                    value.is_finite() && value > 0.0,
                    "RBF width must be positive and finite"
                );
                config.drt.rbf_width_decades = value;
            }
            if let Some(value) = drt_peak_threshold {
                anyhow::ensure!(
                    value.is_finite() && value >= 0.0,
                    "DRT peak threshold must be finite and non-negative"
                );
                config.drt.peak_threshold = value;
            }
            if let Some(value) = drt_min_persistence {
                anyhow::ensure!(
                    value.is_finite() && (0.0..=1.0).contains(&value),
                    "DRT minimum persistence must be in [0, 1]"
                );
                config.drt.min_persistence = value;
            }
            if drt_no_inductance {
                config.drt.include_inductance = false;
            }
            if let Some(values) = drt_regularization {
                anyhow::ensure!(
                    !values.is_empty()
                        && values.iter().all(|value| value.is_finite() && *value > 0.0),
                    "DRT regularization values must be finite and positive"
                );
                config.drt.regularization_grid = Some(values);
            }
            config.trace = trace;
            config.artifacts = artifacts.into();
            if let Some(window) = parsimony_delta_aicc {
                config.decision.parsimony_delta_aicc = window;
            }
            if let Some(value) = multistarts {
                anyhow::ensure!(value > 0, "multistarts must be greater than zero");
                config.fitting.multistarts = value;
            }
            if let Some(value) = max_evaluations {
                anyhow::ensure!(value > 0, "max-evaluations must be greater than zero");
                config.fitting.max_evaluations = value;
            }
            if let Some(value) = refine_starts {
                anyhow::ensure!(value > 0, "refine-starts must be greater than zero");
                config.fitting.refine_starts = value;
            }
            if let Some(value) = neighbour_starts {
                anyhow::ensure!(value > 0, "neighbour-starts must be greater than zero");
                config.neighbour_starts = value;
            }
            if let Some(value) = neighbour_rounds {
                config.neighbour_rounds = value;
            }
            if let Some(value) = consensus_passes {
                anyhow::ensure!(value > 0, "consensus-passes must be greater than zero");
                config.consensus_passes = value;
            }
            if let Some(value) = search_passes {
                anyhow::ensure!(value > 0, "search-passes must be greater than zero");
                config.search_passes = value;
            }
            if let Some(strategy) = start_strategy {
                config.fitting.start_strategy = strategy.into();
            }
            if let Some(value) = seed {
                config.fitting.seed = value;
            }
            if derived_seeds {
                config.derived_seeds = true;
                config.fitting.seed_policy = eis_fit::rng_policy::SeedPolicy::PerStart;
            }
            if let Some(value) = weighting {
                config.fitting.weighting = value.into();
            }
            if let Some(value) = identifiability_ratio {
                anyhow::ensure!(
                    value.is_finite() && value > 0.0,
                    "identifiability ratio must be finite and positive"
                );
                config.fitting.identifiability_ratio = value;
            }
            config.structural_search = !no_structural;
            config.neighbour_search = !no_neighbours;
            config.candidates = candidates.unwrap_or_default();
            config.extended_diffusion = extended_diffusion;
            config.anomalous_inductor = !no_anomalous_inductor;
            config.ideal_variants = !no_ideal_variants;
            if let Some(value) = accuracy_floor {
                config.accuracy_floor = value;
            }
            config.nesting_repair = !no_nesting_repair;
            if let Some(value) = instrument_accuracy {
                config.instrument_accuracy = value;
            }
            if let Some(value) = accuracy_parts {
                config.accuracy_parts = value.into();
            }
            config.accuracy_all_candidates = accuracy_all_candidates;
            if let Some(value) = effective_sample {
                config.effective_sample = value.into();
            }
            if let Some(value) = error_model {
                config.error_model = value.into();
            }
            if let Some(value) = effective_fraction_floor {
                anyhow::ensure!(
                    (0.0..=1.0).contains(&value) && value > 0.0,
                    "effective-fraction-floor must be in (0, 1]"
                );
                config.effective_fraction_floor = value;
            }
            config.nominal_small_sample = !effective_small_sample;
            config.profile_overdispersion = profile_overdispersion;
            if let Some(value) = max_elements {
                config.max_elements = value;
            }
            if let Some(value) = top_k {
                config.top_k = value;
            }
            if let Some(value) = max_candidates {
                config.max_candidates = value;
            }
            if no_drt_source {
                config.disabled_sources.push("drt".to_string());
            }
            if no_heuristic_source {
                config.disabled_sources.push("heuristic".to_string());
            }
            config.drt.tau_extension_decades = drt_tau_extension;
            let imported = eis_pipeline::load_imported(&input, &config)?;
            let report = eis_pipeline::analyze(&imported, &config)?;
            std::fs::create_dir_all(&output)?;
            eis_pipeline::write_artifacts(&report, &imported.spectrum, &output, &config)?;
            if let Some(manifest) = &manifest {
                // Gate D5.1 reproducibility: re-run and compare against the
                // reference run that produced the manifest.
                let reference_dir = manifest.parent().unwrap_or(Path::new("."));
                let reference = AnalysisReport::load_json(reference_dir.join("final_report.json"))?;
                let deviation = eis_pipeline::max_deviation(&reference, &report);
                println!("reproducibility: max deviation {deviation:.3e} (tolerance 1e-12)");
                anyhow::ensure!(
                    deviation <= 1e-12,
                    "run is not reproducible: deviation {deviation:.3e} > 1e-12"
                );
            }
            if let Some(top5) = &report.top5_uncertainty {
                let with_report = top5
                    .models
                    .iter()
                    .filter(|model| model.report.is_some())
                    .count();
                println!(
                    "top5_uncertainty={}/{} models",
                    with_report,
                    top5.models.len()
                );
            }
            if let Some(split) = &report.split {
                println!(
                    "split={} train={} test={} hash={} test_rmse={}",
                    split.plan.scheme.as_str(),
                    split.train_points,
                    split.test_points,
                    &split.plan.split_hash[..12.min(split.plan.split_hash.len())],
                    split
                        .test_relative_rmse
                        .map_or("—".to_string(), |value| format!("{value:.3e}"))
                );
            }
            println!(
                "run_id={} status={}",
                report.run_id,
                if report.decision.abstain {
                    "abstain"
                } else {
                    "ok"
                }
            );
            if let Some(reason) = &report.decision.reason {
                println!("reason: {reason}");
            }
            if let Some(best) = report.selected_entry() {
                println!(
                    "best={} aicc={:.2} weight={:.3} rel_rmse={:.4}",
                    best.name, best.statistics.aicc, best.weight, best.relative_rmse
                );
            }
            if !report.decision.equivalent_variants.is_empty() {
                println!(
                    "equivalent variants: {}",
                    report.decision.equivalent_variants.join(", ")
                );
            }
            print_hypotheses(&report);
            println!("reports written to {}", output.display());
            Ok(())
        }
        Cmd::Bench(args) => eis_pipeline::bench::command(&args),
        Cmd::BenchStability(args) => eis_pipeline::bench::stability::command(&args),
        command => commands::run(command),
    }
}
