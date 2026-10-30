//! Per-model profile/bootstrap of the raw Top-5.

use eis_core::ingest::{ImportedSpectrum, IngestConfig};
use eis_core::Circuit;
use eis_pipeline::{analyze, AnalysisConfig, AnalysisMode};

fn imported() -> ImportedSpectrum {
    let circuit: Circuit = "R0-p(R1,CPE1)".parse().unwrap();
    let mut text = String::from("frequency_hz,z_re,z_im\n");
    for index in 0..48 {
        let frequency = 10f64.powf(-2.0 + 6.0 * index as f64 / 47.0);
        let z = circuit.impedance(frequency, &[10.0, 100.0, 1e-3, 0.85]);
        text.push_str(&format!("{frequency},{},{}\n", z.re, z.im));
    }
    ImportedSpectrum::from_csv_str(&text, "synthetic.csv", &IngestConfig::default()).unwrap()
}

#[test]
fn top5_uncertainty_covers_each_competitive_model() {
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.run_uncertainty = false;
    config.top5_uncertainty = true;
    config.uncertainty.bootstrap_samples = 3;
    config.uncertainty.profile_points = 3;
    config.uncertainty.sensitivities = false;
    config.uncertainty.stability_seeds = 0;
    let report = analyze(&imported(), &config).unwrap();
    let top5 = report.top5_uncertainty.as_ref().expect("Top-5 uncertainty");
    assert!(top5.models.len() >= 2);
    assert!(
        top5.models.iter().any(|model| model.report.is_some()),
        "{:?}",
        top5.models
    );
    for model in &top5.models {
        if let Some(report) = &model.report {
            assert!(report.profiles.len() >= 3);
            if let Some(bootstrap) = &report.bootstrap {
                assert_eq!(bootstrap.requested, 3);
            }
        }
    }
    let v2 = report.schema();
    assert_eq!(v2.top5_uncertainty, report.top5_uncertainty);
}

#[test]
fn top5_uncertainty_is_absent_by_default() {
    let config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    let value = serde_json::to_value(&config).unwrap();
    assert!(value.get("top5_uncertainty").is_none());
    let report = analyze(&imported(), &config).unwrap();
    assert!(report.top5_uncertainty.is_none());
}
