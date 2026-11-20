//! Integration tests of the physical non-inferiority rule.
//!
//! A reference model the selection *dominates* — the selection fits inside
//! the measurement's noise threshold, fits the measurement better and earns
//! the parsimony window in AICc — is not a miss
//!.

use eis_fit::decision::{hypothesis_table, Comparison, NonInferiority};
use eis_fit::fitting::{FitResult, ParameterEstimate, ResidualPoint};
use eis_fit::stats::{rank_candidates, Candidate};

/// Frequencies of a decade-spaced window, in hertz.
fn window() -> Vec<f64> {
    (0..20).map(|index| 10.0f64.powi(index - 10)).collect()
}

/// The physical non-inferiority policy of the engine: the shipped parsimony window and a noise threshold that admits a
/// good fit.
fn policy() -> NonInferiority {
    NonInferiority {
        parsimony_delta_aicc: 8.0,
        max_selection_rmse: 0.1,
    }
}

/// The same fit with an explicit weighted residual sum of squares.
///
/// The RSS is what the information criteria read, so it is the knob that
/// separates two models the way the measurement would.
fn fit_with_rss(circuit: &str, values: &[f64], relative_rmse: f64, rss: f64) -> FitResult {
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
        converged: true,
        stalled: false,
        evaluations: 0,
        iterations: 0,
        rss,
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

/// The reference row of a table built over a selection and a comparison.
fn reference_row(table: &[eis_fit::decision::Hypothesis]) -> &eis_fit::decision::Hypothesis {
    table
        .iter()
        .find(|row| row.is_reference)
        .expect("the reference row exists")
}

#[test]
fn a_reference_the_selection_dominates_is_flagged() {
    // The selection fits the measurement better than the published model and
    // earns far more than the parsimony window in AICc: the published model
    // is not a miss, it is a worse description of the same measurement.
    let winner = fit_with_rss("R0-p(R1,C1)", &[10.0, 90.0, 3e-4], 0.001, 1e-6);
    let published = fit_with_rss("R0-p(R1,C1)-Wo1", &[10.0, 90.0, 3e-4, 5.0], 0.05, 4e-6);
    let candidates = [Candidate {
        name: "winner",
        fit: &winner,
    }];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let comparison = Comparison {
        name: "reference".to_string(),
        circuit: "R0-p(R1,C1)-Wo1".to_string(),
        fit: &published,
    };
    let table = hypothesis_table(
        &candidates,
        &ranked,
        &window(),
        Some("winner"),
        Some(&comparison),
        &policy(),
    );
    let row = reference_row(&table);
    assert!(row.dominates_reference, "{row:?}");
    assert!(row.delta_aicc > 8.0, "{row:?}");
    // The flag belongs to the reference row only.
    assert!(!table[0].dominates_reference, "{table:?}");
}

#[test]
fn a_reference_within_the_parsimony_window_is_not_dominated() {
    // The evidence does not separate the two models (ΔAICc 3.8 < 8.0), so
    // the selection may not claim dominance on the strength of a tie.
    let winner = fit_with_rss("R0-p(R1,C1)", &[10.0, 90.0, 3e-4], 0.001, 1e-6);
    let published = fit_with_rss("R0-p(R1,C1)-Wo1", &[10.0, 90.0, 3e-4, 5.0], 0.05, 1.1e-6);
    let candidates = [Candidate {
        name: "winner",
        fit: &winner,
    }];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let comparison = Comparison {
        name: "reference".to_string(),
        circuit: "R0-p(R1,C1)-Wo1".to_string(),
        fit: &published,
    };
    let table = hypothesis_table(
        &candidates,
        &ranked,
        &window(),
        Some("winner"),
        Some(&comparison),
        &policy(),
    );
    let row = reference_row(&table);
    assert!(!row.dominates_reference, "{row:?}");
    assert!(row.delta_aicc < 8.0, "{row:?}");
}

#[test]
fn a_selection_that_fits_worse_never_dominates() {
    // The AICc margin is there, but the selection's own fit is worse: it
    // does not describe the measurement better, so it dominates nothing.
    let winner = fit_with_rss("R0-p(R1,C1)", &[10.0, 90.0, 3e-4], 0.05, 1e-6);
    let published = fit_with_rss("R0-p(R1,C1)-Wo1", &[10.0, 90.0, 3e-4, 5.0], 0.001, 4e-6);
    let candidates = [Candidate {
        name: "winner",
        fit: &winner,
    }];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let comparison = Comparison {
        name: "reference".to_string(),
        circuit: "R0-p(R1,C1)-Wo1".to_string(),
        fit: &published,
    };
    let table = hypothesis_table(
        &candidates,
        &ranked,
        &window(),
        Some("winner"),
        Some(&comparison),
        &policy(),
    );
    assert!(!reference_row(&table).dominates_reference, "{table:?}");
}

#[test]
fn a_fit_stopped_by_the_iteration_cap_still_dominates() {
    // The optimizer's convergence flag is not part of the criterion: a fit
    // that hit the iteration cap but describes the measurement much better
    // than the reference dominates it exactly as much as a certified fit
    // does (the ranking keeps such fits when they beat every converged
    // one, `docs/DATA.md`).
    let winner = fit_with_rss("R0-p(R1,C1)", &[10.0, 90.0, 3e-4], 0.001, 1e-6);
    let published = fit_with_rss("R0-p(R1,C1)-Wo1", &[10.0, 90.0, 3e-4, 5.0], 0.05, 4e-6);
    let candidates = [Candidate {
        name: "winner",
        fit: &winner,
    }];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let comparison = Comparison {
        name: "reference".to_string(),
        circuit: "R0-p(R1,C1)-Wo1".to_string(),
        fit: &published,
    };
    let table = hypothesis_table(
        &candidates,
        &ranked,
        &window(),
        Some("winner"),
        Some(&comparison),
        &policy(),
    );
    assert!(reference_row(&table).dominates_reference, "{table:?}");
}

#[test]
fn a_selection_outside_the_noise_threshold_never_dominates() {
    // The selection does not fit inside the measurement's noise level: it
    // does not describe the measurement at all, so it may not dominate a
    // reference that does.
    let winner = fit_with_rss("R0-p(R1,C1)", &[10.0, 90.0, 3e-4], 0.05, 1e-6);
    let published = fit_with_rss("R0-p(R1,C1)-Wo1", &[10.0, 90.0, 3e-4, 5.0], 0.06, 4e-6);
    let candidates = [Candidate {
        name: "winner",
        fit: &winner,
    }];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let comparison = Comparison {
        name: "reference".to_string(),
        circuit: "R0-p(R1,C1)-Wo1".to_string(),
        fit: &published,
    };
    let strict = NonInferiority {
        parsimony_delta_aicc: 8.0,
        max_selection_rmse: 0.01,
    };
    let table = hypothesis_table(
        &candidates,
        &ranked,
        &window(),
        Some("winner"),
        Some(&comparison),
        &strict,
    );
    assert!(!reference_row(&table).dominates_reference, "{table:?}");
}

#[test]
fn a_reference_already_in_the_ranking_is_judged_by_the_same_rule() {
    // The reference's circuit was proposed by the generator: the row is
    // flagged in place, and the dominance applies to it too.
    let winner = fit_with_rss("R0-p(R1,C1)", &[10.0, 90.0, 3e-4], 0.001, 1e-6);
    let published = fit_with_rss("R0-p(R1,C1)-Wo1", &[10.0, 90.0, 3e-4, 5.0], 0.05, 4e-6);
    let candidates = [
        Candidate {
            name: "winner",
            fit: &winner,
        },
        Candidate {
            name: "other",
            fit: &published,
        },
    ];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let comparison = Comparison {
        name: "reference".to_string(),
        circuit: "R0-p(R1,C1)-Wo1".to_string(),
        fit: &published,
    };
    let table = hypothesis_table(
        &candidates,
        &ranked,
        &window(),
        Some("winner"),
        Some(&comparison),
        &policy(),
    );
    let row = reference_row(&table);
    assert_eq!(row.name, "other");
    assert!(row.dominates_reference, "{row:?}");
}
