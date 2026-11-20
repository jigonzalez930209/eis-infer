//! Absolute-fit and certification gates of the `LibraryInsufficient` state.

use eis_pipeline::report::model::analysis::{
    AggregatedTop5, CandidateSetFingerprint, DecisionCriteria, DecisionState, ModelSetDecision,
    SeedEvidence, WinnerChain,
};
use eis_pipeline::report::model::{RankedModel, TopKModels};

fn model(
    circuit: &str,
    canonical: &str,
    class: &str,
    rank: usize,
    rank_policy: usize,
    aicc: f64,
) -> RankedModel {
    RankedModel {
        rank_raw: rank,
        rank_policy,
        name: circuit.to_string(),
        circuit: circuit.to_string(),
        canonical: canonical.to_string(),
        class: class.to_string(),
        sources: vec!["heuristic".to_string()],
        parameters: 2,
        rss: Some(1.0e-4),
        relative_rmse: Some(1.0e-2),
        aic: Some(aicc - 1.0),
        aicc: Some(aicc),
        bic: Some(aicc + 1.0),
        delta_aicc: Some(0.0),
        weight: Some(0.5),
        certified: true,
        identifiable: true,
        boundary_only: false,
        worst_relative_error: None,
        discarded: None,
        diffusion_elements: 0,
        inductance_elements: 0,
        cpe_elements: usize::from(circuit.contains("CPE")),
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

fn chain(aicc_winner: &str, policy_winner: &str, returned: &str) -> WinnerChain {
    WinnerChain {
        raw_objective: Some(aicc_winner.to_string()),
        raw_objective_circuit: Some(aicc_winner.to_string()),
        raw_aicc: Some(aicc_winner.to_string()),
        raw_aicc_circuit: Some(aicc_winner.to_string()),
        raw_aicc_value: Some(1.0),
        post_parsimony: Some(policy_winner.to_string()),
        post_parsimony_circuit: Some(policy_winner.to_string()),
        post_parsimony_value: Some(1.0),
        returned: Some(returned.to_string()),
        returned_circuit: Some(returned.to_string()),
    }
}

fn evidence(seed: u64, raw: Vec<RankedModel>, policy: Vec<RankedModel>) -> SeedEvidence {
    let fingerprint =
        CandidateSetFingerprint::from_circuits(raw.iter().map(|model| model.circuit.as_str()));
    SeedEvidence {
        seed: Some(seed),
        raw_top5: topk(raw),
        policy_top5: topk(policy),
        winner_chain: chain("R1-p(R2,C1)", "R1-p(R2,C1)", "R1-p(R2,C1)"),
        fingerprint,
        certified_top5: Vec::new(),
        approximate_basins: Some(1),
        prediction: Default::default(),
    }
}

#[test]
fn library_insufficient_gate_fires_on_best_of_bad_models() {
    let mut bad = model("R1-p(R2,C1)", "r1_p_r2_c1", "rc", 1, 1, 100.0);
    bad.relative_rmse = Some(0.5);
    let aggregate = AggregatedTop5::from_evidence(
        "spectrum",
        "hash",
        &[evidence(1, vec![bad.clone()], vec![bad])],
        5,
    );
    assert_eq!(aggregate.models[0].best_fit_relative_rmse, Some(0.5));
    let decision = ModelSetDecision::from_aggregate(
        &aggregate,
        None,
        None,
        true,
        true,
        DecisionCriteria::default(),
    );
    assert_eq!(decision.state, DecisionState::LibraryInsufficient);
    assert!(decision
        .reason_codes
        .contains(&"best_fit_above_absolute_limit".to_string()));
}

#[test]
fn library_insufficient_gate_fires_without_a_certified_candidate() {
    let mut uncertified = model("R1-p(R2,C1)", "r1_p_r2_c1", "rc", 1, 1, 100.0);
    uncertified.certified = false;
    let aggregate = AggregatedTop5::from_evidence(
        "spectrum",
        "hash",
        &[evidence(1, vec![uncertified.clone()], vec![uncertified])],
        5,
    );
    let decision = ModelSetDecision::from_aggregate(
        &aggregate,
        None,
        None,
        true,
        true,
        DecisionCriteria::default(),
    );
    assert_eq!(decision.state, DecisionState::LibraryInsufficient);
    assert!(decision
        .reason_codes
        .contains(&"no_certified_candidate".to_string()));
}

#[test]
fn library_gate_does_not_fire_without_fit_rmse() {
    let mut old = model("R1-p(R2,C1)", "r1_p_r2_c1", "rc", 1, 1, 100.0);
    old.relative_rmse = None;
    let aggregate = AggregatedTop5::from_evidence(
        "spectrum",
        "hash",
        &[evidence(1, vec![old.clone()], vec![old])],
        5,
    );
    let decision = ModelSetDecision::from_aggregate(
        &aggregate,
        None,
        None,
        true,
        true,
        DecisionCriteria::default(),
    );
    assert_ne!(decision.state, DecisionState::LibraryInsufficient);
}
