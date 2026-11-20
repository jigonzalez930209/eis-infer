//! The ranking collapses equivalent spellings of the same network.
//!
//! `R0-L0-p(R1,CPE1)` and `L0-R0-p(R1,CPE1)` are the same series connection:
//! the candidate library can carry both, and the top-k must count distinct
//! topologies, not spellings.

use eis_fit::fitting::{FitResult, ParameterEstimate, ResidualPoint};
use eis_fit::stats::{rank_candidates, Candidate, PARSIMONY_DELTA_AICC};

fn fit(circuit: &str, parameters: usize, rss: f64) -> FitResult {
    FitResult {
        circuit: circuit.to_string(),
        parameters: (0..parameters)
            .map(|index| ParameterEstimate {
                name: format!("P{index}"),
                value: 1.0,
                std_error: Some(0.01),
                ci95: Some((0.98, 1.02)),
                identifiable: true,
                at_bound: false,
                correlated_with: Vec::new(),
            })
            .collect(),
        converged: true,
        stalled: false,
        evaluations: 0,
        iterations: 0,
        rss,
        rmse: rss.sqrt(),
        relative_rmse: rss.sqrt(),
        residuals: (0..20)
            .map(|index| ResidualPoint {
                frequency_hz: (index + 1) as f64,
                residual_re: 0.0,
                residual_im: 0.0,
                relative: rss.sqrt(),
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
fn equivalent_spellings_are_collapsed_and_the_next_distinct_is_promoted() {
    let best = fit("R0-L0-p(R1,CPE1)", 5, 1e-6);
    let duplicate = fit("L0-R0-p(R1,CPE1)", 5, 1e-6);
    let next = fit("R0-p(R1,CPE1)", 4, 1e-2);
    let worst = fit("R0-p(R1,C1)", 3, 1e-1);
    let candidates = [
        Candidate {
            name: "best",
            fit: &best,
        },
        Candidate {
            name: "duplicate",
            fit: &duplicate,
        },
        Candidate {
            name: "next",
            fit: &next,
        },
        Candidate {
            name: "worst",
            fit: &worst,
        },
    ];
    let ranked = rank_candidates(&candidates, false, PARSIMONY_DELTA_AICC);

    assert_eq!(
        ranked.len(),
        3,
        "the duplicate must not be counted: {ranked:?}"
    );
    assert_eq!(ranked[0].name, "best");
    assert_eq!(
        ranked[1].name, "next",
        "the next distinct candidate moves up"
    );

    let mut signatures: Vec<String> = ranked
        .iter()
        .map(|candidate| {
            let circuit: eis_core::Circuit = candidate.circuit.parse().expect("valid");
            eis_core::commutative_signature(&circuit.root)
        })
        .collect();
    let total = signatures.len();
    signatures.sort();
    signatures.dedup();
    assert_eq!(signatures.len(), total, "every ranked circuit is distinct");
}

#[test]
fn the_weights_are_renormalised_after_the_collapse() {
    let best = fit("R0-L0-p(R1,CPE1)", 5, 1e-6);
    let duplicate = fit("L0-R0-p(R1,CPE1)", 5, 1e-6);
    let next = fit("R0-p(R1,CPE1)", 4, 1e-3);
    let candidates = [
        Candidate {
            name: "best",
            fit: &best,
        },
        Candidate {
            name: "duplicate",
            fit: &duplicate,
        },
        Candidate {
            name: "next",
            fit: &next,
        },
    ];
    let ranked = rank_candidates(&candidates, false, PARSIMONY_DELTA_AICC);
    let sum: f64 = ranked.iter().map(|candidate| candidate.weight).sum();
    assert!((sum - 1.0).abs() < 1e-9, "weights sum to {sum}");
}

#[test]
fn a_single_candidate_is_untouched() {
    let only = fit("R0-p(R1,CPE1)", 4, 1e-6);
    let ranked = rank_candidates(
        &[Candidate {
            name: "only",
            fit: &only,
        }],
        false,
        PARSIMONY_DELTA_AICC,
    );
    assert_eq!(ranked.len(), 1);
    assert!((ranked[0].weight - 1.0).abs() < 1e-12);
}
