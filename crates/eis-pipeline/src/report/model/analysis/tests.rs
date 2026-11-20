//! Unit tests of the held-out metric join used by the seed aggregate.

use super::prediction_by_canonical;
use crate::report::model::analysis::{PredictionMetrics, PredictionSample};
use crate::report::model::{RankedModel, TopKModels};
use crate::report::{ModelPredictionMetrics, SplitEvidence};
use eis_core::split::{FrequencySplitPlan, SplitScheme};

fn model(name: &str, canonical: &str) -> RankedModel {
    RankedModel {
        rank_raw: 1,
        rank_policy: 1,
        name: name.to_string(),
        circuit: name.to_string(),
        canonical: canonical.to_string(),
        class: canonical.to_string(),
        sources: vec!["heuristic".to_string()],
        parameters: 2,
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

fn split(rows: Vec<ModelPredictionMetrics>) -> SplitEvidence {
    SplitEvidence {
        plan: FrequencySplitPlan::new(10, SplitScheme::Interleaved, 0.2).expect("plan"),
        train_points: 8,
        test_points: 2,
        strict_train_only: true,
        test_evaluated: true,
        test_relative_rmse: None,
        top5_prediction: None,
        support_prediction: None,
        prediction: None,
        top5_metrics: rows,
        test_relative_residuals: Vec::new(),
        top5_best_relative_rmse: None,
        top5_median_relative_rmse: None,
        top5_worst_relative_rmse: None,
        top1_advantage: None,
        train_sufficiency: None,
        qc_scope: "full_measurement".to_string(),
        modeling_scope: "train_only".to_string(),
    }
}

fn topk(models: Vec<RankedModel>) -> TopKModels {
    TopKModels {
        k: 5,
        truncated: models.len() < 5,
        models,
    }
}

#[test]
fn stored_canonical_wins_over_the_candidate_name() {
    let raw = topk(vec![model("cand-a", "s(R-p(R,C))")]);
    let evidence = split(vec![ModelPredictionMetrics {
        model: "renamed-candidate".to_string(),
        canonical: Some("s(R-p(R,C))".to_string()),
        metrics: metrics(0.01),
    }]);
    let joined = prediction_by_canonical(&raw, &TopKModels::default(), Some(&evidence));
    assert_eq!(joined.len(), 1);
    assert!((joined["s(R-p(R,C))"].relative_rmse - metrics(0.01).relative_rmse).abs() < 1e-12);
}

#[test]
fn missing_canonical_falls_back_to_the_stored_model_name() {
    let raw = topk(vec![model("cand-a", "s(R-p(R,C))")]);
    let evidence = split(vec![ModelPredictionMetrics {
        model: "cand-a".to_string(),
        canonical: None,
        metrics: metrics(0.02),
    }]);
    let joined = prediction_by_canonical(&raw, &TopKModels::default(), Some(&evidence));
    assert!(joined.contains_key("s(R-p(R,C))"));
}

#[test]
fn unresolvable_rows_are_dropped_instead_of_guessed() {
    let raw = topk(vec![model("cand-a", "s(R-p(R,C))")]);
    let evidence = split(vec![ModelPredictionMetrics {
        model: "ghost".to_string(),
        canonical: None,
        metrics: metrics(0.03),
    }]);
    let joined = prediction_by_canonical(&raw, &TopKModels::default(), Some(&evidence));
    assert!(joined.is_empty());
}

#[test]
fn no_split_yields_no_metrics() {
    let raw = topk(vec![model("cand-a", "s(R-p(R,C))")]);
    let joined = prediction_by_canonical(&raw, &TopKModels::default(), None);
    assert!(joined.is_empty());
}
