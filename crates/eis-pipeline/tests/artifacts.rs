//! Integration tests of the auditable artifact set (production gate D5.1).

use eis_core::ingest::{ImportedSpectrum, IngestConfig};
use eis_core::Circuit;
use eis_pipeline::{analyze, max_deviation, write_artifacts, AnalysisConfig, AnalysisMode};

/// Builds a CSV table from a circuit simulation.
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

#[test]
fn artifacts_are_written_and_the_run_reproduces() {
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50);
    let imported =
        ImportedSpectrum::from_csv_str(&text, "synthetic.csv", &IngestConfig::default()).unwrap();
    let config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    let report = analyze(&imported, &config).unwrap();
    let directory = std::env::temp_dir().join(format!("eis-artifacts-{}", std::process::id()));
    let _ = std::fs::remove_dir_all(&directory);
    write_artifacts(&report, &imported.spectrum, &directory, &config).unwrap();

    // The twelve the legacy report artifacts and the the result contract report exist and carry content.
    for name in [
        "normalized_spectrum.csv",
        "quality_report.json",
        "kk_residuals.csv",
        "drt.json",
        "ml_predictions.json",
        "candidates.json",
        "final_report.json",
        "final_report.md",
        "report.json",
        "run_config.yaml",
        "run_manifest.json",
    ] {
        let path = directory.join(name);
        assert!(path.exists(), "{name} missing");
        assert!(
            std::fs::metadata(&path).unwrap().len() > 0,
            "{name} is empty"
        );
    }
    assert!(
        directory.join("fits").read_dir().unwrap().count() > 0,
        "fits/ is empty"
    );
    assert!(
        directory.join("uncertainty").join("report.json").exists(),
        "uncertainty/report.json missing"
    );
    // The JSON artifacts parse and the CSV headers are stable.
    for name in [
        "quality_report.json",
        "drt.json",
        "candidates.json",
        "report.json",
        "run_manifest.json",
    ] {
        let text = std::fs::read_to_string(directory.join(name)).unwrap();
        serde_json::from_str::<serde_json::Value>(&text).unwrap_or_else(|error| {
            panic!("{name} is not valid JSON: {error}");
        });
    }
    let normalized = std::fs::read_to_string(directory.join("normalized_spectrum.csv")).unwrap();
    assert!(normalized.starts_with("frequency_hz,z_re,z_im\n"));
    let kk = std::fs::read_to_string(directory.join("kk_residuals.csv")).unwrap();
    assert!(kk.starts_with("frequency_hz,relative_residual,z_fit_re,z_fit_im\n"));
    let yaml = std::fs::read_to_string(directory.join("run_config.yaml")).unwrap();
    assert!(yaml.contains("mode:"), "{yaml}");
    assert!(yaml.contains("resolved_delta_aicc:"), "{yaml}");

    // Reproducibility: a second run and the report loaded from disk match
    // within the gate tolerance.
    let again = analyze(&imported, &config).unwrap();
    let deviation = max_deviation(&report, &again);
    assert!(deviation <= 1e-12, "deviation {deviation:.3e}");
    let loaded = eis_pipeline::AnalysisReport::load_json(directory.join("final_report.json"))
        .expect("the written report loads");
    assert!(max_deviation(&loaded, &report) <= 1e-12);
    let _ = std::fs::remove_dir_all(&directory);
}

#[test]
fn a_physics_rejection_exports_only_the_residual_and_the_diagnosis() {
    // Gate D3.1 contingency: a Lin-KK failure must still surface the
    // per-point residual and the diagnosis, and skip the rest of the set.
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let mut text = String::from("frequency_hz,z_re,z_im\n");
    for k in 0..50 {
        let f = 10f64.powf(-2.0 + 6.0 * k as f64 / 49.0);
        let z = circuit.impedance(f, &[10.0, 200.0, 1e-3]);
        // A hard multiplicative artifact at one mid-band point.
        let (re, im) = if k == 25 {
            (z.re * 8.0, z.im * 8.0)
        } else {
            (z.re, z.im)
        };
        text.push_str(&format!("{f},{re},{im}\n"));
    }
    let imported =
        ImportedSpectrum::from_csv_str(&text, "artifact.csv", &IngestConfig::default()).unwrap();
    let config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    let report = analyze(&imported, &config).unwrap();
    assert_eq!(report.lin_kk.status, "fail", "{:?}", report.lin_kk.status);
    assert!(report.decision.abstain, "{:?}", report.decision);
    let directory = std::env::temp_dir().join(format!("eis-reject-{}", std::process::id()));
    let _ = std::fs::remove_dir_all(&directory);
    write_artifacts(&report, &imported.spectrum, &directory, &config).unwrap();
    assert!(directory.join("kk_residuals.csv").exists());
    assert!(directory.join("final_report.json").exists());
    assert!(directory.join("final_report.md").exists());
    assert!(!directory.join("normalized_spectrum.csv").exists());
    assert!(!directory.join("fits").exists());
    let _ = std::fs::remove_dir_all(&directory);
}
