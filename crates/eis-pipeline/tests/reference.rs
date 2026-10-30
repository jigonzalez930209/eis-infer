//! Integration tests of the reference model and the hypothesis table in the
//! end-to-end pipeline.

use eis_core::ingest::{ImportedSpectrum, IngestConfig};
use eis_core::Circuit;
use eis_pipeline::{analyze, AnalysisConfig, AnalysisMode};

/// Builds a CSV table from a circuit simulation.
fn csv_from_circuit(code: &str, params: &[f64], decades: (f64, f64), n: usize) -> String {
    let circuit: Circuit = code.parse().expect("the circuit parses");
    let mut text = String::from("frequency_hz,z_re,z_im\n");
    for k in 0..n {
        let f = 10f64.powf(decades.0 + (decades.1 - decades.0) * k as f64 / (n - 1) as f64);
        let z = circuit.impedance(f, params);
        text.push_str(&format!("{f},{},{}\n", z.re, z.im));
    }
    text
}

fn import(text: &str) -> ImportedSpectrum {
    ImportedSpectrum::from_csv_str(text, "synthetic.csv", &IngestConfig::default())
        .expect("the spectrum imports")
}

#[test]
fn the_hypothesis_table_covers_every_fitted_candidate() {
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50);
    let imported = import(&text);
    let config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    let report = analyze(&imported, &config).expect("the analysis runs");
    assert!(!report.decision.hypotheses.is_empty());
    assert_eq!(
        report.decision.hypotheses.len(),
        report.ranked.len(),
        "the table must cover every ranked candidate"
    );
    // The table is in ranking order and the first row is the reference.
    let selected = report
        .decision
        .selected
        .as_deref()
        .expect("a candidate is selected");
    assert_eq!(report.decision.hypotheses[0].name, selected);
    assert_eq!(report.decision.hypotheses[0].delta_aicc, 0.0);
    // Every row carries the evidence the table exists for.
    for hypothesis in &report.decision.hypotheses {
        assert!(!hypothesis.class.is_empty(), "{hypothesis:?}");
        assert!(hypothesis.max_discrepancy.is_some(), "{hypothesis:?}");
        assert!(hypothesis.discrepancy_hz.is_some(), "{hypothesis:?}");
    }
}

#[test]
fn a_reference_circuit_is_compared_against_the_selection() {
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50);
    let imported = import(&text);
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.reference_expression = Some("R0-p(R1,C1)".to_string());
    let report = analyze(&imported, &config).expect("the analysis runs");
    let reference = report
        .decision
        .hypotheses
        .iter()
        .find(|hypothesis| hypothesis.is_reference)
        .expect("the reference is a row of the table");
    assert_eq!(reference.circuit, "R0-p(R1,C1)");
    // The reference is the model the data was generated from, so the engine
    // either selects it or cannot beat it: the two are then the same model
    // (the selection) or indistinguishable from one another.
    assert!(
        reference.is_selection || reference.indistinguishable,
        "the reference must be the selection or indistinguishable from it: {reference:?}"
    );
    assert!(
        reference.max_discrepancy.expect("a discrepancy") < 0.2,
        "{reference:?}"
    );
}

#[test]
fn the_reference_never_enters_the_ranking() {
    // The comparison must not be able to change the engine's answer: the
    // selection is the one the engine chose without the caller's model.
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50);
    let imported = import(&text);
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.reference_expression = Some("R0-p(R1,C1)-Wo1".to_string());
    let report = analyze(&imported, &config).expect("the analysis runs");
    assert!(
        !report
            .ranked
            .iter()
            .any(|entry| entry.circuit == "R0-p(R1,C1)-Wo1"),
        "the reference must not be ranked: {:?}",
        report.ranked
    );
    let reference = report
        .decision
        .hypotheses
        .iter()
        .find(|hypothesis| hypothesis.is_reference)
        .expect("the reference is a row of the table");
    assert!(!reference.is_selection);
}

#[test]
fn a_reference_circuit_that_the_data_contradicts_is_flagged() {
    // The data is a single RC arc; a reference with a diffusion tail cannot
    // be equivalent to it.
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50);
    let imported = import(&text);
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.reference_expression = Some("R0-p(R1,C1)-Wo1".to_string());
    let report = analyze(&imported, &config).expect("the analysis runs");
    let reference = report
        .decision
        .hypotheses
        .iter()
        .find(|hypothesis| hypothesis.is_reference)
        .expect("the reference is a row of the table");
    assert!(!reference.indistinguishable, "{reference:?}");
}

#[test]
fn an_unparsable_reference_is_ignored_and_reported() {
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50);
    let imported = import(&text);
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.reference_expression = Some("not-a-circuit".to_string());
    let report = analyze(&imported, &config).expect("the analysis runs");
    assert!(report
        .decision
        .hypotheses
        .iter()
        .all(|hypothesis| !hypothesis.is_reference));
    // A dropped reference must not look like "no reference was given".
    assert!(
        report
            .warnings
            .iter()
            .any(|warning| warning.contains("not-a-circuit")),
        "{:?}",
        report.warnings
    );
}

#[test]
fn the_decision_carries_the_selected_circuit() {
    // The name of a candidate is not unique in the pool, so the decision
    // carries the circuit code: the report, the ML veto and the uncertainty
    // analysis must all target the model the decision chose.
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50);
    let imported = import(&text);
    let report = analyze(&imported, &AnalysisConfig::for_mode(AnalysisMode::Quick))
        .expect("the analysis runs");
    let selected = report.decision.selected.as_deref().expect("a selection");
    let circuit = report
        .decision
        .selected_circuit
        .as_deref()
        .expect("the decision carries the circuit");
    let entry = report
        .ranked
        .iter()
        .find(|entry| entry.name == selected)
        .expect("the selection is in the ranking");
    assert_eq!(entry.circuit, circuit);
}

#[test]
fn the_reference_cannot_change_the_engines_answer() {
    // The strongest form of the rule: adding a comparison model must
    // leave the ranking, the decision and the abstention bit-identical. The
    // comparison is fitted outside the ranking precisely so this holds.
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50);
    let imported = import(&text);
    let plain = analyze(&imported, &AnalysisConfig::for_mode(AnalysisMode::Quick))
        .expect("the analysis runs");
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.reference_expression = Some("R0-p(R1,C1)-Wo1".to_string());
    let with_reference = analyze(&imported, &config).expect("the analysis runs");
    assert_eq!(plain.ranked, with_reference.ranked, "the ranking moved");
    assert_eq!(plain.decision.status, with_reference.decision.status);
    assert_eq!(plain.decision.selected, with_reference.decision.selected);
    assert_eq!(plain.decision.abstain, with_reference.decision.abstain);
    assert_eq!(
        plain.decision.reason, with_reference.decision.reason,
        "the decision reason moved"
    );
    assert_eq!(
        plain.decision.warnings, with_reference.decision.warnings,
        "the decision warnings moved"
    );
    // The only difference is the extra row the comparison adds.
    assert_eq!(
        with_reference.decision.hypotheses.len(),
        plain.decision.hypotheses.len() + 1
    );
}

#[test]
fn the_markdown_report_carries_the_hypothesis_table() {
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50);
    let imported = import(&text);
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.reference_expression = Some("R0-p(R1,C1)".to_string());
    let report = analyze(&imported, &config).expect("the analysis runs");
    let markdown = report.to_markdown();
    assert!(markdown.contains("## Hypotheses"), "{markdown}");
    assert!(markdown.contains("reference model"), "{markdown}");
    assert!(markdown.contains("max ΔZ"), "{markdown}");
}
