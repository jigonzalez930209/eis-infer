//! Integration tests of the identifiability policy in the decision layer
//!: the AICc winner's topology is reported when
//! its parameters are correlated, with the caveat and the identifiable
//! alternative named.

use eis_fit::decision::{decide, DecisionConfig, DecisionStatus};
use eis_fit::fitting::{FitResult, ParameterEstimate, ResidualPoint};
use eis_fit::stats::{rank_candidates, Candidate};

/// Minimal synthetic fit with explicit parameters and relative error.
fn fit(circuit: &str, values: &[f64], relative_rmse: f64, converged: bool) -> FitResult {
    FitResult {
        circuit: circuit.to_string(),
        parameters: values
            .iter()
            .enumerate()
            .map(|(index, value)| ParameterEstimate {
                name: format!("P{index}"),
                value: *value,
                std_error: Some(0.01),
                ci95: Some((value * 0.98, value * 1.02)),
                identifiable: true,
                at_bound: false,
                correlated_with: Vec::new(),
            })
            .collect(),
        converged,
        stalled: false,
        evaluations: 0,
        iterations: 0,
        rss: 1e-6,
        rmse: 1e-3,
        relative_rmse,
        residuals: (0..20)
            .map(|index| ResidualPoint {
                frequency_hz: (index + 1) as f64,
                residual_re: 0.0,
                residual_im: 0.0,
                relative: relative_rmse,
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
fn the_winner_topology_is_reported_when_its_parameters_are_correlated() {
    // the AICc winner is much better but its parameters are not
    // identifiable, while a worse candidate is. The topology is the
    // scientific answer; the parameter values are the metrological part.
    let mut winner = fit("R0-p(R1,CPE1)", &[5.0, 90.0, 3e-4, 0.8], 0.01, true);
    for parameter in &mut winner.parameters {
        parameter.identifiable = false;
    }
    // The winner fits far better (the AICc is what ranks the candidates).
    winner.rss = 1e-9;
    let alternative = fit("R0-p(R1,C1)", &[5.0, 90.0, 3e-4], 0.05, true);
    let ranked = rank_candidates(
        &[
            Candidate {
                name: "winner",
                fit: &winner,
            },
            Candidate {
                name: "alt",
                fit: &alternative,
            },
        ],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let decision = decide(&ranked, &DecisionConfig::default());
    assert_eq!(decision.status, DecisionStatus::Qualified, "{decision:?}");
    assert!(!decision.abstain);
    // The winner's topology is reported, not the worse identifiable model.
    assert_eq!(decision.selected.as_deref(), Some("winner"), "{decision:?}");
    let caveat = decision
        .warnings
        .iter()
        .find(|warning| warning.contains("non-identifiable"))
        .expect("the caveat is reported");
    assert!(caveat.contains("topology is selected"), "{caveat}");
    // The identifiable alternative is named, so the operator knows which
    // model's parameters can be quoted.
    assert!(caveat.contains("'alt'"), "{caveat}");
    assert!(decision
        .recommended_actions
        .iter()
        .any(|action| action.contains("extend the frequency range")));
}

#[test]
fn a_correlated_winner_with_a_poor_fit_keeps_the_identifiable_candidate() {
    // The topology rule does not rescue a poor fit: when the winner's own fit is outside
    // the acceptance threshold, the identifiable candidate is selected and
    // the rejection rules apply as before.
    let mut winner = fit("R0-p(R1,CPE1)", &[5.0, 90.0, 3e-4, 0.8], 0.5, true);
    for parameter in &mut winner.parameters {
        parameter.identifiable = false;
    }
    winner.rss = 1e-9;
    let alternative = fit("R0-p(R1,C1)", &[5.0, 90.0, 3e-4], 0.05, true);
    let ranked = rank_candidates(
        &[
            Candidate {
                name: "winner",
                fit: &winner,
            },
            Candidate {
                name: "alt",
                fit: &alternative,
            },
        ],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let decision = decide(&ranked, &DecisionConfig::default());
    assert_eq!(decision.selected.as_deref(), Some("alt"), "{decision:?}");
}
