use super::*;
use crate::report::model::analysis::{DecisionState, SeedEvidence};
use crate::report::model::{CandidateSetFingerprint, RankedModel, TopKModels, WinnerChain};
use std::collections::BTreeMap;

fn ranked(rank: usize, canonical: &str, aicc: f64) -> RankedModel {
    RankedModel {
        rank_raw: rank,
        rank_policy: rank,
        name: canonical.to_string(),
        circuit: canonical.to_string(),
        canonical: canonical.to_string(),
        class: "class".to_string(),
        sources: vec!["heuristic".to_string()],
        parameters: 4,
        rss: Some(1.0),
        relative_rmse: Some(0.01),
        aic: Some(aicc + 1.0),
        aicc: Some(aicc),
        bic: Some(aicc + 2.0),
        delta_aicc: Some(0.0),
        weight: Some(1.0),
        certified: true,
        identifiable: true,
        boundary_only: false,
        worst_relative_error: None,
        discarded: None,
        diffusion_elements: 0,
        inductance_elements: 0,
        cpe_elements: 1,
        policy_reason: "raw".to_string(),
    }
}

fn seed_evidence(seed: u64, top1: &str, second: &str, circuit: &str) -> SeedEvidence {
    let raw = TopKModels {
        k: 5,
        truncated: false,
        models: vec![ranked(1, top1, -100.0), ranked(2, second, -99.0)],
    };
    SeedEvidence {
        seed: Some(seed),
        raw_top5: raw.clone(),
        policy_top5: raw,
        winner_chain: WinnerChain {
            raw_objective: Some(top1.to_string()),
            raw_objective_circuit: Some(top1.to_string()),
            raw_aicc: Some(top1.to_string()),
            raw_aicc_circuit: Some(top1.to_string()),
            raw_aicc_value: Some(-100.0),
            post_parsimony: Some(top1.to_string()),
            post_parsimony_circuit: Some(top1.to_string()),
            post_parsimony_value: Some(-100.0),
            returned: Some(top1.to_string()),
            returned_circuit: Some(top1.to_string()),
        },
        fingerprint: CandidateSetFingerprint::from_circuits([circuit, second]),
        certified_top5: vec![top1.to_string(), second.to_string()],
        approximate_basins: Some(10),
        prediction: BTreeMap::new(),
    }
}

fn seeds(n: usize) -> Vec<u64> {
    (0..n as u64).collect()
}

#[test]
fn stable_panel_returns_a_primary_model() {
    let evidence: Vec<_> = (0..11)
        .map(|seed| seed_evidence(seed, "A", "B", "A"))
        .collect();
    let consensus = consensus_from_evidence("s", "h", &seeds(11), &evidence, &[], 1024, 5, "test");
    assert_eq!(consensus.decision.state, DecisionState::StableSelection);
    assert_eq!(consensus.primary_model.as_deref(), Some("A"));
    assert_eq!(consensus.modal_frequency, 1.0);
    assert!(!consensus.decision.calibrated_probability);
}

#[test]
fn split_vote_is_ambiguous() {
    let mut evidence: Vec<_> = (0..6)
        .map(|seed| seed_evidence(seed, "A", "B", "A"))
        .collect();
    evidence.extend((6..11).map(|seed| seed_evidence(seed, "B", "A", "B")));
    let consensus = consensus_from_evidence("s", "h", &seeds(11), &evidence, &[], 1024, 5, "test");
    assert_eq!(consensus.decision.state, DecisionState::AmbiguousSelection);
    assert_eq!(consensus.primary_model.as_deref(), Some("A"));
    assert!(consensus.modal_frequency < 0.8);
}

#[test]
fn low_modal_frequency_returns_no_primary_model() {
    let mut evidence: Vec<_> = (0..4)
        .map(|seed| seed_evidence(seed, "A", "B", "A"))
        .collect();
    evidence.extend((4..8).map(|seed| seed_evidence(seed, "B", "A", "B")));
    evidence.extend((8..11).map(|seed| seed_evidence(seed, "C", "A", "C")));
    let consensus = consensus_from_evidence("s", "h", &seeds(11), &evidence, &[], 1024, 5, "test");
    assert_eq!(consensus.decision.state, DecisionState::NoConsensus);
    assert_eq!(consensus.primary_model, None);
}

#[test]
fn failures_are_not_hidden() {
    let evidence: Vec<_> = (0..10)
        .map(|seed| seed_evidence(seed, "A", "B", "A"))
        .collect();
    let failures = vec![SeedFailure {
        seed: 99,
        error: "synthetic failure".to_string(),
    }];
    let consensus =
        consensus_from_evidence("s", "h", &seeds(11), &evidence, &failures, 1024, 5, "test");
    assert_eq!(consensus.runs_failed, 1);
    assert_eq!(consensus.runs_successful, 10);
    assert_eq!(
        consensus.decision.state,
        DecisionState::OptimizationUnresolved
    );
    assert_eq!(consensus.primary_model, None);
    assert!(consensus
        .decision
        .reason_codes
        .iter()
        .any(|code| code == "seed_run_failure"));
}

#[test]
fn order_does_not_change_the_consensus() {
    let forward: Vec<_> = (0..11)
        .map(|seed| seed_evidence(seed, "A", "B", "A"))
        .collect();
    let mut reverse = forward.clone();
    reverse.reverse();
    let left = consensus_from_evidence("s", "h", &seeds(11), &forward, &[], 1024, 5, "test");
    let right = consensus_from_evidence("s", "h", &seeds(11), &reverse, &[], 1024, 5, "test");
    assert_eq!(left.modal_frequency, right.modal_frequency);
    assert_eq!(left.decision.state, right.decision.state);
    assert_eq!(left.primary_model, right.primary_model);
}

#[test]
fn candidate_set_stability_is_pairwise() {
    let evidence: Vec<_> = (0..11)
        .map(|seed| seed_evidence(seed, "A", "B", "A"))
        .collect();
    let consensus = consensus_from_evidence("s", "h", &seeds(11), &evidence, &[], 1024, 5, "test");
    assert_eq!(consensus.candidate_set_stability, Some(1.0));
    assert_eq!(consensus.top5_jaccard_median, Some(1.0));
}

#[test]
fn boundary_at_eighty_percent_is_stable() {
    let mut evidence: Vec<_> = (0..8)
        .map(|seed| seed_evidence(seed, "A", "B", "A"))
        .collect();
    evidence.extend((8..10).map(|seed| seed_evidence(seed, "B", "A", "B")));
    let consensus = consensus_from_evidence("s", "h", &seeds(10), &evidence, &[], 1024, 5, "test");
    assert_eq!(consensus.decision.state, DecisionState::StableSelection);
    assert_eq!(consensus.modal_frequency, 0.8);
}
