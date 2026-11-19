//! Integration tests of the end-to-end analysis pipeline.

use eis_core::ingest::{ImportedSpectrum, IngestConfig};
use eis_core::{Circuit, ElementKind};
use eis_fit::decision::DecisionStatus;
use eis_fit::drt::{drt, DrtConfig};
use eis_pipeline::{
    analyze, generate_candidates, AnalysisConfig, AnalysisMode, CandidateOptions, SpectrumSource,
};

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

fn import(text: &str) -> ImportedSpectrum {
    ImportedSpectrum::from_csv_str(text, "synthetic.csv", &IngestConfig::default()).unwrap()
}

#[test]
fn diagnose_mode_runs_without_fitting() {
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50);
    let imported = import(&text);
    let config = AnalysisConfig::for_mode(AnalysisMode::Diagnose);
    let report = analyze(&imported, &config).unwrap();
    assert!(report.ranked.is_empty());
    assert!(report.decision.abstain);
    assert!(report.quality.usable_for_fitting);
    assert_eq!(report.lin_kk.status, "pass");
    assert_eq!(report.drt.peaks.len(), 1);
    assert_eq!(report.manifest.run_id.len(), 16);
    assert_eq!(report.manifest.parser, "eis-ingest-v2");
}

#[test]
fn blocking_spectrum_recovers_the_series_capacitor() {
    // A series (blocking) capacitor has no DRT peak and its low-frequency
    // phase is steeply capacitive. The candidate generator must include the
    // blocking electrode (the D4.2 LOLO harness found the gap).
    let text = csv_from_circuit("R0-C1", &[5.0, 1e-3], (-1.0, 6.0), 41);
    let imported = import(&text);
    let config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    let report = analyze(&imported, &config).unwrap();
    assert!(!report.decision.abstain, "{:?}", report.decision.reason);
    let selected = report
        .decision
        .selected
        .as_deref()
        .expect("a candidate should be selected");
    // Gate D2.3 may adopt the parsimonious sibling (the CPE collapses to an
    // ideal C on this spectrum, and the engine may reorder the series pair);
    // the selected circuit is the series 1R+1C family.
    let selected_entry = report
        .ranked
        .iter()
        .find(|entry| entry.name == selected)
        .expect("the selected entry is ranked");
    let kinds = selected_entry
        .circuit
        .parse::<Circuit>()
        .expect("the selected circuit parses")
        .elements()
        .iter()
        .map(|element| element.kind)
        .collect::<Vec<_>>();
    assert_eq!(
        kinds.iter().filter(|kind| **kind == ElementKind::R).count(),
        1,
        "{}",
        selected_entry.circuit
    );
    assert_eq!(
        kinds
            .iter()
            .filter(|kind| **kind == ElementKind::C || **kind == ElementKind::Cpe)
            .count(),
        1,
        "{}",
        selected_entry.circuit
    );
    let fit = report
        .fits
        .iter()
        .find(|fit| fit.circuit == "R0-C1")
        .expect("blocking fit");
    assert!(fit.relative_rmse < 1e-3, "rmse={}", fit.relative_rmse);
}

#[test]
fn quick_mode_recovers_the_generating_circuit() {
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50);
    let imported = import(&text);
    let config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    let report = analyze(&imported, &config).unwrap();
    let selected = report
        .decision
        .selected
        .as_deref()
        .expect("a candidate should be selected");
    let selected_entry = report
        .ranked
        .iter()
        .find(|entry| entry.name == selected)
        .expect("the selected entry is ranked");
    // Gate D2.3 may collapse the zarc CPE to the ideal-C arc ("zarc-pruned");
    // the selected circuit is the generating 2R+1C family in both cases.
    let kinds = selected_entry
        .circuit
        .parse::<Circuit>()
        .expect("the selected circuit parses")
        .elements()
        .iter()
        .map(|element| element.kind)
        .collect::<Vec<_>>();
    assert_eq!(
        kinds.iter().filter(|kind| **kind == ElementKind::R).count(),
        2,
        "{}",
        selected_entry.circuit
    );
    assert_eq!(
        kinds
            .iter()
            .filter(|kind| **kind == ElementKind::C || **kind == ElementKind::Cpe)
            .count(),
        1,
        "{}",
        selected_entry.circuit
    );
    assert!(
        selected_entry.relative_rmse < 1e-4,
        "rmse={}",
        selected_entry.relative_rmse
    );
    let fit = report
        .fits
        .iter()
        .find(|fit| fit.circuit == "R0-p(R1,C1)")
        .unwrap();
    let r1 = fit
        .parameters
        .iter()
        .find(|parameter| parameter.name == "R1")
        .unwrap();
    assert!((r1.value - 200.0).abs() / 200.0 < 0.05);
}

#[test]
fn report_round_trips_and_renders_markdown() {
    let text = csv_from_circuit("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-3, 0.8], (-2.0, 5.0), 40);
    let imported = import(&text);
    let config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    let report = analyze(&imported, &config).unwrap();
    let json_path = std::env::temp_dir().join("eis-pipeline-report.json");
    report.save_json(&json_path).unwrap();
    let back = std::fs::read_to_string(&json_path).unwrap();
    let parsed: eis_pipeline::AnalysisReport = serde_json::from_str(&back).unwrap();
    // the legacy report deliberately omits the large per-start diagnostics; the persisted
    // decision surface must still round-trip exactly. The the result contract carries
    // the diagnostics and is tested in `tests/report.rs`.
    assert_eq!(report.decision, parsed.decision);
    assert_eq!(report.ranked, parsed.ranked);
    assert!(report.fit_diagnostics.len() > parsed.fit_diagnostics.len());
    assert!(
        eis_pipeline::max_deviation(&report, &parsed) <= 1e-12,
        "persisted the legacy report drifted"
    );
    let markdown = report.to_markdown();
    assert!(markdown.contains("# EIS analysis report"));
    assert!(markdown.contains(&report.run_id));
    let _ = std::fs::remove_file(json_path);
}

#[test]
fn full_mode_produces_an_uncertainty_report() {
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 40);
    let imported = import(&text);
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Full);
    config.fitting.multistarts = 4;
    config.uncertainty = eis_fit::uncertainty::UncertaintyConfig {
        bootstrap_samples: 8,
        profile_points: 7,
        sensitivities: false,
        stability_seeds: 0,
        seed: 5,
        ..Default::default()
    };
    let report = analyze(&imported, &config).unwrap();
    let uncertainty = report.uncertainty.clone().expect("uncertainty report");
    assert!(uncertainty.bootstrap.is_some());
    assert!(!uncertainty.profiles.is_empty());
    assert!(report.to_markdown().contains("## Uncertainty"));
    // Gate D3.2 wiring: the decision always carries the evidence-band and
    // directive fields, and a directive message lands in the actions.
    let decision = serde_json::to_value(&report.decision).unwrap();
    assert!(decision.get("evidence_band").is_some());
    assert!(decision.get("frequency_directive").is_some());
    if let Some(directive) = &report.decision.frequency_directive {
        assert!(report
            .decision
            .recommended_actions
            .iter()
            .any(|action| action == &directive.message));
    }
}

#[test]
fn metadata_sidecar_is_loaded_and_reported() {
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 40);
    let directory = std::env::temp_dir();
    let csv_path = directory.join("eis-pipeline-sidecar.csv");
    std::fs::write(&csv_path, &text).unwrap();
    let metadata_path = directory.join("eis-pipeline-sidecar-metadata.json");
    std::fs::write(
        &metadata_path,
        r#"{"experiment_id":"E-1","sample_id":"S-1","laboratory_id":"LAB-1"}"#,
    )
    .unwrap();
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Diagnose);
    config.metadata_path = Some(metadata_path.clone());
    let report = eis_pipeline::analyze_path(&csv_path, &config).unwrap();
    assert_eq!(report.metadata.experiment_id.as_deref(), Some("E-1"));
    assert!(report.to_markdown().contains("E-1"));
    let _ = std::fs::remove_file(csv_path);
    let _ = std::fs::remove_file(metadata_path);
}

#[test]
fn structural_search_adds_topologies() {
    let text = csv_from_circuit(
        "R0-p(R1,CPE1)-p(R2,CPE2)-W1",
        &[5.0, 50.0, 1e-3, 0.8, 20.0, 1e-4, 0.9, 10.0],
        (-3.0, 4.0),
        60,
    );
    let imported = import(&text);
    let spectrum = imported.spectrum.clone();
    let drt = eis_fit::drt::drt(&spectrum, &eis_fit::drt::DrtConfig::default()).unwrap();
    let options = eis_pipeline::CandidateOptions {
        top_k: 0,
        max_candidates: 64,
        structural_search: true,
        max_elements: 10,
        disabled_sources: Vec::new(),
        extended_diffusion: false,
        ideal_two_arc: false,
        ideal_variants: true,
    };
    let with = eis_pipeline::generate_candidates(&spectrum, &drt, None, &options);
    let without = eis_pipeline::generate_candidates(
        &spectrum,
        &drt,
        None,
        &eis_pipeline::CandidateOptions {
            structural_search: false,
            ..options
        },
    );
    assert!(with.len() >= without.len());
    assert!(with.iter().any(|candidate| candidate
        .sources
        .iter()
        .any(|source| source == "structural")));
    assert!(with
        .iter()
        .any(|candidate| candidate.circuit.code == "R0-p(R1,CPE1)-p(R2,CPE2)-W1"));
}

#[test]
fn directory_connector_yields_new_files_once() {
    let directory = std::env::temp_dir().join("eis-pipeline-connector");
    let _ = std::fs::remove_dir_all(&directory);
    std::fs::create_dir_all(&directory).unwrap();
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 40);
    std::fs::write(directory.join("a.csv"), &text).unwrap();
    std::fs::write(directory.join("b.csv"), &text).unwrap();
    let mut source = eis_pipeline::DirectorySource::new(
        &directory,
        &["csv"],
        eis_core::ingest::IngestConfig::default(),
    );
    assert_eq!(source.scan().unwrap(), 2);
    assert_eq!(source.scan().unwrap(), 0);
    let first = source.next_spectrum().unwrap().unwrap();
    assert_eq!(first.provenance.file_name, "a.csv");
    let second = source.next_spectrum().unwrap().unwrap();
    assert_eq!(second.provenance.file_name, "b.csv");
    assert!(source.next_spectrum().is_none());
    std::fs::write(directory.join("c.csv"), &text).unwrap();
    assert_eq!(source.scan().unwrap(), 1);
    let _ = std::fs::remove_dir_all(directory);
}

#[test]
fn real_format_fixture_is_analyzed() {
    let text = "EC-Lab ASCII FILE\nNb header lines : 2\n\n\
                freq/Hz\tRe(Z)/Ohm\t-Im(Z)/Ohm\n\
                10000\t10.0\t0.5\n5000\t10.4\t0.9\n2500\t11.5\t1.7\n\
                1000\t14.2\t2.6\n500\t18.5\t3.1\n250\t24.0\t2.8\n\
                100\t30.1\t1.6\n50\t34.0\t0.7\n25\t35.8\t0.3\n10\t36.5\t0.1\n";
    let imported = import(text);
    assert_eq!(imported.spectrum.points.len(), 10);
    assert!(imported.spectrum.points[0].z_im < 0.0);
    let config = AnalysisConfig::for_mode(AnalysisMode::Diagnose);
    let report = analyze(&imported, &config).unwrap();
    assert!(report.quality.usable_for_fitting);
    assert!(report.drt.polarization_resistance_ohm > 0.0);
}

#[test]
fn unusable_quality_forces_rejection() {
    // A sub-decade window is below the fitting usability threshold even when
    // the ranking itself finds a good candidate.
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (0.0, 0.8), 30);
    let imported = import(&text);
    let config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    let report = analyze(&imported, &config).unwrap();
    assert!(!report.quality.usable_for_fitting);
    assert_eq!(report.decision.status, DecisionStatus::Rejected);
    assert!(report.decision.abstain);
    assert!(report
        .decision
        .reason
        .as_deref()
        .unwrap_or_default()
        .contains("quality control"));
    assert!(!report.decision.recommended_actions.is_empty());
}

#[test]
fn markdown_warnings_are_not_duplicated() {
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (0.0, 0.8), 30);
    let imported = import(&text);
    let config = AnalysisConfig::for_mode(AnalysisMode::Diagnose);
    let report = analyze(&imported, &config).unwrap();
    let warning = report
        .quality
        .warnings
        .iter()
        .find(|warning| warning.starts_with("Narrow frequency window"))
        .expect("the narrow window warning");
    assert!(
        report.warnings.contains(warning),
        "the pipeline aggregates QC warnings"
    );
    let markdown = report.to_markdown();
    // The researcher-hint section may quote the warning; the Warnings section
    // itself must list it exactly once.
    let warnings_section = markdown
        .split("## Warnings")
        .nth(1)
        .expect("the Warnings section");
    assert_eq!(
        warnings_section.matches(warning.as_str()).count(),
        1,
        "warnings must appear once in the Markdown Warnings section"
    );
}

#[test]
fn parallel_first_spectrum_proposes_r0_free_zarcs() {
    let text = csv_from_circuit(
        "p(R1,CPE1)-p(R2,CPE2)",
        &[80.0, 1e-4, 0.9, 30.0, 1e-3, 0.8],
        (-2.0, 5.0),
        40,
    );
    let imported = import(&text);
    let drt = drt(&imported.spectrum, &DrtConfig::default()).unwrap();
    let candidates = generate_candidates(
        &imported.spectrum,
        &drt,
        None,
        &CandidateOptions {
            top_k: 0,
            max_candidates: 4,
            structural_search: false,
            max_elements: 10,
            disabled_sources: Vec::new(),
            extended_diffusion: false,
            ideal_two_arc: false,
            ideal_variants: true,
        },
    );
    assert!(
        candidates
            .iter()
            .any(|candidate| candidate.circuit.code == "p(R1,CPE1)-p(R2,CPE2)"),
        "{:?}",
        candidates
            .iter()
            .map(|candidate| candidate.circuit.code.clone())
            .collect::<Vec<_>>()
    );
}
