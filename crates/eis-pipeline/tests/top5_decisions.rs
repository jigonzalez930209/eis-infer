//! Aggregate-top5 emission of the descriptive decision block.

use eis_core::ingest::{ImportedSpectrum, IngestConfig};
use eis_core::Circuit;
use eis_pipeline::report::model::analysis::{LoadedReport, LoadedReports, Top5AnalysisReport};
use eis_pipeline::{analyze, AnalysisConfig, AnalysisMode};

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
fn aggregate_top5_emits_one_decision_per_spectrum() {
    let text = csv_from_circuit("R0-p(R1,CPE1)", &[10.0, 100.0, 1e-3, 0.85], (-2.0, 4.0), 48);
    let imported =
        ImportedSpectrum::from_csv_str(&text, "synthetic.csv", &IngestConfig::default()).unwrap();
    let report = analyze(&imported, &AnalysisConfig::for_mode(AnalysisMode::Quick)).unwrap();
    let loaded = LoadedReports {
        reports: vec![LoadedReport {
            source_path: "synthetic/report.json".to_string(),
            label: "synthetic".to_string(),
            report: report.schema(),
        }],
        skipped: Vec::new(),
    };
    let analysis = Top5AnalysisReport::from_loaded(loaded, 5);
    assert_eq!(analysis.spectra.len(), 1);
    assert_eq!(analysis.decisions.len(), 1);
    let decision = &analysis.decisions[0];
    assert_eq!(decision.spectrum_id, analysis.spectra[0].spectrum_id);
    assert!(!decision.confidence_set.calibrated);
    assert!(!decision.model_set_decision.calibrated);
    assert!(!decision.model_set_decision.note.is_empty());

    let json = serde_json::to_string(&analysis).unwrap();
    let parsed: Top5AnalysisReport = serde_json::from_str(&json).unwrap();
    assert_eq!(parsed, analysis);
}
