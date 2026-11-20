//! Native `TopologyDependent` decision state.
//!
//! The state is emitted when the competitive set mixes locally identifiable
//! and non-identifiable models. A policy-only model has no raw fit and must
//! not trigger it.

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

fn chain(winner: &str) -> WinnerChain {
    WinnerChain {
        raw_objective: Some(winner.to_string()),
        raw_objective_circuit: Some(winner.to_string()),
        raw_aicc: Some(winner.to_string()),
        raw_aicc_circuit: Some(winner.to_string()),
        raw_aicc_value: Some(1.0),
        post_parsimony: Some(winner.to_string()),
        post_parsimony_circuit: Some(winner.to_string()),
        post_parsimony_value: Some(1.0),
        returned: Some(winner.to_string()),
        returned_circuit: Some(winner.to_string()),
    }
}

fn evidence(seed: u64, raw: Vec<RankedModel>, policy: Vec<RankedModel>) -> SeedEvidence {
    let winner = raw
        .first()
        .map(|model| model.circuit.clone())
        .unwrap_or_else(|| "R1-p(R2,C1)".to_string());
    let fingerprint =
        CandidateSetFingerprint::from_circuits(raw.iter().map(|model| model.circuit.as_str()));
    SeedEvidence {
        seed: Some(seed),
        raw_top5: topk(raw),
        policy_top5: topk(policy),
        winner_chain: chain(&winner),
        fingerprint,
        certified_top5: Vec::new(),
        approximate_basins: Some(1),
        prediction: Default::default(),
    }
}

fn mixed_seed(seed: u64, primary: bool, alternative: bool) -> SeedEvidence {
    let mut first = model("R1-p(R2,C1)", "s(R-p(C,R))", "R-p(R,C)", 1, 1, 100.0);
    first.identifiable = primary;
    let mut second = model("R3-p(R4,CPE2)", "s(R-p(CPE,R))", "R-p(R,C)", 2, 2, 104.0);
    second.identifiable = alternative;
    evidence(seed, vec![first, second], Vec::new())
}

fn state(aggregate: &AggregatedTop5) -> DecisionState {
    ModelSetDecision::from_aggregate(
        aggregate,
        None,
        None,
        true,
        true,
        DecisionCriteria::default(),
    )
    .state
}

#[test]
fn mixed_identifiability_emits_topology_dependent() {
    let aggregate = AggregatedTop5::from_evidence(
        "s",
        "d",
        &[mixed_seed(1, true, false), mixed_seed(2, true, false)],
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
    assert_eq!(decision.state, DecisionState::TopologyDependent);
    assert!(decision
        .reason_codes
        .contains(&"topology_dependent_identifiability".to_string()));
    assert_eq!(decision.primary_model.as_deref(), Some("R1-p(R2,C1)"));
    assert_eq!(
        serde_json::to_string(&DecisionState::TopologyDependent).unwrap(),
        "\"topology_dependent\""
    );
}

#[test]
fn uniform_identifiability_keeps_the_consensus_state() {
    let all_identifiable = AggregatedTop5::from_evidence(
        "s",
        "d",
        &[mixed_seed(1, true, true), mixed_seed(2, true, true)],
        5,
    );
    assert_eq!(state(&all_identifiable), DecisionState::StableSelection);

    let none_identifiable = AggregatedTop5::from_evidence(
        "s",
        "d",
        &[mixed_seed(1, false, false), mixed_seed(2, false, false)],
        5,
    );
    assert_eq!(
        state(&none_identifiable),
        DecisionState::ParametersNotIdentifiable
    );
}

#[test]
fn policy_only_models_do_not_trigger_topology_dependence() {
    let mut first = mixed_seed(1, true, true);
    let mut policy_only = model("R5-p(R6,CPE3)", "s(R-p(CPE,R))", "R-p(R,C)", 2, 1, 104.0);
    policy_only.identifiable = false;
    first.policy_top5 = topk(vec![policy_only]);
    let aggregate = AggregatedTop5::from_evidence("s", "d", &[first, mixed_seed(2, true, true)], 5);
    assert_eq!(state(&aggregate), DecisionState::StableSelection);
}

fn seed_with_gap(seed: u64, gap: f64) -> SeedEvidence {
    let first = model("R1-p(R2,C1)", "s(R-p(C,R))", "R-p(R,C)", 1, 1, 100.0);
    let mut second = model(
        "R3-p(R4,CPE2)",
        "s(R-p(CPE,R))",
        "R-p(R,C)",
        2,
        2,
        100.0 + gap,
    );
    second.identifiable = false;
    evidence(seed, vec![first, second], Vec::new())
}

#[test]
fn models_outside_the_aicc_support_window_do_not_trigger_topology_dependence() {
    let unsupported = AggregatedTop5::from_evidence(
        "s",
        "d",
        &[seed_with_gap(1, 12.0), seed_with_gap(2, 12.0)],
        5,
    );
    assert_eq!(state(&unsupported), DecisionState::StableSelection);

    let supported =
        AggregatedTop5::from_evidence("s", "d", &[seed_with_gap(1, 4.0), seed_with_gap(2, 4.0)], 5);
    assert_eq!(state(&supported), DecisionState::TopologyDependent);

    let whole_top5 = DecisionCriteria {
        topology_support_window: None,
        ..DecisionCriteria::default()
    };
    let decision =
        ModelSetDecision::from_aggregate(&unsupported, None, None, true, true, whole_top5);
    assert_eq!(decision.state, DecisionState::TopologyDependent);
}

fn boundary_seed(seed: u64, alternative_aicc: f64, boundary: bool) -> SeedEvidence {
    let first = model("R1-p(R2,C1)", "s(R-p(C,R))", "R-p(R,C)", 1, 1, 100.0);
    let mut second = model(
        "R3-p(R4,CPE2)",
        "s(R-p(CPE,R))",
        "R-p(R,C)",
        2,
        2,
        alternative_aicc,
    );
    second.identifiable = false;
    second.boundary_only = boundary;
    evidence(seed, vec![first, second], Vec::new())
}

#[test]
fn a_worse_boundary_solution_does_not_compete_with_an_identifiable_primary() {
    // The alternative is undetermined only on its box bounds (its CPE at
    // n = 1 is the primary's capacitor) and fits worse: no other
    // explanation of the data.
    let aggregate = AggregatedTop5::from_evidence(
        "s",
        "d",
        &[boundary_seed(1, 102.5, true), boundary_seed(2, 102.5, true)],
        5,
    );
    assert_ne!(state(&aggregate), DecisionState::TopologyDependent);
}

#[test]
fn an_interior_undetermined_alternative_still_competes() {
    let aggregate = AggregatedTop5::from_evidence(
        "s",
        "d",
        &[
            boundary_seed(1, 102.5, false),
            boundary_seed(2, 102.5, false),
        ],
        5,
    );
    assert_eq!(state(&aggregate), DecisionState::TopologyDependent);
}

#[test]
fn a_boundary_solution_in_one_seed_only_still_competes() {
    let aggregate = AggregatedTop5::from_evidence(
        "s",
        "d",
        &[
            boundary_seed(1, 102.5, true),
            boundary_seed(2, 102.5, false),
        ],
        5,
    );
    assert_eq!(state(&aggregate), DecisionState::TopologyDependent);
}
