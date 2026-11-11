//! The `eis` subcommands other than `analyze` and the benchmarks.

use crate::cli::Cmd;
use eis_pipeline::report::model::{
    analysis::{AggregatedTop5, SeedEvidence},
    competition_conditions_with, decision_for_spectrum_with, DecisionCriteria, DecisionState,
    ResultSchema,
};
use eis_pipeline::{
    analyze, analyze_path, AnalysisConfig, AnalysisMode, DirectorySource, SpectrumSource,
    SplitConfig,
};

/// Runs `multiseed`, `aggregate-top5`, `topology-bootstrap`, `diagnose` or
/// `watch`; `main` runs the others.
pub(crate) fn run(command: Cmd) -> anyhow::Result<()> {
    match command {
        Cmd::Reclassify {
            input,
            output,
            support_window,
            fit_limit,
        } => {
            anyhow::ensure!(
                support_window.is_finite() && support_window >= 0.0,
                "the support window must be finite and non-negative"
            );
            if let Some(value) = fit_limit {
                anyhow::ensure!(
                    value.is_finite() && value > 0.0,
                    "the fit limit must be finite and positive"
                );
            }
            let report: ResultSchema = serde_json::from_slice(&std::fs::read(&input)?)?;
            let fit_limit = fit_limit
                .or(report.decision.effective_max_relative_rmse)
                .unwrap_or(0.1);
            let stored = report.model_set_decision.as_ref();
            let state = stored.map(|decision| decision.state);
            let data_valid = !matches!(state, Some(DecisionState::DataInvalid));
            let train_sufficient = !matches!(state, Some(DecisionState::TrainSubsetInsufficient));
            let k = report.ranking.raw_top5.k.max(1) as usize;
            let evidence = SeedEvidence::from_report(&report);
            let aggregate = AggregatedTop5::from_evidence(
                report.spectrum_id.clone(),
                report.dataset_hash.clone(),
                &[evidence],
                k,
            );
            let criteria = DecisionCriteria {
                topology_support_window: Some(support_window),
                absolute_fit_limit: Some(fit_limit),
                ..DecisionCriteria::default()
            };
            let conditions = competition_conditions_with(&report, &aggregate, criteria.clone());
            let (confidence, decision) = decision_for_spectrum_with(
                &report,
                &aggregate,
                data_valid,
                train_sufficient,
                criteria,
            );
            let payload = serde_json::json!({
                "spectrum_id": report.spectrum_id,
                "seed": report.seed,
                "stored_state": state,
                "state": decision.state,
                "reason_codes": decision.reason_codes,
                "primary_model": decision.primary_model,
                "support_size": confidence.members.len(),
                "conditions": conditions,
                "support_window": support_window,
                "fit_limit": fit_limit,
            });
            let text = serde_json::to_string_pretty(&payload)?;
            match output {
                Some(path) => std::fs::write(path, text + "\n")?,
                None => println!("{text}"),
            }
            Ok(())
        }
        Cmd::Multiseed {
            input,
            output,
            mode,
            panel,
            seeds,
            starts,
            model,
            no_uncertainty,
            split_scheme,
            split_fraction,
            split_seed,
            top_k,
        } => {
            anyhow::ensure!(starts > 0, "the multistart budget must be positive");
            anyhow::ensure!(top_k > 0, "the Top-K cutoff must be positive");
            if split_scheme.is_some() {
                anyhow::ensure!(
                    split_fraction.is_finite() && split_fraction > 0.0 && split_fraction < 1.0,
                    "the split fraction must be in (0, 1)"
                );
            }
            let mut config = AnalysisConfig::for_mode(mode.into());
            config.model_path = model;
            config.top_k = top_k;
            config.fitting.multistarts = starts;
            config.artifacts = eis_pipeline::ArtifactLevel::Report;
            if no_uncertainty {
                config.run_uncertainty = false;
            }
            if let Some(scheme) = split_scheme {
                config.split = Some(SplitConfig {
                    scheme: scheme.into(),
                    fraction: split_fraction,
                    seed: split_seed,
                });
            }
            let imported = eis_pipeline::load_imported(&input, &config)?;
            let panel_seeds =
                seeds.unwrap_or_else(|| eis_pipeline::SeedPanel::from(panel).seeds().to_vec());
            let report = eis_pipeline::run_multiseed(&imported, &config, &panel_seeds, &output)?;
            println!(
                "runs={}/{} failed={} state={:?} primary={} output={}",
                report.consensus.runs_successful,
                report.consensus.runs_requested,
                report.consensus.runs_failed,
                report.consensus.decision.state,
                report
                    .consensus
                    .primary_model
                    .as_deref()
                    .unwrap_or("model-set"),
                output.display()
            );
            Ok(())
        }
        Cmd::AggregateTop5 { input, output, k } => {
            anyhow::ensure!(k > 0, "the Top-K cutoff must be greater than zero");
            let loaded = eis_pipeline::report::model::analysis::load_reports(&input)?;
            let report =
                eis_pipeline::report::model::analysis::Top5AnalysisReport::from_loaded(loaded, k);
            std::fs::create_dir_all(&output)?;
            report.write_json(output.join("top5_analysis.json"))?;
            std::fs::write(output.join("top5_analysis.md"), report.to_markdown())?;
            let runs = report
                .spectra
                .iter()
                .map(|spectrum| spectrum.seeds)
                .sum::<usize>();
            println!(
                "spectra={} runs={} skipped={} output={}",
                report.spectra.len(),
                runs,
                report.skipped.len(),
                output.display()
            );
            if !report.skipped.is_empty() {
                for skipped in report.skipped.iter().take(5) {
                    eprintln!("skipped {}: {}", skipped.path, skipped.reason);
                }
            }
            Ok(())
        }
        Cmd::TopologyBootstrap {
            report,
            input,
            output,
            top_k,
            samples,
            reference,
            seed,
        } => {
            let result = eis_pipeline::topology_bootstrap_from_report(
                &report,
                &input,
                eis_pipeline::TopologyBootstrapOptions {
                    top_k,
                    samples,
                    reference,
                    seed,
                },
            )?;
            if let Some(parent) = output.parent().filter(|path| !path.as_os_str().is_empty()) {
                std::fs::create_dir_all(parent)?;
            }
            let file = std::fs::File::create(&output)?;
            serde_json::to_writer_pretty(file, &result)?;
            println!(
                "requested={} successful={} candidates={} output={}",
                result.requested,
                result.successful,
                result.candidates.len(),
                output.display()
            );
            for warning in &result.warnings {
                eprintln!("warning: {warning}");
            }
            Ok(())
        }
        Cmd::Diagnose {
            input,
            output,
            metadata,
        } => {
            let mut config = AnalysisConfig::for_mode(AnalysisMode::Diagnose);
            config.metadata_path = metadata;
            let report = analyze_path(&input, &config)?;
            let kk_m = report
                .lin_kk
                .schoenleber_m
                .map_or_else(|| "-".to_string(), |value| value.to_string());
            let kk_mu = report
                .lin_kk
                .schoenleber_mu
                .map_or_else(|| "-".to_string(), |value| format!("{value:.3}"));
            println!(
                "quality={:.3} fitting={} training={} kk={} kk_rms={:.4} kk_M={kk_m} kk_mu={kk_mu} drt_peaks={} rpol={:.4} inductive={}",
                report.quality.quality_score,
                report.quality.usable_for_fitting,
                report.quality.usable_for_training,
                report.lin_kk.status,
                report.lin_kk.relative_rms,
                report.drt.peaks.len(),
                report.drt.polarization_resistance_ohm,
                report.drt.inductive
            );
            if let Some(output) = output {
                std::fs::create_dir_all(&output)?;
                report.save_json(output.join("diagnostic_report.json"))?;
                report.save_markdown(output.join("diagnostic_report.md"))?;
                // Gate D3.1: the residual export travels with the diagnosis.
                eis_pipeline::artifacts::write_kk_residuals(&report, &output)?;
                println!("reports written to {}", output.display());
            }
            Ok(())
        }
        Cmd::Watch {
            input_dir,
            output_dir,
            model,
            mode,
            trace,
            artifacts,
            once,
            interval_seconds,
        } => {
            let mut config = AnalysisConfig::for_mode(mode.into());
            config.model_path = model;
            config.trace = trace;
            config.artifacts = artifacts.into();
            let mut source = DirectorySource::new(
                &input_dir,
                &["csv", "txt", "mpt", "dta", "par", "z"],
                config.ingest.clone(),
            );
            loop {
                let added = source.scan()?;
                if added > 0 {
                    println!("queued {added} new file(s)");
                }
                while let Some(result) = source.next_spectrum() {
                    match result {
                        Ok(imported) => {
                            let name = imported.provenance.file_name.clone();
                            match analyze(&imported, &config) {
                                Ok(report) => {
                                    let directory = output_dir.join(sanitize(&name));
                                    std::fs::create_dir_all(&directory)?;
                                    report.save_json(directory.join("final_report.json"))?;
                                    report.save_markdown(directory.join("final_report.md"))?;
                                    println!(
                                        "{name}: {} (run_id={})",
                                        if report.decision.abstain {
                                            "abstain"
                                        } else {
                                            "selected"
                                        },
                                        report.run_id
                                    );
                                }
                                Err(error) => {
                                    eprintln!("{name}: analysis failed: {error:#}");
                                }
                            }
                        }
                        Err(error) => eprintln!("ingest failed: {error:#}"),
                    }
                }
                if once {
                    break;
                }
                std::thread::sleep(std::time::Duration::from_secs(interval_seconds.max(1)));
            }
            Ok(())
        }
        Cmd::Analyze { .. } | Cmd::Bench(_) | Cmd::BenchStability(_) => {
            unreachable!("handled by main")
        }
    }
}

/// Replaces characters that are unsafe in a directory name.
fn sanitize(name: &str) -> String {
    name.chars()
        .map(|character| {
            if character.is_ascii_alphanumeric() || character == '.' || character == '-' {
                character
            } else {
                '_'
            }
        })
        .collect()
}
