//! Frequency-split integration: strict train-only fit and held-out evaluation.

use eis_core::ingest::{ImportedSpectrum, IngestConfig};
use eis_core::split::SplitScheme;
use eis_core::{Circuit, Spectrum};
use eis_fit::decision::DecisionStatus;
use eis_fit::quality::{assess, assess_imported, QualityConfig};
use eis_pipeline::{analyze, AnalysisConfig, AnalysisMode, SplitConfig};

fn csv_from_circuit(code: &str, params: &[f64], decades: (f64, f64), n: usize) -> String {
    let circuit: Circuit = code.parse().unwrap();
    let mut text = String::from("frequency_hz,z_re,z_im\n");
    for k in 0..n {
        let f = 10f64.powf(decades.0 + (decades.1 - decades.0) * k as f64 / (n - 1) as f64);
        let z = circuit.impedance(f, params);
        text.push_str(&format!("{f},{},{}\n", z.re, z.im));
    }
    text
}

fn imported() -> ImportedSpectrum {
    let text = csv_from_circuit("R0-p(R1,CPE1)", &[10.0, 100.0, 1e-3, 0.85], (-2.0, 4.0), 48);
    ImportedSpectrum::from_csv_str(&text, "synthetic.csv", &IngestConfig::default()).unwrap()
}

#[test]
fn split_fits_train_only_and_evaluates_test() {
    let imported = imported();
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.split = Some(SplitConfig {
        scheme: SplitScheme::Block,
        fraction: 0.2,
        seed: 0,
    });
    let report = analyze(&imported, &config).unwrap();
    let split = report.split.as_ref().expect("split evidence");
    assert!(split.plan.is_disjoint());
    assert_eq!(split.train_points, split.plan.train_indices.len());
    assert_eq!(split.test_points, split.plan.test_indices.len());
    assert_eq!(split.train_points + split.test_points, 48);
    assert!(split.strict_train_only);
    assert!(split.test_evaluated);
    let rmse = split.test_relative_rmse.expect("held-out RMSE");
    assert!(rmse.is_finite() && rmse >= 0.0);
    assert_eq!(report.quality.point_count, 48);
    assert_eq!(report.input.point_count, split.train_points);
    assert_eq!(report.input.point_count + split.test_points, 48);
    assert!(report.input.frequency_min_hz >= imported.spectrum.points[0].frequency_hz);
    let envelope = split.top5_prediction.as_ref().expect("Top-5 envelope");
    assert!(envelope.models >= 2);
    assert_eq!(envelope.points.len(), split.test_points);
    let metrics = split.prediction.as_ref().expect("prediction metrics");
    assert_eq!(metrics.points, split.test_points);
    assert!(metrics.relative_rmse.is_finite() && metrics.relative_rmse >= 0.0);
    assert!(metrics.p90_relative >= metrics.median_relative);
    assert!(metrics.p95_relative >= metrics.p90_relative);
    assert!(!split.top5_metrics.is_empty());
    assert_eq!(split.test_relative_residuals.len(), split.test_points);
    assert!(split
        .test_relative_residuals
        .iter()
        .all(|value| *value >= 0.0));
    let best = split.top5_best_relative_rmse.expect("best Top-5 RMSE");
    let median = split.top5_median_relative_rmse.expect("median Top-5 RMSE");
    let worst = split.top5_worst_relative_rmse.expect("worst Top-5 RMSE");
    assert!(best <= median && median <= worst);
    assert!(split.top1_advantage.is_some());
    assert!(envelope.equivalent_within(envelope.max_relative_spread().unwrap()));
    let v2 = report.schema();
    assert_eq!(v2.split, report.split);
}

#[test]
fn split_does_not_degrade_the_measurement_quality() {
    let imported = imported();
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.split = Some(SplitConfig {
        scheme: SplitScheme::Block,
        fraction: 0.2,
        seed: 0,
    });
    let report = analyze(&imported, &config).unwrap();
    let split = report.split.as_ref().expect("split evidence");

    // The report describes the ingested measurement, whatever the split.
    let expected = assess_imported(&imported, &QualityConfig::default());
    assert_eq!(report.quality, expected);
    assert_eq!(
        report.quality.point_count,
        imported.spectrum.points.len(),
        "quality must count every ingested point"
    );
    assert_eq!(report.quality.missing_frequency_count, 0);
    assert!(report.quality.outlier_indices.is_empty());

    // The decimated training series, which the split creates on purpose,
    // reports artificial gaps and a lower score; it must never reach the
    // quality report, or a valid measurement would be rejected by `data_valid`.
    let train = split
        .plan
        .train_indices
        .iter()
        .filter_map(|index| imported.spectrum.points.get(*index))
        .copied()
        .collect::<Vec<_>>();
    let decimated = assess(&Spectrum::new(train).unwrap(), &QualityConfig::default());
    assert!(decimated.missing_frequency_count > 0);
    assert!(decimated.quality_score < report.quality.quality_score);
}

#[test]
fn split_reports_train_sufficiency_without_touching_quality() {
    let imported = imported();
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.split = Some(SplitConfig {
        scheme: SplitScheme::Interleaved,
        fraction: 0.2,
        seed: 0,
    });
    let report = analyze(&imported, &config).unwrap();
    let split = report.split.as_ref().expect("split evidence");
    let sufficiency = split.train_sufficiency.as_ref().expect("train sufficiency");
    assert_eq!(
        sufficiency.state,
        eis_fit::quality::TrainSufficiencyState::Sufficient
    );
    assert_eq!(sufficiency.point_count, split.train_points);
    assert!(sufficiency.disjoint);
    // The measurement report is the same with and without the split.
    let plain = analyze(&imported, &AnalysisConfig::for_mode(AnalysisMode::Quick)).unwrap();
    assert_eq!(report.quality, plain.quality);
    assert!(plain.split.is_none());
}

#[test]
fn insufficient_train_subset_is_not_data_invalid() {
    let imported = imported();
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.split = Some(SplitConfig {
        scheme: SplitScheme::HighTail,
        fraction: 0.9,
        seed: 0,
    });
    let report = analyze(&imported, &config).unwrap();
    let split = report.split.as_ref().expect("split evidence");
    let sufficiency = split.train_sufficiency.as_ref().expect("train sufficiency");
    assert!(!sufficiency.is_usable());
    assert!(sufficiency
        .reason_codes
        .iter()
        .any(|code| code.starts_with("train_")));
    // The measurement is valid; only the experiment is insufficient.
    assert!(report.quality.usable_for_fitting);
    assert_eq!(report.decision.status, DecisionStatus::Rejected);
    assert!(report
        .decision
        .reason
        .as_deref()
        .unwrap_or_default()
        .contains("train subset insufficient"));
    let v2 = report.schema();
    assert_eq!(v2.decision.data_valid, Some(true));
    let state = v2.model_set_decision.expect("model-set decision").state;
    assert_eq!(
        state,
        eis_pipeline::report::model::analysis::DecisionState::TrainSubsetInsufficient
    );
}

#[test]
fn split_config_is_absent_from_the_default_serialization() {
    let config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    let value = serde_json::to_value(&config).unwrap();
    assert!(value.get("split").is_none());
}

#[test]
fn split_plan_is_deterministic() {
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.split = Some(SplitConfig {
        scheme: SplitScheme::Interleaved,
        fraction: 0.25,
        seed: 0,
    });
    let first = analyze(&imported(), &config).unwrap();
    let second = analyze(&imported(), &config).unwrap();
    assert_eq!(first.split, second.split);
    assert_eq!(
        first.split.unwrap().plan.split_hash,
        second.split.unwrap().plan.split_hash
    );
}

#[test]
fn random_log_frequency_split_is_seeded_and_disjoint() {
    let imported = imported();
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.split = Some(SplitConfig {
        scheme: SplitScheme::RandomLogFrequency,
        fraction: 0.2,
        seed: 7,
    });
    let first = analyze(&imported, &config).unwrap();
    let second = analyze(&imported, &config).unwrap();
    let split = first.split.as_ref().expect("split evidence");
    assert!(split.plan.is_disjoint());
    assert!((split.plan.test_fraction() - 0.2).abs() < 0.06);
    assert_eq!(first.split, second.split);

    config.split = Some(SplitConfig {
        scheme: SplitScheme::RandomLogFrequency,
        fraction: 0.2,
        seed: 8,
    });
    let other = analyze(&imported, &config).unwrap();
    assert_ne!(
        first.split.as_ref().unwrap().plan.test_indices,
        other.split.as_ref().unwrap().plan.test_indices
    );
}
