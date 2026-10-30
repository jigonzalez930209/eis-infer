//! Integration tests of the decision trace and the researcher hints.

use eis_core::ingest::{ImportedSpectrum, IngestConfig};
use eis_core::Circuit;
use eis_pipeline::{analyze, write_artifacts, AnalysisConfig, AnalysisMode, ArtifactLevel};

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

fn imported(code: &str, params: &[f64], decades: (f64, f64), n: usize) -> ImportedSpectrum {
    let text = csv_from_circuit(code, params, decades, n);
    ImportedSpectrum::from_csv_str(&text, "synthetic.csv", &IngestConfig::default()).unwrap()
}

#[test]
fn the_trace_records_every_stage_and_the_candidates() {
    let imported = imported("R0-p(R1,CPE1)", &[10.0, 100.0, 1e-3, 0.85], (-2.0, 4.0), 48);
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.trace = true;
    let report = analyze(&imported, &config).unwrap();
    let trace = report.trace.as_ref().expect("the trace is present");
    assert_eq!(trace.mode, AnalysisMode::Quick);
    for stage in ["ingest", "quality", "lin_kk", "drt", "ranking", "decision"] {
        assert!(
            trace.stages.iter().any(|entry| entry.stage == stage),
            "missing stage {stage}: {:?}",
            trace
                .stages
                .iter()
                .map(|entry| entry.stage.clone())
                .collect::<Vec<_>>()
        );
    }
    assert!(!trace.candidates.is_empty());
    assert!(!trace.hints.hints.is_empty());
    // The ranking stage records the AICc order and the parsimony policy.
    let ranking = trace
        .stages
        .iter()
        .find(|stage| stage.stage == "ranking")
        .unwrap();
    assert!(ranking
        .decisions
        .iter()
        .any(|decision| decision.choice.contains("AICc")));
}

#[test]
fn the_trace_and_the_hints_are_written_in_report_only_mode() {
    let imported = imported("R0-p(R1,CPE1)", &[10.0, 100.0, 1e-3, 0.85], (-2.0, 4.0), 48);
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.trace = true;
    config.artifacts = ArtifactLevel::Report;
    let report = analyze(&imported, &config).unwrap();
    let directory = std::env::temp_dir().join(format!("eis-trace-{}", std::process::id()));
    let _ = std::fs::remove_dir_all(&directory);
    write_artifacts(&report, &imported.spectrum, &directory, &config).unwrap();

    assert!(directory.join("final_report.json").exists());
    assert!(directory.join("final_report.md").exists());
    assert!(directory.join("trace.json").exists());
    assert!(
        !directory.join("normalized_spectrum.csv").exists(),
        "report mode must not write the full artifact set"
    );
    let trace: serde_json::Value =
        serde_json::from_str(&std::fs::read_to_string(directory.join("trace.json")).unwrap())
            .unwrap();
    assert!(trace["stages"].as_array().unwrap().len() >= 5);
    assert!(!trace["candidates"].as_array().unwrap().is_empty());
    let report_json: serde_json::Value = serde_json::from_str(
        &std::fs::read_to_string(directory.join("final_report.json")).unwrap(),
    )
    .unwrap();
    assert!(!report_json["hints"]["hints"].as_array().unwrap().is_empty());
    assert_eq!(report_json["trace"]["run_id"], trace["run_id"]);
    let _ = std::fs::remove_dir_all(&directory);
}

#[test]
fn a_narrow_band_produces_an_actionable_hint() {
    let imported = imported("R0-p(R1,CPE1)", &[10.0, 100.0, 1e-3, 0.85], (0.0, 1.0), 12);
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.trace = true;
    let report = analyze(&imported, &config).unwrap();
    let codes = report
        .hints
        .hints
        .iter()
        .map(|hint| hint.code.as_str())
        .collect::<Vec<_>>();
    assert!(
        codes.contains(&"QC_NARROW_BAND") || codes.contains(&"COVERAGE_LOW_FREQUENCY"),
        "expected a coverage hint, got {codes:?}"
    );
    assert!(report.hints.next_measurement.is_some());
    // The list is sorted by priority: no hint may follow a more urgent one.
    let priorities = report
        .hints
        .hints
        .iter()
        .map(|hint| hint.priority)
        .collect::<Vec<_>>();
    assert!(priorities.windows(2).all(|pair| pair[0] <= pair[1]));
}

#[test]
fn hints_reflect_a_lin_kk_failure() {
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let mut text = String::from("frequency_hz,z_re,z_im\n");
    for k in 0..50 {
        let f = 10f64.powf(-2.0 + 6.0 * k as f64 / 49.0);
        let z = circuit.impedance(f, &[10.0, 200.0, 1e-3]);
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
    assert_eq!(report.lin_kk.status, "fail");
    assert!(report
        .hints
        .hints
        .iter()
        .any(|hint| hint.code == "KK_FAIL" && hint.priority == 1));
    assert!(report
        .hints
        .next_measurement
        .as_deref()
        .is_some_and(|text| !text.is_empty()));
}
