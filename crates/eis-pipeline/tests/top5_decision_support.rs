//! The support set of the decision: window, missing held-out evidence and
//! correlated residuals.

use eis_pipeline::report::model::analysis::{AggregatedTop5, SeedEvidence, WinnerChain};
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

#[test]
fn a_drift_corrected_measurement_withholds_the_selection_states() {
    // Without the drift correction this run would be StableSelection; the
    // primary model and the alternatives are still reported.
    let single = one_run_with_alternative(120.0);
    let criteria = eis_pipeline::report::model::analysis::DecisionCriteria {
        drift_corrected: true,
        ..eis_pipeline::report::model::analysis::DecisionCriteria::default()
    };
    let decision = eis_pipeline::report::model::analysis::ModelSetDecision::from_aggregate(
        &single, None, None, true, true, criteria,
    );
    assert_eq!(
        decision.state,
        eis_pipeline::report::model::analysis::DecisionState::DriftCorrected
    );
    assert!(decision.primary_model.is_some());
    assert_eq!(
        serde_json::to_string(&decision.state).unwrap(),
        "\"drift_corrected\""
    );
}
