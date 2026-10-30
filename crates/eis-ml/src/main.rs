//! Command-line interface: synthetic generation, training and top-K inference.

use clap::{Parser, Subcommand, ValueEnum};
use eis_core::Spectrum;
use eis_ml::{compare_models, Dataset, GenerationConfig, Model, Taxonomy, Train};
use std::path::PathBuf;

mod device;

/// Compute device selection.
#[derive(Clone, Copy, Debug, PartialEq, Eq, ValueEnum)]
enum Device {
    /// Use the GPU when compiled in; fall back to CPU on failure.
    Auto,
    /// Force the pure Rust CPU path.
    Cpu,
    /// Require the GPU; fail if it is unavailable.
    Gpu,
}

#[derive(Parser)]
struct Cli {
    #[command(subcommand)]
    command: Cmd,
}

#[derive(Subcommand)]
enum Cmd {
    /// Generates a synthetic dataset (optionally with artifact negatives).
    Generate {
        /// Output JSON path.
        #[arg(long)]
        output: PathBuf,
        /// Examples per class.
        #[arg(long, default_value_t = 2000)]
        per_class: usize,
        /// Examples of the negative `artifact` class.
        #[arg(long, default_value_t = 0)]
        negatives: usize,
        /// Points per feature channel.
        #[arg(long, default_value_t = 64)]
        bins: usize,
        /// Maximum relative noise.
        #[arg(long, default_value_t = 0.02)]
        noise: f64,
        /// Generation seed.
        #[arg(long, default_value_t = 42)]
        seed: u64,
    },
    /// Trains the MLP on a generated dataset.
    Train {
        /// Input dataset JSON path.
        #[arg(long)]
        dataset: PathBuf,
        /// Output model artifact path.
        #[arg(long)]
        model: PathBuf,
        /// Optional JSON training configuration (overrides the flags below).
        #[arg(long)]
        config: Option<PathBuf>,
        /// Number of epochs.
        #[arg(long, default_value_t = 80)]
        epochs: usize,
        /// Hidden layer width.
        #[arg(long, default_value_t = 128)]
        hidden: usize,
        /// Learning rate.
        #[arg(long, default_value_t = 1e-3)]
        lr: f32,
        /// Batch size (GPU backend).
        #[arg(long, default_value_t = 64)]
        batch_size: usize,
        /// Training seed.
        #[arg(long, default_value_t = 42)]
        seed: u64,
        /// Fit a softmax temperature on the validation split.
        #[arg(long, default_value_t = true)]
        calibrate: bool,
        /// Disable the temperature calibration (overrides `--calibrate`).
        #[arg(long)]
        no_calibrate: bool,
        /// Checkpoint path (resume and best-model saving).
        #[arg(long)]
        checkpoint: Option<PathBuf>,
        /// Compute device.
        #[arg(long, value_enum, default_value_t = Device::Auto)]
        device: Device,
    },
    /// Proposes the most likely circuits for a CSV spectrum.
    Predict {
        /// Input spectrum CSV (`frequency_hz,z_re,z_im`).
        #[arg(long)]
        input: PathBuf,
        /// Model artifact path.
        #[arg(long)]
        model: PathBuf,
        /// Number of proposals to print.
        #[arg(long, default_value_t = 5)]
        top_k: usize,
        /// Compute device.
        #[arg(long, value_enum, default_value_t = Device::Auto)]
        device: Device,
    },
    /// Leave-one-group-out cross-validation over a dataset.
    CrossValidate {
        /// Input dataset JSON path.
        #[arg(long)]
        dataset: PathBuf,
        /// Number of sampled folds (0 = every group).
        #[arg(long, default_value_t = 5)]
        folds: usize,
        /// Number of epochs per fold.
        #[arg(long, default_value_t = 30)]
        epochs: usize,
        /// Hidden layer width.
        #[arg(long, default_value_t = 64)]
        hidden: usize,
        /// Learning rate.
        #[arg(long, default_value_t = 3e-3)]
        lr: f32,
        /// Sampling seed.
        #[arg(long, default_value_t = 42)]
        seed: u64,
        /// Optional output JSON path for the fold summary.
        #[arg(long)]
        output: Option<PathBuf>,
    },
    /// Retrains a model and keeps the candidate only if it improves.
    Retrain {
        /// New labelled dataset JSON path.
        #[arg(long)]
        dataset: PathBuf,
        /// Current model artifact.
        #[arg(long)]
        model: PathBuf,
        /// Candidate model output path.
        #[arg(long)]
        output: PathBuf,
        /// Number of epochs.
        #[arg(long, default_value_t = 30)]
        epochs: usize,
        /// Hidden layer width.
        #[arg(long, default_value_t = 64)]
        hidden: usize,
        /// Learning rate.
        #[arg(long, default_value_t = 3e-3)]
        lr: f32,
        /// Training seed.
        #[arg(long, default_value_t = 42)]
        seed: u64,
        /// Minimum top-5 improvement required to accept the candidate.
        #[arg(long, default_value_t = 0.0)]
        min_improvement: f64,
        /// Accept the candidate regardless of the comparison.
        #[arg(long, default_value_t = false)]
        force: bool,
        /// Optional JSON comparison report.
        #[arg(long)]
        report: Option<PathBuf>,
    },
}

fn main() -> anyhow::Result<()> {
    match Cli::parse().command {
        Cmd::Generate {
            output,
            per_class,
            negatives,
            bins,
            noise,
            seed,
        } => {
            let config = GenerationConfig {
                per_class,
                negatives,
                bins,
                seed,
                noise_max: noise,
                ..GenerationConfig::default()
            };
            Dataset::generate_with(&Taxonomy::default(), &config)?.save(output)
        }
        Cmd::Train {
            dataset,
            model,
            config,
            epochs,
            hidden,
            lr,
            batch_size,
            seed,
            calibrate,
            no_calibrate,
            checkpoint,
            device,
        } => {
            let data = Dataset::load(dataset)?;
            anyhow::ensure!(!data.data.is_empty(), "empty dataset");
            let config = match config {
                Some(path) => serde_json::from_reader(std::fs::File::open(path)?)?,
                None => Train {
                    hidden,
                    epochs,
                    lr,
                    seed,
                    batch: batch_size,
                    calibrate: calibrate && !no_calibrate,
                    checkpoint,
                    ..Train::default()
                },
            };
            let (train, validation, test) = data.split();
            anyhow::ensure!(!test.data.is_empty(), "empty test split");
            if validation.data.is_empty() && config.calibrate {
                eprintln!("warning: empty validation split; calibration is skipped");
            }
            let trained = device::fit(&config, &train, &validation, device)?;
            let test_report = trained.evaluate(&test, 5);
            println!(
                "backend={} val={:.4} test={:.4} top5={:.4} macro_f1={:.4} ece={:.4} T={}",
                trained.backend,
                trained.validation_accuracy,
                test_report.accuracy,
                test_report.top_k_accuracy,
                test_report.macro_f1,
                test_report.expected_calibration_error,
                trained
                    .calibration
                    .map_or("none".to_string(), |calibration| format!(
                        "{:.3}",
                        calibration.temperature
                    ))
            );
            for class in &test_report.classes {
                println!(
                    "  {:<16} support={:<6} precision={:.3} recall={:.3} f1={:.3}",
                    class.name, class.support, class.precision, class.recall, class.f1
                );
            }
            trained.save(model)
        }
        Cmd::Predict {
            input,
            model,
            top_k,
            device,
        } => {
            let spectrum = Spectrum::from_csv(input)?;
            let model = Model::load(model)?;
            let prediction = device::predict(&model, &spectrum, device)?;
            let mut indices = (0..prediction.probabilities.len()).collect::<Vec<_>>();
            indices.sort_by(|&a, &b| {
                prediction.probabilities[b].total_cmp(&prediction.probabilities[a])
            });
            for index in indices.into_iter().take(top_k) {
                let probability = prediction.probabilities[index];
                let class = &model.taxonomy.classes[index];
                println!("{probability:.4} {} {}", class.name, class.circuit);
            }
            println!(
                "entropy={:.3} ood_score={} ood_state={}",
                prediction.entropy,
                prediction
                    .ood_score
                    .map_or("none".to_string(), |score| format!("{score:.3}")),
                prediction.ood_state.as_deref().unwrap_or("none")
            );
            Ok(())
        }
        Cmd::CrossValidate {
            dataset,
            folds,
            epochs,
            hidden,
            lr,
            seed,
            output,
        } => {
            let data = Dataset::load(dataset)?;
            anyhow::ensure!(!data.data.is_empty(), "empty dataset");
            let fold_data = data.leave_one_group_out_sample(folds, seed);
            anyhow::ensure!(!fold_data.is_empty(), "no folds available");
            let mut accuracies = Vec::new();
            let mut top_k = Vec::new();
            let mut f1 = Vec::new();
            for (index, (train, test)) in fold_data.iter().enumerate() {
                let config = Train {
                    hidden,
                    epochs,
                    lr,
                    seed,
                    calibrate: false,
                    ..Train::default()
                };
                let model = config.fit(train, test)?;
                let report = model.evaluate(test, 5);
                println!(
                    "fold {index}: train={} test={} acc={:.4} top5={:.4} f1={:.4}",
                    train.data.len(),
                    test.data.len(),
                    report.accuracy,
                    report.top_k_accuracy,
                    report.macro_f1
                );
                accuracies.push(report.accuracy);
                top_k.push(report.top_k_accuracy);
                f1.push(report.macro_f1);
            }
            let mean = |values: &[f64]| values.iter().sum::<f64>() / values.len() as f64;
            let std = |values: &[f64]| {
                let mean = mean(values);
                (values
                    .iter()
                    .map(|value| (value - mean).powi(2))
                    .sum::<f64>()
                    / values.len() as f64)
                    .sqrt()
            };
            println!(
                "leave-one-group-out ({} folds): accuracy {:.4} ± {:.4}, top5 {:.4} ± {:.4}, macro_f1 {:.4} ± {:.4}",
                fold_data.len(),
                mean(&accuracies),
                std(&accuracies),
                mean(&top_k),
                std(&top_k),
                mean(&f1),
                std(&f1)
            );
            if let Some(output) = output {
                let summary = serde_json::json!({
                    "folds": fold_data.len(),
                    "accuracy_mean": mean(&accuracies),
                    "accuracy_std": std(&accuracies),
                    "top5_mean": mean(&top_k),
                    "top5_std": std(&top_k),
                    "macro_f1_mean": mean(&f1),
                    "macro_f1_std": std(&f1),
                });
                std::fs::write(output, serde_json::to_string_pretty(&summary)?)?;
            }
            Ok(())
        }
        Cmd::Retrain {
            dataset,
            model,
            output,
            epochs,
            hidden,
            lr,
            seed,
            min_improvement,
            force,
            report,
        } => {
            let data = Dataset::load(dataset)?;
            let current = Model::load(model)?;
            anyhow::ensure!(
                current.feature_version == data.feature_version,
                "feature version mismatch: model '{}' vs dataset '{}'",
                current.feature_version,
                data.feature_version
            );
            let current_names = current
                .taxonomy
                .classes
                .iter()
                .map(|class| class.name.clone())
                .collect::<Vec<_>>();
            let data_names = data
                .taxonomy
                .classes
                .iter()
                .map(|class| class.name.clone())
                .collect::<Vec<_>>();
            anyhow::ensure!(
                current_names == data_names,
                "taxonomy mismatch; retrain from scratch instead"
            );
            let (train, validation, test) = data.split();
            anyhow::ensure!(!test.data.is_empty(), "empty test split");
            let candidate = Train {
                hidden,
                epochs,
                lr,
                seed,
                calibrate: true,
                ..Train::default()
            }
            .fit(&train, &validation)?;
            let comparison = compare_models(&current, &candidate, &test, 5);
            println!(
                "current:   accuracy={:.4} top5={:.4}",
                comparison.current_accuracy, comparison.current_top_k_accuracy
            );
            println!(
                "candidate: accuracy={:.4} top5={:.4} (delta_top5={:+.4} delta_accuracy={:+.4})",
                comparison.candidate_accuracy,
                comparison.candidate_top_k_accuracy,
                comparison.top_k_improvement,
                comparison.accuracy_improvement
            );
            let accepted = force || comparison.top_k_improvement >= min_improvement;
            if accepted {
                candidate.save(&output)?;
                println!("accepted: candidate saved to {}", output.display());
            } else {
                println!(
                    "rejected: keeping the current model (required top-5 improvement {min_improvement:.4})"
                );
            }
            if let Some(report) = report {
                let summary = serde_json::json!({
                    "accepted": accepted,
                    "comparison": comparison,
                });
                std::fs::write(report, serde_json::to_string_pretty(&summary)?)?;
            }
            Ok(())
        }
    }
}
