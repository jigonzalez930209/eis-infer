//! Integration tests of the the result contract result contract.

use eis_core::ingest::{ImportedSpectrum, IngestConfig};
use eis_core::Circuit;
use eis_pipeline::{
    analyze, write_artifacts, AnalysisConfig, AnalysisMode, ResultSchema, TypedError,
};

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
fn report_contract_separates_candidates_fits_ranking_and_decision() {
    let text = csv_from_circuit("R0-p(R1,CPE1)", &[10.0, 100.0, 1e-3, 0.85], (-2.0, 4.0), 48);
    let imported =
        ImportedSpectrum::from_csv_str(&text, "synthetic.csv", &IngestConfig::default()).unwrap();
    let config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    let report = analyze(&imported, &config).unwrap();
    let schema = report.schema();
    assert_eq!(schema.schema_version, "2.0.0");
    assert_eq!(schema.run_id, report.run_id);
    assert_eq!(schema.dataset_hash, report.input.source_hash);
    assert!(!schema.candidate.definitions.is_empty());
    assert!(!schema.fit.attempts.is_empty());
    assert!(!schema.fit.fitted.is_empty());
    assert_eq!(schema.ranking.entries.len(), report.ranked.len());
    assert!(schema.ranking.candidate_set_hash_raw.is_some());
    assert!(schema.ranking.candidate_set_hash_canonical.is_some());
    assert_ne!(
        schema.ranking.candidate_set_hash_raw,
        schema.ranking.candidate_set_hash_canonical
    );
    assert!(!schema.ranking.raw_top5.models.is_empty());
    assert!(schema.ranking.raw_top5.models.len() <= 5);
    assert!(schema.ranking.policy_top5.models.len() <= 5);
    assert_eq!(
        schema.ranking.raw_top5.models[0].name,
        schema.ranking.raw_aicc_winner.clone().unwrap()
    );
    if let Some(selected) = schema.ranking.post_parsimony_winner.clone() {
        assert_eq!(schema.ranking.policy_top5.models[0].circuit, selected);
    }
    let mut canonical = schema
        .ranking
        .raw_top5
        .models
        .iter()
        .map(|model| model.canonical.clone())
        .collect::<Vec<_>>();
    canonical.sort();
    canonical.dedup();
    assert_eq!(canonical.len(), schema.ranking.raw_top5.models.len());
    assert!(!schema.decision.status.is_empty());
    assert!(schema.decision.data_valid.is_some());
    assert!(schema.decision.effective_max_relative_rmse.is_some());
    let confidence = schema.confidence_set.as_ref().expect("confidence set");
    assert!(!confidence.calibrated);
    let decision = schema
        .model_set_decision
        .as_ref()
        .expect("model-set decision");
    assert!(!decision.calibrated);
    assert!(!decision.note.is_empty());
    assert!(schema.multistarts.available);
    assert!(!schema.multistarts.starts.is_empty());
    assert!(!schema.stability.available);
    assert!(!schema
        .migration
        .missing_fields
        .iter()
        .any(|field| field == "gradient_norm"));
    assert!(schema.fit.attempts[0].gradient_norm.is_some());
    assert!(schema.fit.attempts[0].step_norm.is_some());
    assert!(schema.fit.attempts[0].objective_delta.is_some());
    assert!(schema.fit.attempts[0].jacobian_rank.is_some());

    let first = schema.to_deterministic_json().unwrap();
    let second = schema.to_deterministic_json().unwrap();
    assert_eq!(first, second, "serialization must be deterministic");
    let parsed: ResultSchema = serde_json::from_str(&first).unwrap();
    assert_eq!(parsed, schema);
}

#[test]
fn raw_top5_is_aicc_order_before_the_parsimony_policy() {
    // A single CPE arc can win on AICc while the parsimony window promotes
    // the simpler RC arc. The raw view must still be the AICc order.
    let text = csv_from_circuit("R0-p(R1,CPE1)", &[10.0, 100.0, 2e-5, 0.85], (-2.0, 5.0), 48);
    let imported =
        ImportedSpectrum::from_csv_str(&text, "synthetic.csv", &IngestConfig::default()).unwrap();
    let config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    let report = analyze(&imported, &config).unwrap();
    let schema = report.schema();
    let raw = &schema.ranking.raw_top5.models;
    assert!(raw.len() >= 2, "expected at least two certified candidates");
    for pair in raw.windows(2) {
        let left = pair[0].aicc.expect("raw AICc");
        let right = pair[1].aicc.expect("raw AICc");
        assert!(
            left <= right,
            "raw Top-5 is not AICc-sorted: {left} > {right}"
        );
    }
    let winner = schema
        .ranking
        .raw_aicc_winner
        .clone()
        .expect("raw AICc winner");
    let best = raw
        .iter()
        .min_by(|left, right| {
            left.aicc
                .unwrap_or(f64::INFINITY)
                .total_cmp(&right.aicc.unwrap_or(f64::INFINITY))
        })
        .expect("raw model");
    assert_eq!(winner, best.name);
}

#[test]
fn the_report_is_written_next_to_the_legacy_report() {
    let text = csv_from_circuit("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50);
    let imported =
        ImportedSpectrum::from_csv_str(&text, "synthetic.csv", &IngestConfig::default()).unwrap();
    let config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    let report = analyze(&imported, &config).unwrap();
    let directory = std::env::temp_dir().join(format!("eis-report-{}", std::process::id()));
    let _ = std::fs::remove_dir_all(&directory);
    write_artifacts(&report, &imported.spectrum, &directory, &config).unwrap();
    let path = directory.join("report.json");
    assert!(path.exists(), "report.json missing");
    let loaded = ResultSchema::load_json(&path).unwrap();
    assert_eq!(loaded.schema_version, "2.0.0");
    assert_eq!(loaded.run_id, report.run_id);
    assert_eq!(loaded.fit.attempts.len(), report.fits.len());
    assert!(loaded.confidence_set.is_some());
    assert!(loaded.model_set_decision.is_some());
    let _ = std::fs::remove_dir_all(&directory);
}

#[test]
fn typed_error_golden_round_trips() {
    let golden = include_str!("golden/result_v2/typed_error.json");
    let parsed: TypedError = serde_json::from_str(golden).unwrap();
    assert_eq!(
        parsed.code,
        eis_pipeline::report::model::ErrorCode::ThresholdRejection
    );
    let rendered = serde_json::to_string_pretty(&parsed).unwrap();
    assert_eq!(rendered.trim(), golden.trim());
}
