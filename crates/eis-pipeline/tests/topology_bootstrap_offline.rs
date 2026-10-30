//! Offline topology bootstrap from a stored report.

use eis_core::Circuit;
use eis_pipeline::{
    analyze_path, topology_bootstrap_from_report, AnalysisConfig, AnalysisMode,
    TopologyBootstrapOptions,
};
use std::path::PathBuf;

fn spectrum_csv(path: &PathBuf) {
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let parameters = [10.0, 100.0, 1e-3];
    let mut text = String::from("frequency_hz,z_re,z_im\n");
    for index in 0..48 {
        let frequency = 10f64.powf(-2.0 + 6.0 * index as f64 / 47.0);
        let z = circuit.impedance(frequency, &parameters);
        text.push_str(&format!("{frequency},{},{}\n", z.re, z.im));
    }
    std::fs::write(path, text).unwrap();
}

#[test]
fn the_offline_bootstrap_reads_the_stored_top_k() {
    let directory = std::env::temp_dir().join(format!(
        "eis-topology-bootstrap-{}-{}",
        std::process::id(),
        std::time::SystemTime::now()
            .duration_since(std::time::UNIX_EPOCH)
            .unwrap()
            .as_nanos()
    ));
    std::fs::create_dir_all(&directory).unwrap();
    let csv = directory.join("spectrum.csv");
    spectrum_csv(&csv);
    let config = AnalysisConfig {
        mode: AnalysisMode::Quick,
        artifacts: eis_pipeline::ArtifactLevel::Report,
        ..AnalysisConfig::for_mode(AnalysisMode::Quick)
    };
    let report = analyze_path(&csv, &config).unwrap();
    let report_path = directory.join("final_report.json");
    report.save_json(&report_path).unwrap();
    let result = topology_bootstrap_from_report(
        &report_path,
        &csv,
        TopologyBootstrapOptions {
            top_k: 5,
            samples: 8,
            reference: 0,
            seed: 7,
        },
    )
    .unwrap();
    assert_eq!(result.requested, 8);
    assert!(result.candidates.len() >= 2, "{:?}", result.candidates);
    assert!(result.successful <= 8);
    assert!(!result.note.is_empty());
    let mismatched = directory.join("mismatched.csv");
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let mut text = String::from("frequency_hz,z_re,z_im\n");
    for index in 0..8 {
        let frequency = 10f64.powf(-2.0 + 6.0 * index as f64 / 7.0);
        let z = circuit.impedance(frequency, &[20.0, 50.0, 1e-3]);
        text.push_str(&format!("{frequency},{},{}\n", z.re, z.im));
    }
    std::fs::write(&mismatched, text).unwrap();
    let error = topology_bootstrap_from_report(
        &report_path,
        &mismatched,
        TopologyBootstrapOptions {
            top_k: 5,
            samples: 2,
            reference: 0,
            seed: 7,
        },
    )
    .unwrap_err();
    assert!(error.to_string().contains("source hash"), "{error}");
    let _ = std::fs::remove_dir_all(directory);
}
