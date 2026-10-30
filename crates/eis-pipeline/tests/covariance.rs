//! Integration test of the covariance exported by the analysis report.

use eis_core::ingest::{ImportedSpectrum, IngestConfig};
use eis_core::Circuit;
use eis_pipeline::{analyze, AnalysisConfig, AnalysisMode, AnalysisReport};

/// Builds a deterministic noisy CSV table from a circuit simulation.
fn noisy_csv(code: &str, params: &[f64], decades: (f64, f64), n: usize) -> String {
    let circuit: Circuit = code.parse().unwrap();
    let mut text = String::from("frequency_hz,z_re,z_im\n");
    for k in 0..n {
        let f = 10f64.powf(decades.0 + (decades.1 - decades.0) * k as f64 / (n - 1) as f64);
        let z = circuit.impedance(f, params);
        let phase = k as f64;
        let re = z.re * (1.0 + 0.01 * (0.7 * phase).sin());
        let im = z.im * (1.0 - 0.01 * (1.3 * phase + 0.5).cos());
        text.push_str(&format!("{f},{re},{im}\n"));
    }
    text
}

fn import(code: &str, params: &[f64], decades: (f64, f64), n: usize) -> ImportedSpectrum {
    let text = noisy_csv(code, params, decades, n);
    ImportedSpectrum::from_csv_str(&text, "synthetic.csv", &IngestConfig::default()).unwrap()
}

#[test]
fn the_report_exports_the_covariance_behind_the_standard_errors() {
    let imported = import("R0-p(R1,CPE1)", &[10.0, 100.0, 1e-3, 0.85], (-2.0, 4.0), 48);
    let report = analyze(&imported, &AnalysisConfig::for_mode(AnalysisMode::Quick)).unwrap();
    let selected = report
        .decision
        .selected_circuit
        .as_deref()
        .expect("the quick run answers");
    let fit = report
        .fits
        .iter()
        .find(|fit| fit.circuit == selected)
        .expect("the selected circuit has a stored fit");
    let covariance = fit
        .covariance
        .as_ref()
        .expect("the selected fit exports its parameter covariance");
    assert_eq!(covariance.len(), fit.parameters.len());
    for row in covariance {
        assert_eq!(row.len(), fit.parameters.len());
    }
    for (index, parameter) in fit.parameters.iter().enumerate() {
        let sigma = parameter
            .std_error
            .expect("the parameter has a standard error");
        let diagonal = covariance[index][index].max(0.0).sqrt();
        assert!(
            (diagonal - sigma).abs() <= 1e-12 * sigma.max(1e-300),
            "parameter {}: covariance diagonal {diagonal} vs std_error {sigma}",
            parameter.name
        );
    }

    // The matrix travels through the JSON report, which is what the figures read.
    let text = serde_json::to_string(&report).unwrap();
    assert!(text.contains("\"covariance\""));
    let restored: AnalysisReport = serde_json::from_str(&text).unwrap();
    let restored_fit = restored
        .fits
        .iter()
        .find(|fit| fit.circuit == selected)
        .unwrap();
    assert_eq!(restored_fit.covariance, fit.covariance);
}
