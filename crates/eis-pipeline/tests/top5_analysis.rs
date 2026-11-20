//! Native Top-5 aggregate, fingerprint, transition and envelope contracts.

use eis_pipeline::report::model::analysis::{
    classify_transition, reconstruct_top5_from_ranking, AggregatedTop5, CandidateSetFingerprint,
    PredictionSample, PredictionSeries, SeedEvidence, Top5ExternalComparison,
    Top5PredictionEnvelope, TransitionCause, WinnerChain,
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
    let fingerprint =
        CandidateSetFingerprint::from_circuits(raw.iter().map(|model| model.circuit.as_str()));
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

fn pair() -> (SeedEvidence, SeedEvidence) {
    let a1 = model("R1-p(R2,C1)", "R-p(R,C)", "R-p(R,C)", 1, 1, 1.0);
    let b1 = model("R1-p(R2,CPE1)", "R-p(R,CPE)", "R-p(R,C)", 2, 2, 2.0);
    let a2 = model("R3-p(R4,C2)", "R-p(R,C)", "R-p(R,C)", 2, 2, 1.0);
    let b2 = model("R3-p(R4,CPE2)", "R-p(R,CPE)", "R-p(R,C)", 1, 1, 2.0);
    (
        evidence(
            1,
            vec![a1.clone(), b1.clone()],
            vec![a1, b1],
            chain("R1-p(R2,C1)", "R1-p(R2,C1)", "R1-p(R2,C1)"),
        ),
        evidence(
            2,
            vec![b2.clone(), a2.clone()],
            vec![b2, a2],
            chain("R3-p(R4,CPE2)", "R3-p(R4,CPE2)", "R3-p(R4,CPE2)"),
        ),
    )
}

#[test]
fn aggregate_counts_frequency_and_stability() {
    let (first, second) = pair();
    let aggregate = AggregatedTop5::from_evidence("spectrum", "dataset", &[first, second], 5);
    assert_eq!(aggregate.seeds, 2);
    assert_eq!(aggregate.models.len(), 2);
    assert_eq!(aggregate.models[0].seed_count, 2);
    assert!((aggregate.models[0].frequency - 1.0).abs() < 1e-12);
    assert_eq!(aggregate.stability.unique_top1, 2);
    assert!((aggregate.stability.mean_jaccard.unwrap() - 1.0).abs() < 1e-12);
    assert_eq!(aggregate.stability.top5_members_at_full_frequency, 2);
    assert!((aggregate.stability.top1_entropy.unwrap() - 2.0_f64.ln()).abs() < 1e-12);
    assert_eq!(aggregate.stability.runs, 2);
    assert_eq!(aggregate.stability.unique_seeds, 2);
}

#[test]
fn aggregate_keeps_policy_only_model_with_zero_raw_frequency() {
    let raw = model("R1-p(R2,C1)", "R-p(R,C)", "R-p(R,C)", 1, 2, 1.0);
    let policy_only = model("R1-p(R2,CPE1)", "R-p(R,CPE)", "R-p(R,C)", 2, 1, 2.0);
    let mut evidence = evidence(
        1,
        vec![raw],
        vec![policy_only],
        chain("R1-p(R2,C1)", "R1-p(R2,CPE1)", "R1-p(R2,CPE1)"),
    );
    evidence.policy_top5.models[0].rank_policy = 1;
    let aggregate = AggregatedTop5::from_evidence("spectrum", "dataset", &[evidence], 5);
    let cpe = aggregate
        .models
        .iter()
        .find(|model| model.canonical == "R-p(R,CPE)")
        .expect("policy-only model");
    assert_eq!(cpe.seed_count, 0);
    assert_eq!(cpe.policy_seed_count, 1);
    assert_eq!(cpe.policy_top1_count, 1);
}

#[test]
fn transition_alias_only_does_not_count_as_instability() {
    let (first, _) = pair();
    let mut second = first.clone();
    second.seed = Some(2);
    second.raw_top5.models[0].circuit = "R9-p(R8,C9)".to_string();
    second.fingerprint = CandidateSetFingerprint::from_circuits(
        second
            .raw_top5
            .models
            .iter()
            .map(|model| model.circuit.as_str()),
    );
    assert_eq!(
        classify_transition(&first, &second),
        TransitionCause::AliasOnly
    );
}

#[test]
fn transition_candidate_generation_is_distinct_from_reorder() {
    let (first, _) = pair();
    let mut second = first.clone();
    second.seed = Some(2);
    second
        .raw_top5
        .models
        .push(model("R1-p(R2,W1)", "R-p(R,W)", "R-p(R,D)", 3, 3, 3.0));
    second.fingerprint = CandidateSetFingerprint::from_circuits(
        second
            .raw_top5
            .models
            .iter()
            .map(|model| model.circuit.as_str()),
    );
    assert_eq!(
        classify_transition(&first, &second),
        TransitionCause::CandidateGenerationDifference
    );
}

#[test]
fn winner_chain_records_aliases_and_policy_promotion() {
    let chain = WinnerChain {
        raw_objective: Some("R1-p(R2,C1)".to_string()),
        raw_objective_circuit: Some("R1-p(R2,C1)".to_string()),
        raw_aicc: Some("R1-p(R2,C1)".to_string()),
        raw_aicc_circuit: Some("R1-p(R2,C1)".to_string()),
        raw_aicc_value: Some(1.0),
        post_parsimony: Some("R2-p(R1,C1)".to_string()),
        post_parsimony_circuit: Some("R2-p(R1,C1)".to_string()),
        post_parsimony_value: Some(1.0),
        returned: Some("R2-p(R1,C1)".to_string()),
        returned_circuit: Some("R2-p(R1,C1)".to_string()),
    };
    let transitions = chain.transitions();
    assert_eq!(transitions.len(), 1);
    assert_eq!(transitions[0].stage, "aicc_to_policy");
    assert_eq!(transitions[0].cause, TransitionCause::AliasOnly);
}

#[test]
fn fingerprint_is_order_independent_and_canonicalizes_aliases() {
    let left = CandidateSetFingerprint::from_circuits(["R1-p(R2,C1)", "R1-p(R2,CPE1)"]);
    let right = CandidateSetFingerprint::from_circuits(["R9-p(R8,CPE9)", "R9-p(R8,C9)"]);
    assert_ne!(left.raw_hash, right.raw_hash);
    assert_eq!(left.canonical_hash, right.canonical_hash);
    assert_eq!(left.raw_count, 2);
    assert_eq!(left.canonical_count, 2);
}

#[test]
fn envelope_reports_median_and_spread() {
    let series = vec![
        PredictionSeries {
            model: "a".to_string(),
            points: vec![
                PredictionSample {
                    frequency_hz: 1.0,
                    real_ohm: 1.0,
                    imag_ohm: -2.0,
                },
                PredictionSample {
                    frequency_hz: 10.0,
                    real_ohm: 2.0,
                    imag_ohm: -3.0,
                },
            ],
        },
        PredictionSeries {
            model: "b".to_string(),
            points: vec![
                PredictionSample {
                    frequency_hz: 1.0,
                    real_ohm: 3.0,
                    imag_ohm: -4.0,
                },
                PredictionSample {
                    frequency_hz: 10.0,
                    real_ohm: 4.0,
                    imag_ohm: -5.0,
                },
            ],
        },
    ];
    let envelope = Top5PredictionEnvelope::from_series(&series).unwrap();
    assert_eq!(envelope.models, 2);
    assert_eq!(envelope.points[0].real_min, 1.0);
    assert_eq!(envelope.points[0].real_max, 3.0);
    assert_eq!(envelope.points[0].real_median, 2.0);
    assert_eq!(envelope.points[0].imag_median, -3.0);
    assert_eq!(envelope.points[0].real_spread, 2.0);
    assert!(envelope.max_relative_spread().unwrap() > 0.0);
    assert!(envelope.equivalent_within(envelope.max_relative_spread().unwrap()));
    assert!(!envelope.equivalent_within(0.0));
}

#[test]
fn envelope_spread_is_relative_to_the_modulus_not_to_a_vanishing_component() {
    // Near the resistive limit the imaginary part is ~0.3 % of |Z|: two models
    // that differ by 0.1 % of |Z| must not look unstable.
    let point = |imag: f64| PredictionSample {
        frequency_hz: 1.0,
        real_ohm: 100.0,
        imag_ohm: imag,
    };
    let envelope = Top5PredictionEnvelope::from_series(&[
        PredictionSeries {
            model: "a".to_string(),
            points: vec![point(-0.3)],
        },
        PredictionSeries {
            model: "b".to_string(),
            points: vec![point(-0.2)],
        },
    ])
    .unwrap();
    let only = &envelope.points[0];
    assert!(only.imag_relative_spread > 0.2);
    assert!(only.relative_spread < 2e-3);
    assert_eq!(envelope.max_relative_spread(), Some(only.relative_spread));
    assert!(envelope.equivalent_within(0.2));
}

#[test]
fn envelope_rejects_a_different_frequency_grid() {
    let series = vec![
        PredictionSeries {
            model: "a".to_string(),
            points: vec![PredictionSample {
                frequency_hz: 1.0,
                real_ohm: 1.0,
                imag_ohm: -1.0,
            }],
        },
        PredictionSeries {
            model: "b".to_string(),
            points: vec![PredictionSample {
                frequency_hz: 2.0,
                real_ohm: 1.0,
                imag_ohm: -1.0,
            }],
        },
    ];
    assert!(Top5PredictionEnvelope::from_series(&series).is_err());
}

#[test]
fn aggregate_serializes_round_trip() {
    let (first, second) = pair();
    let aggregate = AggregatedTop5::from_evidence("spectrum", "dataset", &[first, second], 5);
    let json = serde_json::to_string(&aggregate).unwrap();
    let decoded: AggregatedTop5 = serde_json::from_str(&json).unwrap();
    assert_eq!(decoded, aggregate);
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
fn reconstruction_removes_aliases_and_preserves_policy_selection() {
    let ranking = RankingResult {
        raw_objective_winner: Some("a".to_string()),
        raw_aicc_winner: Some("a".to_string()),
        post_parsimony_winner: Some("b".to_string()),
        returned_decision: Some("b".to_string()),
        candidate_set_hash_raw: None,
        candidate_set_hash_canonical: None,
        raw_top5: TopKModels::default(),
        policy_top5: TopKModels::default(),
        entries: vec![
            entry(1, "a", "R1-p(R2,C1)", None),
            entry(2, "alias", "R9-p(R8,C9)", None),
            entry(3, "b", "R1-p(R2,CPE1)", None),
            entry(4, "discarded", "R1-W1", Some("failed")),
        ],
        stage_changes: Vec::new(),
    };
    let (raw, policy) = reconstruct_top5_from_ranking(&ranking, Some("R1-p(R2,CPE1)"), 5);
    assert_eq!(raw.models.len(), 2);
    assert_eq!(raw.models[0].circuit, "R1-p(R2,C1)");
    assert_eq!(raw.models[1].circuit, "R1-p(R2,CPE1)");
    assert_eq!(policy.models[0].circuit, "R1-p(R2,CPE1)");
    assert_eq!(policy.models[0].rank_policy, 1);
    assert_eq!(policy.models[1].circuit, "R1-p(R2,C1)");
}

#[test]
fn winner_chain_resolves_names_to_circuits_before_comparing() {
    let ranking = RankingResult {
        raw_objective_winner: Some("a".to_string()),
        raw_aicc_winner: Some("a".to_string()),
        post_parsimony_winner: Some("R1-p(R2,C1)".to_string()),
        returned_decision: Some("R1-p(R2,C1)".to_string()),
        candidate_set_hash_raw: None,
        candidate_set_hash_canonical: None,
        raw_top5: TopKModels::default(),
        policy_top5: TopKModels::default(),
        entries: vec![entry(1, "a", "R1-p(R2,C1)", None)],
        stage_changes: Vec::new(),
    };
    let chain = WinnerChain::from_ranking(&ranking);
    assert_eq!(chain.raw_aicc_circuit.as_deref(), Some("R1-p(R2,C1)"));
    assert_eq!(chain.post_parsimony_circuit.as_deref(), Some("R1-p(R2,C1)"));
    assert!(chain.transitions().is_empty());
}

#[test]
fn identical_evidence_is_not_counted_as_unresolved() {
    let (first, _) = pair();
    assert_eq!(
        classify_transition(&first, &first),
        TransitionCause::NoChange
    );
}

#[test]
fn external_comparison_reports_overlap_and_absence() {
    let workspace = topk(vec![
        model("R1-p(R2,C1)", "s(R-p(C,R))", "R-p(R,C)", 1, 1, 100.0),
        model("R1-p(R2,CPE1)", "s(R-p(CPE,R))", "R-p(R,C)", 2, 2, 104.0),
    ]);
    let external = topk(vec![model(
        "R1-p(R2,C1)",
        "s(R-p(C,R))",
        "R-p(R,C)",
        1,
        1,
        100.0,
    )]);
    let comparison = Top5ExternalComparison::from_rankings(
        "spectrum",
        "external",
        Some("1.0".to_string()),
        &workspace,
        &external,
    )
    .unwrap();
    assert!(comparison.external_available);
    assert_eq!(comparison.overlap, 1);
    assert!((comparison.jaccard.unwrap() - 0.5).abs() < 1e-12);
    assert_eq!(comparison.class_overlap, 1);

    let missing = Top5ExternalComparison::from_rankings(
        "spectrum",
        "external",
        None,
        &workspace,
        &TopKModels::default(),
    )
    .unwrap();
    assert!(!missing.external_available);
    assert_eq!(missing.jaccard, None);
}

#[test]
fn aggregate_exposes_best_and_median_aicc_and_sources() {
    let (first, second) = pair();
    let aggregate = AggregatedTop5::from_evidence("spectrum", "dataset", &[first, second], 5);
    let model = aggregate
        .models
        .iter()
        .find(|model| model.canonical == "R-p(R,C)")
        .expect("model");
    assert_eq!(model.best_aicc, Some(1.0));
    assert_eq!(model.median_aicc, Some(1.0));
    assert!(!model.sources.is_empty());
    assert!(aggregate.stability.mean_kendall_tau.is_some());
    assert!(aggregate.stability.class_diversity.is_some());
    assert!(aggregate.stability.certified_top5_coverage.is_some());
}

#[test]
fn aggregation_is_independent_of_input_order() {
    let (first, second) = pair();
    let forward =
        AggregatedTop5::from_evidence("spectrum", "dataset", &[first.clone(), second.clone()], 5);
    let reverse = AggregatedTop5::from_evidence("spectrum", "dataset", &[second, first], 5);
    assert_eq!(forward, reverse);
}
