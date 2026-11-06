//! The explicit candidate set (`AnalysisConfig::candidates`).

use eis_core::{Circuit, ImportedSpectrum, IngestConfig};
use eis_pipeline::{analyze, AnalysisConfig, AnalysisMode};

fn spectrum() -> ImportedSpectrum {
    let circuit: Circuit = "R0-p(R1,C1)".parse().expect("parses");
    let mut csv = String::from("frequency_hz,z_re,z_im\n");
    for index in 0..36 {
        let frequency = 1e-2 * 10f64.powf(index as f64 / 5.0);
        let z = circuit.impedance(frequency, &[10.0, 200.0, 1e-5]);
        csv.push_str(&format!("{frequency},{},{}\n", z.re, z.im));
    }
    ImportedSpectrum::from_csv_str(&csv, "fixed.csv", &IngestConfig::default())
        .expect("the spectrum imports")
}

fn config(candidates: &[&str]) -> AnalysisConfig {
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.run_uncertainty = false;
    config.candidates = candidates.iter().map(|code| code.to_string()).collect();
    config
}

#[test]
fn exactly_the_given_circuits_are_fitted_and_ranked() {
    let codes = ["R0-p(R1,C1)", "R0-p(R1,CPE1)", "R0-C1", "R0-p(CPE1,R1)"];
    let report = analyze(&spectrum(), &config(&codes)).expect("the analysis runs");
    let mut fitted = report
        .ranked
        .iter()
        .map(|entry| entry.circuit.clone())
        .collect::<Vec<_>>();
    fitted.sort();
    // The duplicate spelling of the CPE arc is fitted once.
    assert_eq!(fitted, ["R0-C1", "R0-p(R1,C1)", "R0-p(R1,CPE1)"]);
    assert_eq!(
        report.decision.selected_circuit.as_deref(),
        Some("R0-p(R1,C1)")
    );
}

#[test]
fn an_invalid_candidate_is_an_error() {
    assert!(analyze(&spectrum(), &config(&["R0-X1"])).is_err());
}

#[test]
fn the_extended_elements_need_the_flag() {
    let mut options = config(&["R0-p(R1,C1)", "R0-Wog1"]);
    let error = analyze(&spectrum(), &options).expect_err("rejected without the flag");
    assert!(format!("{error:#}").contains("extended"));
    options.extended_diffusion = true;
    let report = analyze(&spectrum(), &options).expect("accepted with the flag");
    assert_eq!(report.ranked.len(), 2);
    // The reference circuit follows the same rule.
    let mut options = config(&["R0-p(R1,C1)"]);
    options.reference_expression = Some("R0-Gf1".to_string());
    assert!(analyze(&spectrum(), &options).is_err());
}

#[test]
fn the_default_library_proposes_no_extended_element() {
    let mut options = AnalysisConfig::for_mode(AnalysisMode::Quick);
    options.run_uncertainty = false;
    let report = analyze(&spectrum(), &options).expect("runs");
    assert!(report.ranked.iter().all(|entry| !entry
        .circuit
        .parse::<Circuit>()
        .expect("parses")
        .uses_extended_elements()));
    options.extended_diffusion = true;
    let report = analyze(&spectrum(), &options).expect("runs");
    assert!(report.ranked.iter().any(|entry| entry
        .circuit
        .parse::<Circuit>()
        .expect("parses")
        .uses_extended_elements()));
}

#[test]
fn consensus_passes_report_the_most_frequent_topology() {
    let codes = ["R0-p(R1,C1)", "R0-p(R1,CPE1)", "R0-C1"];
    let mut options = config(&codes);
    let single = analyze(&spectrum(), &options).expect("one pass runs");
    options.consensus_passes = 3;
    let report = analyze(&spectrum(), &options).expect("three passes run");
    // Every pass finds the generating circuit, so the vote is unanimous.
    assert_eq!(
        report.decision.selected_circuit,
        single.decision.selected_circuit
    );
    assert!(report
        .warnings
        .iter()
        .any(|warning| warning.starts_with("consensus: 3 of 3 search passes")));
}
