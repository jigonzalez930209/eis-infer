//! The synthetic-truth benchmark: truth reading, scoring and summaries.

use eis_core::{Band, Circuit};
use eis_pipeline::bench::{compare, read_truth, run_bank, score, score_bank, summarise, TruthRow};
use eis_pipeline::{AnalysisConfig, AnalysisMode};
use serde_json::json;
use std::path::PathBuf;

const BAND: Band = Band {
    low_hz: 1e-2,
    high_hz: 1e5,
};

fn row(expression: &str, parameters: &str) -> TruthRow {
    TruthRow {
        id: "case-00".to_string(),
        family: "case".to_string(),
        label: String::new(),
        expression: expression.to_string(),
        parameters: parameters.to_string(),
    }
}

fn report(selected: &str, entries: &[(&str, f64)], top5: &[&str]) -> serde_json::Value {
    json!({
        "decision": {"status": "valid", "selected_circuit": selected},
        "ranking": {
            "entries": entries.iter().map(|(circuit, delta)| json!({"circuit": circuit, "delta_aicc": delta})).collect::<Vec<_>>(),
            "raw_top5": {"models": top5.iter().map(|circuit| json!({"circuit": circuit})).collect::<Vec<_>>()},
        }
    })
}

#[test]
fn an_exact_hit_counts_in_every_metric() {
    let truth = row("R0-p(R1,CPE1)-W1", "[5, 100, 1e-4, 0.9, 30]");
    // A different spelling of the same topology is the same model.
    let stored = report(
        "R0-p(CPE1,R1)-W1",
        &[("R0-p(CPE1,R1)-W1", 0.0), ("R0-p(R1,CPE1)", 12.0)],
        &["R0-p(CPE1,R1)-W1"],
    );
    let scored = score(&truth, BAND, &stored, Some(1.5)).expect("scores");
    assert!(scored.answered && scored.top1 && scored.top1_identifiable);
    assert!(scored.top5 && scored.in_pool && scored.in_window);
    assert_eq!(scored.candidates, 2);
}

#[test]
fn the_in_band_form_is_identifiable_but_not_exact() {
    // Ws with τ = 1e-9 s is a resistor in the band: the zarc is its form.
    let truth = row("R0-p(R1,CPE1)-Ws1", "[5, 100, 1e-4, 0.9, 80, 1e-9]");
    let stored = report(
        "R0-p(R1,CPE1)",
        &[("R0-p(R1,CPE1)", 0.0), ("R0-p(R1,CPE1)-Ws1", 9.5)],
        &["R0-p(R1,CPE1)"],
    );
    let scored = score(&truth, BAND, &stored, None).expect("scores");
    assert!(!scored.top1 && scored.top1_identifiable);
    assert!(!scored.top5 && scored.top5_identifiable);
    assert!(scored.in_pool && !scored.in_window);
}

#[test]
fn an_abstention_is_unanswered() {
    let truth = row("R0-p(R1,C1)", "[5, 100, 1e-6]");
    let stored =
        json!({"decision": {"status": "rejected", "selected_circuit": null}, "ranking": {}});
    let scored = score(&truth, BAND, &stored, None).expect("scores");
    assert!(!scored.answered && !scored.top1 && !scored.in_pool);
}

#[test]
fn a_malformed_truth_is_an_error() {
    let stored = report("R0", &[], &[]);
    assert!(score(&row("R0-X1", "[1]"), BAND, &stored, None).is_err());
    assert!(score(&row("R0", "not json"), BAND, &stored, None).is_err());
}

#[test]
fn summaries_count_by_family_and_compare() {
    let truth = row("R0-p(R1,C1)", "[5, 100, 1e-6]");
    let hit = score(
        &truth,
        BAND,
        &report("R0-p(R1,C1)", &[("R0-p(R1,C1)", 0.0)], &["R0-p(R1,C1)"]),
        Some(2.0),
    )
    .expect("scores");
    let mut miss = score(
        &truth,
        BAND,
        &report("R0-C1", &[("R0-C1", 0.0)], &["R0-C1"]),
        Some(1.0),
    )
    .expect("scores");
    miss.family = "other".to_string();
    let summary = summarise(&[hit.clone(), miss]);
    assert_eq!(summary.spectra, 2);
    assert_eq!(summary.overall["top1"].hits, 1);
    assert_eq!(summary.by_family["case"]["top1"].hits, 1);
    assert_eq!(summary.by_family["other"]["top1"].hits, 0);
    assert!((summary.seconds_total - 3.0).abs() < 1e-12);
    let text = compare(&summarise(&[hit]), &summary);
    assert!(text.contains("top1") && text.contains("other"));
}

#[test]
fn a_small_bank_runs_and_scores_end_to_end() {
    let root = std::env::temp_dir().join(format!("eis-bench-{}", std::process::id()));
    let bank = root.join("bank");
    std::fs::create_dir_all(bank.join("spectra")).expect("creates the bank");
    let circuit: Circuit = "R0-p(R1,C1)".parse().expect("parses");
    let parameters = [10.0, 200.0, 1e-5];
    let mut csv = String::from("frequency_hz,z_re,z_im\n");
    for index in 0..41 {
        let frequency = 1e-2 * 10f64.powf(index as f64 / 5.0);
        let z = circuit.impedance(frequency, &parameters);
        csv.push_str(&format!("{frequency},{},{}\n", z.re, z.im));
    }
    std::fs::write(bank.join("spectra/debye-00.csv"), csv).expect("writes");
    std::fs::write(
        bank.join("truth.csv"),
        "id,family,expression,parameters,noise,seed,points\ndebye-00,debye,\"R0-p(R1,C1)\",\"[10.0,200.0,1e-5]\",0,0,41\n",
    )
    .expect("writes");
    let rows = read_truth(&bank).expect("reads the truth");
    assert_eq!(rows.len(), 1);
    let runs: PathBuf = root.join("runs");
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.run_uncertainty = false;
    assert_eq!(run_bank(&bank, &rows, &runs, &config).expect("runs"), 1);
    // A second call reuses the stored run.
    assert_eq!(run_bank(&bank, &rows, &runs, &config).expect("runs"), 0);
    let scored = score_bank(&bank, &rows, &runs).expect("scores");
    assert_eq!(scored.summary.spectra, 1);
    assert!(scored.rows[0].answered && scored.rows[0].in_pool);
    assert!(scored.rows[0].seconds.is_some());
    let _ = std::fs::remove_dir_all(root);
}

#[test]
fn stability_counts_seeds_that_agree() {
    use eis_pipeline::bench::stability::stability;
    use eis_pipeline::bench::BenchReport;
    let truth = row("R0-p(R1,C1)", "[5, 100, 1e-6]");
    let pick = |selected: &str| {
        score(
            &truth,
            BAND,
            &report(selected, &[(selected, 0.0)], &[selected]),
            None,
        )
        .expect("scores")
    };
    let bench = |rows: Vec<eis_pipeline::bench::Score>| BenchReport {
        bank: String::new(),
        runs: String::new(),
        summary: summarise(&rows),
        rows,
    };
    // Same spectrum id under three seeds: two agree on the truth (with
    // different spellings), one picks another model.
    let reports = [
        bench(vec![pick("R0-p(R1,C1)")]),
        bench(vec![pick("R0-p(C1,R1)")]),
        bench(vec![pick("R0-C1")]),
    ];
    let result = stability(&reports);
    assert_eq!((result.seeds, result.spectra, result.stable), (3, 1, 0));
    assert!((result.pairwise_agreement - 1.0 / 3.0).abs() < 1e-12);
    assert!((result.mean_top1 - 2.0 / 3.0).abs() < 1e-12);
    let result = stability(&reports[..2]);
    assert_eq!((result.stable, result.stable_correct), (1, 1));
}

#[test]
fn a_labelled_real_row_is_scored_without_parameters() {
    let labelled = TruthRow {
        id: "cell-01".to_string(),
        family: String::new(),
        label: "RC-RCPE".to_string(),
        expression: "R0-p(R1,C1)-p(R2,CPE2)".to_string(),
        parameters: String::new(),
    };
    assert_eq!(labelled.group(), "RC-RCPE");
    let stored = report(
        "R0-p(R1,C1)-p(R2,CPE2)",
        &[("R0-p(R1,C1)-p(R2,CPE2)", 0.0)],
        &["R0-p(R1,C1)-p(R2,CPE2)"],
    );
    let scored = score(&labelled, BAND, &stored, None).expect("scores");
    assert!(scored.top1 && scored.top1_identifiable);
    assert_eq!(scored.family, "RC-RCPE");
}

#[test]
fn an_unlabelled_row_counts_for_answered_only() {
    let unlabelled = TruthRow {
        id: "cell-02".to_string(),
        family: "real".to_string(),
        label: String::new(),
        expression: String::new(),
        parameters: String::new(),
    };
    let stored = report("R0-p(R1,C1)", &[("R0-p(R1,C1)", 0.0)], &["R0-p(R1,C1)"]);
    let scored = score(&unlabelled, BAND, &stored, None).expect("scores");
    assert!(!scored.labelled && scored.answered && !scored.top1);
    let labelled =
        score(&row("R0-p(R1,C1)", "[5, 100, 1e-6]"), BAND, &stored, None).expect("scores");
    let summary = summarise(&[scored, labelled]);
    assert_eq!(summary.overall["answered"].n, 2);
    assert_eq!(summary.overall["top1"].n, 1);
    assert_eq!(summary.overall["top1"].hits, 1);
}
