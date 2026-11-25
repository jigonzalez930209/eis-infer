//! The `eis` subcommands other than `analyze` and the benchmarks.

use crate::cli::Cmd;
use eis_fit::calibration::{calibrate, CalibrationConfig, CalibrationPoint};
use eis_fit::fixture::{fit_fixture, FixturePoint};
use eis_pipeline::report::model::{
    analysis::{AggregatedTop5, SeedEvidence},
    competition_conditions_with, decision_for_spectrum_with, DecisionCriteria, DecisionState,
    ResultSchema,
};
use eis_pipeline::{
    analyze, analyze_path, load_imported, AnalysisConfig, AnalysisMode, ArtifactLevel,
    DirectorySource, SpectrumSource, SplitConfig,
};
use num_complex::Complex64;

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
        Cmd::CalibrateStandard {
            input,
            output,
            standard,
            standard_ohm,
        } => {
            anyhow::ensure!(
                standard.len() == standard_ohm.len(),
                "give one --standard-ohm per --standard"
            );
            anyhow::ensure!(!standard.is_empty(), "at least one standard is required");
            anyhow::ensure!(
                standard_ohm.iter().all(|value| *value > 0.0),
                "every standard_ohm must be positive"
            );
            let config = AnalysisConfig::for_mode(AnalysisMode::Diagnose);
            let mut points = Vec::new();
            let mut standards = Vec::new();
            let mut standard_label = Vec::new();
            for (path, resistance) in standard.iter().zip(standard_ohm.iter()) {
                let imported = load_imported(path, &config)?;
                let mut spectrum = imported.spectrum.points.clone();
                spectrum.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
                standards.push(serde_json::json!({
                    "path": path.display().to_string(),
                    "resistance_ohm": resistance,
                    "points": spectrum.len(),
                }));
                standard_label.push(format!("{} @ {:.3} Ω", path.display(), resistance));
                points.extend(spectrum.iter().map(|point| {
                    let observed = point.z();
                    FixturePoint {
                        frequency_hz: point.frequency_hz,
                        observed,
                        resistance_ohm: *resistance,
                        weight: 1.0,
                    }
                }));
            }
            let model = fit_fixture(&points)
                .ok_or_else(|| anyhow::anyhow!("the fixture fit did not converge"))?;
            // What the fixture leaves unexplained on each standard: the chain
            // floor from which an accuracy can be declared.
            let mut start = 0;
            let mut chain_floor = 0.0f64;
            for entry in standards.iter_mut() {
                let count = entry["points"].as_u64().unwrap_or(0) as usize;
                let deviations = model.standard_deviations(&points[start..start + count]);
                start += count;
                let max = deviations.iter().copied().fold(0.0f64, f64::max);
                let rms = (deviations.iter().map(|value| value * value).sum::<f64>()
                    / deviations.len().max(1) as f64)
                    .sqrt();
                chain_floor = chain_floor.max(max);
                entry["max_relative_deviation"] = serde_json::json!(max);
                entry["rms_relative_deviation"] = serde_json::json!(rms);
            }
            std::fs::create_dir_all(&output)?;
            let payload = serde_json::json!({
                "standards": standards,
                "chain_floor": chain_floor,
                "n_points": points.len(),
                "gain_re": model.gain.re,
                "gain_im": model.gain.im,
                "gain_magnitude": model.gain.magnitude(),
                "gain_phase_deg": model.gain.phase_deg(),
                "inductance_h": model.inductance_h,
                "capacitance_f": model.capacitance_f,
                "rss": model.rss,
                "iterations": model.iterations,
            });
            std::fs::write(
                output.join("fixture.json"),
                serde_json::to_string_pretty(&payload)? + "\n",
            )?;
            let sample = load_imported(&input, &config)?;
            let mut calibrated = String::from("frequency_hz,z_re,z_im\n");
            for point in &sample.spectrum.points {
                let value = model.deembed(point.z(), point.frequency_hz);
                calibrated.push_str(&format!(
                    "{},{},{}\n",
                    point.frequency_hz, value.re, value.im
                ));
            }
            std::fs::write(output.join("calibrated.csv"), calibrated)?;
            let markdown = format!(
                "# Reference-standard fixture calibration\n\n\
                 Standards: {}  \nPoints: {}  \n\
                 Gain: {:.6} ∠ {:+.4}°  \nInductance: {:.6e} H  \nCapacitance: {:.6e} F  \n\
                 Residual RSS: {:.6e}  \nIterations: {}  \n\
                 Chain floor (largest relative deviation of a de-embedded standard): {:.2} %\n",
                standard_label.join("; "),
                points.len(),
                model.gain.magnitude(),
                model.gain.phase_deg(),
                model.inductance_h,
                model.capacitance_f,
                model.rss,
                model.iterations,
                100.0 * chain_floor
            );
            std::fs::write(output.join("fixture.md"), markdown)?;
            println!(
                "fixture: g={:.6} ∠ {:+.4}°, L={:.3e} H, C={:.3e} F, RSS={:.3e}, chain floor {:.2} %",
                model.gain.magnitude(),
                model.gain.phase_deg(),
                model.inductance_h,
                model.capacitance_f,
                model.rss,
                100.0 * chain_floor
            );
            println!("wrote {}", output.join("fixture.json").display());
            println!("wrote {}", output.join("calibrated.csv").display());
            Ok(())
        }
        Cmd::Calibrate {
            input,
            output,
            reference,
            max_segments,
            segment_penalty,
            huber_delta,
            reject_above,
            seed,
            mode,
        } => {
            anyhow::ensure!(max_segments >= 1, "max_segments must be at least 1");
            anyhow::ensure!(huber_delta >= 0.0, "huber_delta must be non-negative");
            if let Some(limit) = reject_above {
                anyhow::ensure!(limit > 0.0, "reject_above must be positive");
            }
            let mut config = AnalysisConfig::for_mode(mode.into());
            config.candidates = vec![reference.clone()];
            config.run_uncertainty = false;
            config.fitting.seed = seed;
            config.artifacts = ArtifactLevel::Report;
            let mut imported = load_imported(&input, &config)?;
            imported
                .spectrum
                .points
                .sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
            let calibration_config = CalibrationConfig {
                max_segments,
                segment_penalty: segment_penalty.unwrap_or(0.0),
                auto_penalty: segment_penalty.is_none(),
                huber_delta: (huber_delta > 0.0).then_some(huber_delta),
                reject_above,
                robust_iterations: 8,
            };
            let build_points = |spectrum: &eis_core::Spectrum,
                                fit: &eis_fit::FitResult,
                                original: Option<&eis_core::Spectrum>|
             -> anyhow::Result<Vec<CalibrationPoint>> {
                anyhow::ensure!(
                    spectrum.points.len() == fit.residuals.len(),
                    "the fit has {} residuals for {} points",
                    fit.residuals.len(),
                    spectrum.points.len()
                );
                let observed_points = original.unwrap_or(spectrum);
                anyhow::ensure!(
                    observed_points.points.len() == spectrum.points.len(),
                    "the original and calibrated spectra have different lengths"
                );
                Ok(spectrum
                    .points
                    .iter()
                    .zip(observed_points.points.iter())
                    .zip(fit.residuals.iter())
                    .map(|((current, original), residual)| {
                        let observed = original.z();
                        let model = current.z()
                            - Complex64::new(residual.residual_re, residual.residual_im);
                        CalibrationPoint {
                            frequency_hz: original.frequency_hz,
                            observed,
                            model,
                            weight: 1.0 / observed.norm_sqr().max(f64::MIN_POSITIVE),
                        }
                    })
                    .collect())
            };
            // Alternate the reference fit and the gain estimate. The gain is a
            // property of the instrument; the circuit parameters must not absorb
            // it. The loop is a block-coordinate descent on the joint objective.
            let mut current = imported.clone();
            let mut last_fit: Option<eis_fit::FitResult> = None;
            let mut outer_iterations = 0;
            for _ in 0..5 {
                outer_iterations += 1;
                let report = analyze(&current, &config)?;
                let fit = report
                    .fits
                    .iter()
                    .find(|fit| fit.circuit == reference)
                    .or_else(|| report.fits.first())
                    .cloned()
                    .ok_or_else(|| anyhow::anyhow!("the reference circuit did not converge"))?;
                let points = build_points(&current.spectrum, &fit, None)?;
                let calibration = calibrate(&points, &calibration_config);
                last_fit = Some(fit);
                if calibration.segments.len() == 1 && calibration.improvement().abs() < 1.0e-6 {
                    break;
                }
                for (index, point) in current.spectrum.points.iter_mut().enumerate() {
                    let gain = calibration
                        .gain_at(index)
                        .map(|gain| gain.as_complex())
                        .unwrap_or(Complex64::new(1.0, 0.0));
                    if gain.norm_sqr() > f64::MIN_POSITIVE {
                        let value = point.z() / gain;
                        point.z_re = value.re;
                        point.z_im = value.im;
                    }
                }
            }
            let fit = last_fit.ok_or_else(|| anyhow::anyhow!("no fit was produced"))?;
            // The total gain maps the original observed spectrum to the final
            // circuit model: Z_obs = g_total * Z_model.
            let total_points = build_points(&current.spectrum, &fit, Some(&imported.spectrum))?;
            let calibration = calibrate(&total_points, &calibration_config);
            std::fs::create_dir_all(&output)?;
            let calibrated_relative_rmse =
                (calibration.rss / total_points.len().max(1) as f64).sqrt();
            let payload = serde_json::json!({
                "input": input.display().to_string(),
                "reference": reference,
                "fitted_circuit": fit.circuit,
                "n_points": total_points.len(),
                "fit_relative_rmse": fit.relative_rmse,
                "calibrated_relative_rmse": calibrated_relative_rmse,
                "outer_iterations": outer_iterations,
                "segments": calibration.segments,
                "rss": calibration.rss,
                "baseline_rss": calibration.baseline_rss,
                "improvement": calibration.improvement(),
                "bic": calibration.bic,
                "huber_iterations": calibration.iterations,
            });
            std::fs::write(
                output.join("calibration.json"),
                serde_json::to_string_pretty(&payload)? + "\n",
            )?;
            let mut calibrated = String::from("frequency_hz,z_re,z_im\n");
            for (index, point) in imported.spectrum.points.iter().enumerate() {
                let gain = calibration
                    .gain_at(index)
                    .map(|gain| gain.as_complex())
                    .unwrap_or(Complex64::new(1.0, 0.0));
                let value = if gain.norm_sqr() > f64::MIN_POSITIVE {
                    point.z() / gain
                } else {
                    point.z()
                };
                calibrated.push_str(&format!(
                    "{},{},{}\n",
                    point.frequency_hz, value.re, value.im
                ));
            }
            std::fs::write(output.join("calibrated.csv"), calibrated)?;
            let mut markdown = String::from("# Complex-gain calibration\n\n");
            markdown.push_str(&format!(
                "Reference: `{}`  \nPoints: {}  \nOuter iterations: {}  \n\
                 Fit relative RMSE: {:.4}  \nCalibrated relative RMSE: {:.4}  \n\
                 Baseline RSS: {:.6e}  \nCalibrated RSS: {:.6e}  \nImprovement: {:.2} %\n\n\
                 | segment | first (Hz) | last (Hz) | |g| | phase (deg) |\n\
                 | ---: | ---: | ---: | ---: | ---: |\n",
                fit.circuit,
                total_points.len(),
                outer_iterations,
                fit.relative_rmse,
                calibrated_relative_rmse,
                calibration.baseline_rss,
                calibration.rss,
                100.0 * calibration.improvement()
            ));
            for (index, segment) in calibration.segments.iter().enumerate() {
                markdown.push_str(&format!(
                    "| {} | {:.4} | {:.4} | {:.6} | {:+.4} |\n",
                    index + 1,
                    total_points[segment.first].frequency_hz,
                    total_points[segment.last].frequency_hz,
                    segment.gain.magnitude(),
                    segment.gain.phase_deg()
                ));
            }
            std::fs::write(output.join("calibration.md"), markdown)?;
            println!(
                "calibration: {} segment(s), |g| {}..{}, improvement {:.2} %, RSS {:.3e} -> {:.3e}",
                calibration.segments.len(),
                calibration
                    .segments
                    .iter()
                    .map(|segment| segment.gain.magnitude())
                    .fold(f64::INFINITY, f64::min),
                calibration
                    .segments
                    .iter()
                    .map(|segment| segment.gain.magnitude())
                    .fold(f64::NEG_INFINITY, f64::max),
                100.0 * calibration.improvement(),
                calibration.baseline_rss,
                calibration.rss
            );
            println!("wrote {}", output.join("calibration.json").display());
            println!("wrote {}", output.join("calibrated.csv").display());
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
