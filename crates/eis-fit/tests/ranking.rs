//! Integration tests of information criteria, ranking and abstention.

use eis_fit::decision::{decide, DecisionConfig, DecisionStatus};
use eis_fit::fitting::{FitResult, ParameterEstimate, ResidualPoint};
use eis_fit::stats::{rank_candidates, statistics, Candidate};

/// Minimal synthetic fit used to exercise ranking without real optimization.
fn dummy_fit(
    circuit: &str,
    rss: f64,
    parameters: usize,
    points: usize,
    converged: bool,
) -> FitResult {
    FitResult {
        circuit: circuit.to_string(),
        parameters: (0..parameters)
            .map(|i| ParameterEstimate {
                name: format!("P{i}"),
                value: 1.0,
                std_error: Some(0.01),
                ci95: Some((0.98, 1.02)),
                identifiable: true,
                at_bound: false,
                correlated_with: Vec::new(),
            })
            .collect(),
        converged,
        stalled: false,
        evaluations: 0,
        iterations: 0,
        rss,
        rmse: (rss / (2.0 * points as f64)).sqrt(),
        relative_rmse: 0.01,
        residuals: (0..points)
            .map(|i| ResidualPoint {
                frequency_hz: (i + 1) as f64,
                residual_re: 0.0,
                residual_im: 0.0,
                relative: 0.01,
            })
            .collect(),
        condition_estimate: Some(10.0),
        covariance: None,
        warnings: Vec::new(),
        ranking_floor_relative: 0.0,
        effective_fraction: 1.0,
        nominal_small_sample: false,
        known_variance: false,
        floor_weight: 1.0,
    }
}

#[test]
fn statistics_penalize_complexity() {
    let simple = statistics(50, 3, 1e-6);
    let complex = statistics(50, 7, 1e-6);
    assert!(complex.aic > simple.aic);
    assert!(complex.aicc > simple.aicc);
    assert!(complex.bic > simple.bic);
    assert_eq!(simple.observations, 100);
}

#[test]
fn rank_orders_by_aicc_and_weights_sum_to_one() {
    let simple = dummy_fit("R0-p(R1,C1)", 1e-6, 3, 50, true);
    let complex = dummy_fit("R0-p(R1,CPE1)-p(R2,C2)", 1e-8, 7, 50, true);
    let ranked = rank_candidates(
        &[
            Candidate {
                name: "simple",
                fit: &simple,
            },
            Candidate {
                name: "complex",
                fit: &complex,
            },
        ],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    assert_eq!(ranked.len(), 2);
    assert!(ranked.iter().all(|candidate| candidate.discarded.is_none()));
    let sum = ranked.iter().map(|candidate| candidate.weight).sum::<f64>();
    assert!((sum - 1.0).abs() < 1e-12, "sum={sum}");
    assert!(ranked[0].statistics.aicc <= ranked[1].statistics.aicc);
}

#[test]
fn rank_discards_non_converged_and_non_identifiable() {
    let bad = dummy_fit("bad", 1e-6, 3, 50, false);
    let mut non_identifiable = dummy_fit("non-id", 1e-6, 3, 50, true);
    non_identifiable.parameters[0].identifiable = false;
    let ranked = rank_candidates(
        &[
            Candidate {
                name: "bad",
                fit: &bad,
            },
            Candidate {
                name: "non-id",
                fit: &non_identifiable,
            },
        ],
        true,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    assert!(ranked.iter().all(|candidate| candidate.discarded.is_some()));
    assert!(ranked.iter().all(|candidate| candidate.weight == 0.0));
    let decision = decide(&ranked, &DecisionConfig::default());
    assert!(decision.abstain, "{decision:?}");
}

#[test]
fn rank_keeps_a_stalled_fit_that_is_the_only_evidence() {
    // A fit that stalled at a stationary point is a candidate optimum, not an
    // incomplete fit: with no converged fit to compare against it must stay
    // rankable, or the decision has nothing to answer and abstains
    //.
    let mut stalled = dummy_fit("stalled", 1e-9, 3, 50, false);
    stalled.stalled = true;
    stalled.relative_rmse = 1e-9;
    let ranked = rank_candidates(
        &[Candidate {
            name: "stalled",
            fit: &stalled,
        }],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let entry = &ranked[0];
    assert!(entry.discarded.is_none(), "{entry:?}");
    let decision = decide(&ranked, &DecisionConfig::default());
    assert!(!decision.abstain, "{decision:?}");
}

#[test]
fn rank_keeps_a_non_converged_fit_better_than_every_converged_one() {
    // Boundary optima on the ill-conditioned real families cannot be
    // certified by LM; when the non-converged fit is the best available
    // evidence it stays rankable (docs/DATA.md).
    let mut boundary = dummy_fit("boundary", 1e-9, 9, 50, false);
    boundary.relative_rmse = 1e-9;
    let mut converged = dummy_fit("converged", 1e-6, 5, 50, true);
    converged.relative_rmse = 1e-6;
    let ranked = rank_candidates(
        &[
            Candidate {
                name: "boundary",
                fit: &boundary,
            },
            Candidate {
                name: "converged",
                fit: &converged,
            },
        ],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let boundary = ranked
        .iter()
        .find(|candidate| candidate.name == "boundary")
        .expect("ranked entry");
    assert!(boundary.discarded.is_none(), "{boundary:?}");
    assert!(ranked
        .iter()
        .find(|candidate| candidate.name == "converged")
        .expect("ranked entry")
        .discarded
        .is_none());
}

#[test]
fn decision_qualifies_without_separation() {
    let a = dummy_fit("a", 1e-6, 3, 50, true);
    let b = dummy_fit("b", 1.01e-6, 3, 50, true);
    let ranked = rank_candidates(
        &[
            Candidate { name: "a", fit: &a },
            Candidate { name: "b", fit: &b },
        ],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let delta = ranked[1].statistics.aicc - ranked[0].statistics.aicc;
    assert!(delta < 2.0, "delta={delta}");
    let decision = decide(&ranked, &DecisionConfig::default());
    assert_eq!(decision.status, DecisionStatus::Qualified, "{decision:?}");
    assert!(!decision.abstain, "{decision:?}");
    assert!(decision
        .warnings
        .iter()
        .any(|warning| warning.contains("tied")));
}

#[test]
fn decision_accepts_clear_winner() {
    let a = dummy_fit("a", 1e-8, 3, 50, true);
    let b = dummy_fit("b", 1e-2, 3, 50, true);
    let ranked = rank_candidates(
        &[
            Candidate { name: "a", fit: &a },
            Candidate { name: "b", fit: &b },
        ],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let decision = decide(&ranked, &DecisionConfig::default());
    assert_eq!(decision.status, DecisionStatus::Valid, "{decision:?}");
    assert!(!decision.abstain, "{decision:?}");
    assert!(decision.reason.is_none());
    assert!(decision.warnings.is_empty());
}

#[test]
fn infinite_aicc_round_trips_through_json_null() {
    let statistics = eis_fit::ModelStatistics {
        observations: 10,
        parameters: 5,
        rss: 1.0,
        aic: 2.0,
        aicc: f64::INFINITY,
        bic: 3.0,
    };
    let json = serde_json::to_string(&statistics).unwrap();
    assert!(json.contains("\"aicc\":null"), "{json}");
    let back: eis_fit::ModelStatistics = serde_json::from_str(&json).unwrap();
    assert!(back.aicc.is_infinite());
    assert_eq!(statistics, back);
}

/// The parsimony window is the selection policy: within it, the simplest
/// candidate is promoted over the AICc winner.
#[test]
fn the_parsimony_window_decides_which_candidate_wins() {
    // The rich candidate is the Akaike winner but carries two more
    // parameters: with an RSS of ten against 9.5 over a hundred
    // observations, the difference is 100·ln(10/9.5) − 4 ≈ 0.7, inside the
    // window of two — the evidence does not separate the two models.
    let simple = dummy_fit("R0-p(R1,C1)", 10.0, 3, 50, true);
    let rich = dummy_fit("R0-p(R1,CPE1)-p(R2,C2)", 9.5, 5, 50, true);
    let candidates = [
        Candidate {
            name: "rich",
            fit: &rich,
        },
        Candidate {
            name: "simple",
            fit: &simple,
        },
    ];
    // The Akaike window (2.0): the evidence does not separate the models,
    // so the simpler one is the answer.
    let ranked = rank_candidates(&candidates, false, 2.0);
    assert_eq!(ranked[0].name, "simple");
    // A window of zero: no promotion, the AICc winner answers.
    let ranked = rank_candidates(&candidates, false, 0.0);
    assert_eq!(ranked[0].name, "rich");
    // A wide window: the simplest model the evidence cannot separate from
    // the best one answers.
    let ranked = rank_candidates(&candidates, false, 1000.0);
    assert_eq!(ranked[0].name, "simple");
}
