//! Held-out prediction aggregation and the stability–prediction–complexity
//! Pareto frontier of the native Top-5 aggregate.

use eis_pipeline::report::model::analysis::{
    AggregatedTop5, CandidateSetFingerprint, PredictionMetrics, PredictionSample, SeedEvidence,
    WinnerChain,
};
use eis_pipeline::report::model::{RankedModel, TopKModels};

fn model(circuit: &str, canonical: &str, rank: usize, parameters: usize) -> RankedModel {
    RankedModel {
        rank_raw: rank,
        rank_policy: rank,
        name: circuit.to_string(),
        circuit: circuit.to_string(),
        canonical: canonical.to_string(),
        class: canonical.to_string(),
        sources: vec!["heuristic".to_string()],
        parameters,
        rss: Some(1.0e-4),
        relative_rmse: Some(1.0e-2),
        aic: Some(1.0),
        aicc: Some(2.0),
        bic: Some(3.0),
        delta_aicc: Some(0.0),
        weight: Some(0.5),
        certified: true,
        identifiable: true,
        boundary_only: false,
        worst_relative_error: None,
        discarded: None,
        diffusion_elements: 0,
        inductance_elements: 0,
        cpe_elements: 0,
        policy_reason: "raw_order".to_string(),
    }
}

fn topk(models: Vec<RankedModel>) -> TopKModels {
    TopKModels {
        k: 5,
        truncated: models.len() < 5,
        models,
    }
}

fn metrics(relative_rmse: f64) -> PredictionMetrics {
    let observed = vec![
        PredictionSample {
            frequency_hz: 1.0,
            real_ohm: 10.0,
            imag_ohm: -1.0,
        },
        PredictionSample {
            frequency_hz: 10.0,
            real_ohm: 5.0,
            imag_ohm: -0.5,
        },
    ];
    let predicted = observed
        .iter()
        .map(|point| PredictionSample {
            frequency_hz: point.frequency_hz,
            real_ohm: point.real_ohm * (1.0 + relative_rmse),
            imag_ohm: point.imag_ohm * (1.0 + relative_rmse),
        })
        .collect::<Vec<_>>();
    PredictionMetrics::from_samples(&observed, &predicted).expect("metrics")
}

fn evidence(seed: u64, raw: Vec<RankedModel>, prediction: &[(&str, f64)]) -> SeedEvidence {
    let fingerprint =
        CandidateSetFingerprint::from_circuits(raw.iter().map(|model| model.circuit.as_str()));
    SeedEvidence {
        seed: Some(seed),
        raw_top5: topk(raw),
        policy_top5: TopKModels::default(),
        winner_chain: WinnerChain {
            raw_objective: None,
            raw_objective_circuit: None,
            raw_aicc: None,
            raw_aicc_circuit: None,
            raw_aicc_value: None,
            post_parsimony: None,
            post_parsimony_circuit: None,
            post_parsimony_value: None,
            returned: None,
            returned_circuit: None,
        },
        fingerprint,
        certified_top5: Vec::new(),
        approximate_basins: Some(1),
        prediction: prediction
            .iter()
            .map(|(canonical, value)| (canonical.to_string(), metrics(*value)))
            .collect(),
    }
}

/// Two seeds where `A` and `B` are always present, `C` only in the first and
/// `D` only in the second (and without held-out metrics).
fn campaign() -> Vec<SeedEvidence> {
    vec![
        evidence(
            1,
            vec![
                model("R1-p(R2,C1)", "s(R-p(R,C))", 1, 4),
                model("R1-p(R2,CPE1)", "s(R-p(R,CPE))", 2, 6),
                model("R1-p(R2,W1)", "s(R-p(R,W))", 3, 4),
            ],
            &[
                ("s(R-p(R,C))", 0.05),
                ("s(R-p(R,CPE))", 0.02),
                ("s(R-p(R,W))", 0.08),
            ],
        ),
        evidence(
            2,
            vec![
                model("R1-p(R2,C2)", "s(R-p(R,C))", 1, 4),
                model("R1-p(R2,CPE2)", "s(R-p(R,CPE))", 2, 6),
                model("R1-p(R2,W2)", "s(R-p(R,W-W))", 3, 4),
            ],
            &[("s(R-p(R,C))", 0.05), ("s(R-p(R,CPE))", 0.02)],
        ),
    ]
}

#[test]
fn aggregate_merges_held_out_metrics_and_summarizes_spread() {
    let aggregate = AggregatedTop5::from_evidence("spectrum", "dataset", &campaign(), 5);
    let a = aggregate
        .models
        .iter()
        .find(|model| model.canonical == "s(R-p(R,C))")
        .expect("A model");
    assert_eq!(a.prediction_runs, 2);
    assert!((a.mean_prediction_rmse.unwrap() - 0.05).abs() < 0.01);
    assert!(a.best_prediction_rmse.unwrap() <= a.worst_prediction_rmse.unwrap());

    let c = aggregate
        .models
        .iter()
        .find(|model| model.canonical == "s(R-p(R,W))")
        .expect("C model");
    assert_eq!(c.prediction_runs, 1);
    assert!((c.mean_prediction_rmse.unwrap() - 0.08).abs() < 0.01);

    let summary = &aggregate.prediction;
    assert_eq!(summary.runs, 2);
    assert_eq!(summary.models, 3);
    assert!(summary.best_mean_relative_rmse.unwrap() < summary.worst_mean_relative_rmse.unwrap());
    assert!(summary.median_mean_relative_rmse.is_some());
    let expected_spread =
        summary.worst_mean_relative_rmse.unwrap() - summary.best_mean_relative_rmse.unwrap();
    assert!((summary.spread.unwrap() - expected_spread).abs() < 1e-12);
}

#[test]
fn pareto_front_keeps_trade_offs_and_drops_dominated_models() {
    let aggregate = AggregatedTop5::from_evidence("spectrum", "dataset", &campaign(), 5);
    // A (simple, accurate enough) and B (accurate but complex) trade off; the
    // half-frequency C is dominated by A and D has no held-out metric.
    assert_eq!(
        aggregate.pareto_front,
        vec!["s(R-p(R,C))".to_string(), "s(R-p(R,CPE))".to_string()]
    );
}

#[test]
fn no_split_leaves_the_prediction_block_empty() {
    let evidence = evidence(1, vec![model("R1-p(R2,C1)", "s(R-p(R,C))", 1, 4)], &[]);
    let aggregate = AggregatedTop5::from_evidence("spectrum", "dataset", &[evidence], 5);
    assert_eq!(aggregate.prediction.runs, 0);
    assert_eq!(aggregate.prediction.models, 0);
    assert!(aggregate.prediction.best_mean_relative_rmse.is_none());
    assert!(aggregate.pareto_front.is_empty());
}

#[test]
fn prediction_aggregation_is_independent_of_input_order() {
    let forward = AggregatedTop5::from_evidence("spectrum", "dataset", &campaign(), 5);
    let mut reversed = campaign();
    reversed.reverse();
    let backward = AggregatedTop5::from_evidence("spectrum", "dataset", &reversed, 5);
    assert_eq!(forward, backward);
}
