//! Descriptive confidence set over reconstructed rankings.

use eis_pipeline::report::model::analysis::{
    AggregatedTop5, ConfidenceCriteria, ConfidenceSet, SeedEvidence, WinnerChain,
};
use eis_pipeline::report::model::{RankedModel, RankingEntry, RankingResult, TopKModels};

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

fn evidence(
    seed: u64,
    raw: Vec<RankedModel>,
    policy: Vec<RankedModel>,
    winner_chain: WinnerChain,
) -> SeedEvidence {
    let fingerprint = eis_pipeline::report::model::analysis::CandidateSetFingerprint::from_circuits(
        raw.iter().map(|model| model.circuit.as_str()),
    );
    SeedEvidence {
        seed: Some(seed),
        raw_top5: topk(raw),
        policy_top5: topk(policy),
        winner_chain,
        fingerprint,
        certified_top5: Vec::new(),
        approximate_basins: Some(1),
        prediction: Default::default(),
    }
}

fn entry(rank: usize, name: &str, circuit: &str, discarded: Option<&str>) -> RankingEntry {
    RankingEntry {
        rank,
        name: name.to_string(),
        circuit: circuit.to_string(),
        aicc: Some(100.0 - rank as f64),
        delta_aicc: Some(rank as f64 - 1.0),
        weight: Some(0.5),
        relative_rmse: Some(0.01),
        parameters: 2,
        converged: discarded.is_none(),
        identifiable: true,
        worst_relative_error: None,
        discarded: discarded.map(str::to_string),
    }
}

#[test]
fn confidence_set_applies_the_explicit_window_and_certification() {
    let mut a = entry(1, "a", "R1-p(R2,C1)", None);
    a.aicc = Some(100.0);
    let mut b = entry(2, "b", "R1-p(R2,CPE1)", None);
    b.aicc = Some(104.0);
    let mut c = entry(3, "c", "R1-W1", None);
    c.aicc = Some(120.0);
    let mut d = entry(4, "d", "R1-p(R2,L1)", None);
    d.aicc = Some(102.0);
    d.converged = false;
    let ranking = RankingResult {
        raw_objective_winner: Some("a".to_string()),
        raw_aicc_winner: Some("a".to_string()),
        post_parsimony_winner: Some("a".to_string()),
        returned_decision: Some("a".to_string()),
        candidate_set_hash_raw: None,
        candidate_set_hash_canonical: None,
        raw_top5: TopKModels::default(),
        policy_top5: TopKModels::default(),
        entries: vec![a, b, c, d],
        stage_changes: Vec::new(),
    };
    let set =
        ConfidenceSet::from_ranking("spectrum", &ranking, None, ConfidenceCriteria::default());
    assert!(!set.calibrated);
    assert_eq!(set.members.len(), 2);
    assert_eq!(set.excluded.len(), 2);
    assert_eq!(set.members[0].circuit, "R1-p(R2,C1)");
    assert!(set
        .members
        .iter()
        .all(|member| member.reasons.contains(&"certified".to_string())));
    assert!(set.excluded.iter().any(|member| member
        .reasons
        .contains(&"outside_delta_aicc_window".to_string())));
    assert!(set
        .excluded
        .iter()
        .any(|member| member.reasons.contains(&"uncertified".to_string())));
}

#[test]
fn confidence_set_can_require_seed_frequency() {
    let a1 = model("R1-p(R2,C1)", "s(R-p(C,R))", "R-p(R,C)", 1, 1, 100.0);
    let b1 = model("R1-p(R2,CPE1)", "s(R-p(CPE,R))", "R-p(R,C)", 2, 2, 104.0);
    let a2 = model("R3-p(R4,C2)", "s(R-p(C,R))", "R-p(R,C)", 1, 1, 100.0);
    let first = evidence(
        1,
        vec![a1, b1],
        Vec::new(),
        chain("R1-p(R2,C1)", "R1-p(R2,C1)", "R1-p(R2,C1)"),
    );
    let second = evidence(
        2,
        vec![a2],
        Vec::new(),
        chain("R3-p(R4,C2)", "R3-p(R4,C2)", "R3-p(R4,C2)"),
    );
    let aggregate = AggregatedTop5::from_evidence("spectrum", "dataset", &[first, second], 5);
    let mut a = entry(1, "a", "R1-p(R2,C1)", None);
    a.aicc = Some(100.0);
    let mut b = entry(2, "b", "R1-p(R2,CPE1)", None);
    b.aicc = Some(104.0);
    let ranking = RankingResult {
        raw_objective_winner: Some("a".to_string()),
        raw_aicc_winner: Some("a".to_string()),
        post_parsimony_winner: Some("a".to_string()),
        returned_decision: Some("a".to_string()),
        candidate_set_hash_raw: None,
        candidate_set_hash_canonical: None,
        raw_top5: TopKModels::default(),
        policy_top5: TopKModels::default(),
        entries: vec![a, b],
        stage_changes: Vec::new(),
    };
    let criteria = ConfidenceCriteria {
        min_seed_frequency: Some(0.8),
        ..ConfidenceCriteria::default()
    };
    let set = ConfidenceSet::from_ranking("spectrum", &ranking, Some(&aggregate), criteria);
    assert_eq!(set.members.len(), 1);
    assert_eq!(set.members[0].circuit, "R1-p(R2,C1)");
    assert!(set
        .excluded
        .iter()
        .any(|member| member.reasons.contains(&"below_seed_frequency".to_string())));
}

fn state_seed(
    seed: u64,
    circuit: &str,
    canonical: &str,
    class: &str,
    identifiable: bool,
) -> SeedEvidence {
    let mut model = model(circuit, canonical, class, 1, 1, 100.0);
    model.identifiable = identifiable;
    evidence(
        seed,
        vec![model],
        Vec::new(),
        chain(circuit, circuit, circuit),
    )
}

fn decision_state(
    aggregate: &AggregatedTop5,
) -> eis_pipeline::report::model::analysis::DecisionState {
    eis_pipeline::report::model::analysis::ModelSetDecision::from_aggregate(
        aggregate,
        None,
        None,
        true,
        true,
        eis_pipeline::report::model::analysis::DecisionCriteria::default(),
    )
    .state
}

#[test]
fn decision_state_distinguishes_stable_ambiguous_and_no_consensus() {
    let stable = AggregatedTop5::from_evidence(
        "s",
        "d",
        &[
            state_seed(1, "R1-p(R2,C1)", "s(R-p(C,R))", "R-p(R,C)", true),
            state_seed(2, "R3-p(R4,C2)", "s(R-p(C,R))", "R-p(R,C)", true),
        ],
        5,
    );
    assert_eq!(
        decision_state(&stable),
        eis_pipeline::report::model::analysis::DecisionState::StableSelection
    );
    let ambiguous = AggregatedTop5::from_evidence(
        "s",
        "d",
        &[
            state_seed(1, "R1-p(R2,C1)", "s(R-p(C,R))", "R-p(R,C)", true),
            state_seed(2, "R3-p(R4,CPE2)", "s(R-p(CPE,R))", "R-p(R,C)", true),
        ],
        5,
    );
    assert_eq!(
        decision_state(&ambiguous),
        eis_pipeline::report::model::analysis::DecisionState::AmbiguousSelection
    );
    let no_consensus = AggregatedTop5::from_evidence(
        "s",
        "d",
        &[
            state_seed(1, "R1-p(R2,C1)", "s(R-p(C,R))", "R-p(R,C)", true),
            state_seed(2, "R3-p(R4,CPE2)", "s(R-p(CPE,R))", "R-p(R,CPE)", true),
            state_seed(3, "R5-W1", "s(R-W)", "R-W", true),
        ],
        5,
    );
    assert_eq!(
        decision_state(&no_consensus),
        eis_pipeline::report::model::analysis::DecisionState::NoConsensus
    );
}

#[test]
fn decision_state_covers_invalid_library_and_parameter_cases() {
    let empty = AggregatedTop5::from_evidence("s", "d", &[], 5);
    assert_eq!(
        decision_state(&empty),
        eis_pipeline::report::model::analysis::DecisionState::LibraryInsufficient
    );
    let invalid = eis_pipeline::report::model::analysis::ModelSetDecision::from_aggregate(
        &empty,
        None,
        None,
        false,
        true,
        eis_pipeline::report::model::analysis::DecisionCriteria::default(),
    );
    assert_eq!(
        invalid.state,
        eis_pipeline::report::model::analysis::DecisionState::DataInvalid
    );
    let not_identifiable = AggregatedTop5::from_evidence(
        "s",
        "d",
        &[state_seed(
            1,
            "R1-p(R2,C1)",
            "s(R-p(C,R))",
            "R-p(R,C)",
            false,
        )],
        5,
    );
    assert_eq!(
        decision_state(&not_identifiable),
        eis_pipeline::report::model::analysis::DecisionState::ParametersNotIdentifiable
    );
}

#[test]
fn decision_state_flags_prediction_and_optimization_instability() {
    let stable = AggregatedTop5::from_evidence(
        "s",
        "d",
        &[
            state_seed(1, "R1-p(R2,C1)", "s(R-p(C,R))", "R-p(R,C)", true),
            state_seed(2, "R3-p(R4,C2)", "s(R-p(C,R))", "R-p(R,C)", true),
        ],
        5,
    );
    // The spread only matters between supported topologies: two seeds
    // supporting different circuits whose held-out predictions disagree.
    let competing = AggregatedTop5::from_evidence(
        "s",
        "d",
        &[
            state_seed(1, "R1-p(R2,C1)", "s(R-p(C,R))", "R-p(R,C)", true),
            state_seed(2, "R3-p(R4,CPE2)", "s(R-p(CPE,R))", "R-p(R,C)", true),
        ],
        5,
    );
    let series = vec![
        eis_pipeline::report::model::analysis::PredictionSeries {
            model: "a".to_string(),
            points: vec![eis_pipeline::report::model::analysis::PredictionSample {
                frequency_hz: 1.0,
                real_ohm: 1.0,
                imag_ohm: -1.0,
            }],
        },
        eis_pipeline::report::model::analysis::PredictionSeries {
            model: "b".to_string(),
            points: vec![eis_pipeline::report::model::analysis::PredictionSample {
                frequency_hz: 1.0,
                real_ohm: 10.0,
                imag_ohm: -10.0,
            }],
        },
    ];
    let envelope =
        eis_pipeline::report::model::analysis::Top5PredictionEnvelope::from_series(&series)
            .unwrap();
    let prediction = eis_pipeline::report::model::analysis::ModelSetDecision::from_aggregate(
        &competing,
        None,
        Some(&envelope),
        true,
        true,
        eis_pipeline::report::model::analysis::DecisionCriteria::default(),
    );
    assert_eq!(
        prediction.state,
        eis_pipeline::report::model::analysis::DecisionState::PredictionUnstable
    );
    // A single supported topology has no competitor to disagree with.
    let single = eis_pipeline::report::model::analysis::ModelSetDecision::from_aggregate(
        &stable,
        None,
        Some(&envelope),
        true,
        true,
        eis_pipeline::report::model::analysis::DecisionCriteria::default(),
    );
    assert_eq!(
        single.state,
        eis_pipeline::report::model::analysis::DecisionState::StableSelection
    );
    let mut unstable = stable.clone();
    unstable.stability.unresolved_rate = Some(0.5);
    assert_eq!(
        decision_state(&unstable),
        eis_pipeline::report::model::analysis::DecisionState::OptimizationUnresolved
    );
}

#[test]
fn decision_state_marks_predictively_equivalent_alternatives() {
    let competing = AggregatedTop5::from_evidence(
        "s",
        "d",
        &[
            state_seed(1, "R1-p(R2,C1)", "s(R-p(C,R))", "R-p(R,C)", true),
            state_seed(2, "R3-p(R4,CPE2)", "s(R-p(CPE,R))", "R-p(C,CPE)", true),
        ],
        5,
    );
    let series = vec![
        eis_pipeline::report::model::analysis::PredictionSeries {
            model: "a".to_string(),
            points: vec![eis_pipeline::report::model::analysis::PredictionSample {
                frequency_hz: 1.0,
                real_ohm: 1.0,
                imag_ohm: -1.0,
            }],
        },
        eis_pipeline::report::model::analysis::PredictionSeries {
            model: "b".to_string(),
            points: vec![eis_pipeline::report::model::analysis::PredictionSample {
                frequency_hz: 1.0,
                real_ohm: 1.01,
                imag_ohm: -1.01,
            }],
        },
    ];
    let envelope =
        eis_pipeline::report::model::analysis::Top5PredictionEnvelope::from_series(&series)
            .unwrap();
    let decision = eis_pipeline::report::model::analysis::ModelSetDecision::from_aggregate(
        &competing,
        None,
        Some(&envelope),
        true,
        true,
        eis_pipeline::report::model::analysis::DecisionCriteria::default(),
    );
    assert_eq!(
        decision.state,
        eis_pipeline::report::model::analysis::DecisionState::PredictivelyEquivalent
    );
    assert!(decision
        .reason_codes
        .contains(&"prediction_spread_within_limit".to_string()));
    assert_eq!(
        serde_json::to_string(&decision.state).unwrap(),
        "\"predictively_equivalent\""
    );
}

#[test]
fn confidence_set_marks_response_equivalent_variants() {
    use std::collections::BTreeSet;

    let mut a = entry(1, "a", "R1-p(R2,C1)", None);
    a.aicc = Some(100.0);
    let mut b = entry(2, "b", "R1-p(R2,CPE1)", None);
    b.aicc = Some(104.0);
    let ranking = RankingResult {
        raw_objective_winner: Some("a".to_string()),
        raw_aicc_winner: Some("a".to_string()),
        post_parsimony_winner: Some("a".to_string()),
        returned_decision: Some("a".to_string()),
        candidate_set_hash_raw: None,
        candidate_set_hash_canonical: None,
        raw_top5: TopKModels::default(),
        policy_top5: TopKModels::default(),
        entries: vec![a, b],
        stage_changes: Vec::new(),
    };
    let equivalents = BTreeSet::from(["b".to_string()]);
    let set = ConfidenceSet::from_ranking_with_equivalents(
        "spectrum",
        &ranking,
        None,
        ConfidenceCriteria::default(),
        &equivalents,
    );
    let b = set
        .members
        .iter()
        .find(|member| member.circuit == "R1-p(R2,CPE1)")
        .expect("equivalent member");
    assert!(b.response_equivalent);
    assert!(b.reasons.contains(&"response_equivalent".to_string()));
    assert!(!set.members[0].response_equivalent);
}

fn one_run_with_alternative(alternative_aicc: f64) -> AggregatedTop5 {
    let primary = model("R1-p(R2,C1)", "s(R-p(C,R))", "R-p(R,C)", 1, 1, 100.0);
    let alternative = model(
        "R1-p(R2,CPE1)",
        "s(R-p(CPE,R))",
        "R-p(R,C)",
        2,
        2,
        alternative_aicc,
    );
    AggregatedTop5::from_evidence(
        "s",
        "d",
        &[evidence(
            1,
            vec![primary.clone(), alternative],
            vec![primary],
            chain("R1-p(R2,C1)", "R1-p(R2,C1)", "R1-p(R2,C1)"),
        )],
        5,
    )
}

#[test]
fn a_competitor_outside_the_support_window_does_not_veto_the_selection() {
    // 20 AICc units behind: essentially no support.
    assert_eq!(
        decision_state(&one_run_with_alternative(120.0)),
        eis_pipeline::report::model::analysis::DecisionState::StableSelection
    );
}

#[test]
fn a_supported_competitor_without_holdout_blocks_a_single_circuit() {
    let decision = eis_pipeline::report::model::analysis::ModelSetDecision::from_aggregate(
        &one_run_with_alternative(104.0),
        None,
        None,
        true,
        true,
        eis_pipeline::report::model::analysis::DecisionCriteria::default(),
    );
    assert_eq!(
        decision.state,
        eis_pipeline::report::model::analysis::DecisionState::PredictivelyEquivalent
    );
    assert!(decision
        .reason_codes
        .contains(&"competing_topologies_without_holdout".to_string()));
}

#[test]
fn correlated_residuals_withhold_the_selection_states() {
    // The competitor is outside the support window: without the correlated
    // residuals this run would be StableSelection.
    let single = one_run_with_alternative(120.0);
    let criteria = eis_pipeline::report::model::analysis::DecisionCriteria {
        residuals_independent: false,
        ..eis_pipeline::report::model::analysis::DecisionCriteria::default()
    };
    let decision = eis_pipeline::report::model::analysis::ModelSetDecision::from_aggregate(
        &single, None, None, true, true, criteria,
    );
    assert_eq!(
        decision.state,
        eis_pipeline::report::model::analysis::DecisionState::NoiseCorrelated
    );
    assert!(decision
        .reason_codes
        .contains(&"correlated_residuals".to_string()));
    assert_eq!(
        serde_json::to_string(&decision.state).unwrap(),
        "\"noise_correlated\""
    );
}
