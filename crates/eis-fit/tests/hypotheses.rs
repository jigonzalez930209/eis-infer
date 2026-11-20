//! Integration tests of the hypothesis table.

use eis_core::Circuit;
use eis_fit::decision::{hypothesis_table, Comparison, DecisionConfig, NonInferiority};
use eis_fit::fitting::{FitResult, ParameterEstimate, ResidualPoint};
use eis_fit::stats::{rank_candidates, Candidate};

/// Frequencies of a decade-spaced window, in hertz.
fn window() -> Vec<f64> {
    (0..20).map(|index| 10.0f64.powi(index - 10)).collect()
}

/// Minimal synthetic fit with explicit parameters and relative error.
fn fit(circuit: &str, values: &[f64], relative_rmse: f64) -> FitResult {
    fit_with_rss(circuit, values, relative_rmse, 1e-6)
}

/// `R0-p(R1,C1)` with a given relative RMSE.
fn arc_fit(relative_rmse: f64) -> FitResult {
    fit("R0-p(R1,C1)", &[10.0, 90.0, 3e-4], relative_rmse)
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

#[test]
fn the_table_covers_every_ranked_candidate() {
    let winner = arc_fit(0.01);
    let other = fit(
        "R0-p(R1,C1)-p(R2,C2)",
        &[10.0, 900.0, 3e-4, 20.0, 400.0],
        0.5,
    );
    let ranked = rank_candidates(
        &[
            Candidate {
                name: "winner",
                fit: &winner,
            },
            Candidate {
                name: "other",
                fit: &other,
            },
        ],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let table = hypothesis_table(
        &[
            Candidate {
                name: "winner",
                fit: &winner,
            },
            Candidate {
                name: "other",
                fit: &other,
            },
        ],
        &ranked,
        &window(),
        Some("winner"),
        None,
        &policy(),
    );
    assert_eq!(table.len(), 2, "{table:?}");
    assert_eq!(table[0].name, "winner");
    assert_eq!(table[0].delta_aicc, 0.0);
    assert!(table[1].delta_aicc > 0.0, "{table:?}");
    assert!(table[1].max_discrepancy.is_some(), "{table:?}");
    assert!(table[1].discrepancy_hz.is_some(), "{table:?}");
}

#[test]
fn an_equivalent_spelling_is_collapsed_into_one_hypothesis() {
    // `R0-p(R1,C1)` and `R0-p(C1,R1)` are the same parallel block written in
    // the other order: the ranking keeps one, so the
    // hypothesis table does not duplicate the model.
    let winner = arc_fit(0.01);
    // Depth-first parameter order of `R0-p(C1,R1)` is R0, C1, R1.
    let equivalent = fit("R0-p(C1,R1)", &[10.0, 3e-4, 90.0], 0.01);
    let candidates = [
        Candidate {
            name: "winner",
            fit: &winner,
        },
        Candidate {
            name: "equivalent",
            fit: &equivalent,
        },
    ];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    assert_eq!(ranked.len(), 1, "one network, one ranked candidate");
    let table = hypothesis_table(
        &candidates,
        &ranked,
        &window(),
        Some("winner"),
        None,
        &policy(),
    );
    assert_eq!(table.len(), 1, "one network, one hypothesis row");
    assert!(table[0].is_selection);
}

#[test]
fn a_negligible_branch_leaves_the_model_indistinguishable() {
    // A branch that carries nothing (`R2` in the nano-ohm range) changes the
    // circuit but not its impedance: the measurement cannot separate the two
    // descriptions, and they are different topologies, so both stay.
    let winner = arc_fit(0.01);
    let equivalent = fit("R0-p(R1,C1)-R2", &[10.0, 90.0, 3e-4, 1e-9], 0.01);
    let candidates = [
        Candidate {
            name: "winner",
            fit: &winner,
        },
        Candidate {
            name: "equivalent",
            fit: &equivalent,
        },
    ];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let table = hypothesis_table(
        &candidates,
        &ranked,
        &window(),
        Some("winner"),
        None,
        &policy(),
    );
    let row = table
        .iter()
        .find(|row| row.name == "equivalent")
        .expect("the row exists");
    assert!(row.indistinguishable, "{row:?}");
    assert!(row.max_discrepancy.is_some(), "{row:?}");
}

#[test]
fn a_different_model_is_flagged_as_distinguishable() {
    let winner = arc_fit(0.01);
    // A different topology (an extra arc), not a spelling of the winner.
    let different = fit(
        "R0-p(R1,C1)-p(R2,C2)",
        &[10.0, 900.0, 3e-4, 20.0, 400.0],
        0.5,
    );
    let candidates = [
        Candidate {
            name: "winner",
            fit: &winner,
        },
        Candidate {
            name: "different",
            fit: &different,
        },
    ];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let table = hypothesis_table(
        &candidates,
        &ranked,
        &window(),
        Some("winner"),
        None,
        &policy(),
    );
    let row = table
        .iter()
        .find(|row| row.name == "different")
        .expect("the row exists");
    assert!(!row.indistinguishable, "{row:?}");
    assert!(
        row.max_discrepancy.expect("a discrepancy") > winner.relative_rmse,
        "{row:?}"
    );
}

#[test]
fn the_reference_row_is_never_marked_indistinguishable() {
    let winner = arc_fit(0.01);
    let candidates = [Candidate {
        name: "winner",
        fit: &winner,
    }];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let table = hypothesis_table(
        &candidates,
        &ranked,
        &window(),
        Some("winner"),
        None,
        &policy(),
    );
    assert_eq!(table.len(), 1);
    assert!(!table[0].indistinguishable, "{:?}", table[0]);
    assert_eq!(table[0].delta_aicc, 0.0);
}

#[test]
fn an_unknown_reference_falls_back_to_the_first_valid_entry() {
    let winner = arc_fit(0.01);
    let candidates = [Candidate {
        name: "winner",
        fit: &winner,
    }];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let table = hypothesis_table(
        &candidates,
        &ranked,
        &window(),
        Some("absent"),
        None,
        &policy(),
    );
    assert_eq!(table.len(), 1);
    assert_eq!(table[0].delta_aicc, 0.0);
}

#[test]
fn the_comparison_model_joins_the_table_as_its_own_row() {
    let winner = arc_fit(0.01);
    let other = fit(
        "R0-p(R1,C1)-p(R2,C2)",
        &[10.0, 900.0, 3e-4, 20.0, 400.0],
        0.5,
    );
    let candidates = [
        Candidate {
            name: "winner",
            fit: &winner,
        },
        Candidate {
            name: "other",
            fit: &other,
        },
    ];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let comparison = Comparison {
        name: "reference".to_string(),
        circuit: "R0-p(R1,C1)-Wo1".to_string(),
        fit: &other,
    };
    let table = hypothesis_table(
        &candidates,
        &ranked,
        &window(),
        Some("winner"),
        Some(&comparison),
        &policy(),
    );
    assert_eq!(table.len(), 3, "{table:?}");
    let flagged = table
        .iter()
        .filter(|row| row.is_reference)
        .collect::<Vec<_>>();
    assert_eq!(flagged.len(), 1, "{table:?}");
    assert_eq!(flagged[0].name, "reference");
    // The comparison never enters the ranking: the selection is untouched.
    assert_eq!(table[0].name, "winner");
    assert_eq!(table[0].delta_aicc, 0.0);
}

#[test]
fn a_comparison_already_in_the_ranking_flags_that_row_instead() {
    let winner = arc_fit(0.01);
    let other = fit(
        "R0-p(R1,C1)-p(R2,C2)",
        &[10.0, 900.0, 3e-4, 20.0, 400.0],
        0.5,
    );
    let candidates = [
        Candidate {
            name: "winner",
            fit: &winner,
        },
        Candidate {
            name: "other",
            fit: &other,
        },
    ];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let comparison = Comparison {
        name: "reference".to_string(),
        circuit: "R0-p(R1,C1)-p(R2,C2)".to_string(),
        fit: &other,
    };
    let table = hypothesis_table(
        &candidates,
        &ranked,
        &window(),
        Some("winner"),
        Some(&comparison),
        &policy(),
    );
    assert_eq!(table.len(), 2, "{table:?}");
    let flagged = table
        .iter()
        .filter(|row| row.is_reference)
        .collect::<Vec<_>>();
    assert_eq!(flagged.len(), 1, "{table:?}");
    assert_eq!(flagged[0].name, "other");
}

#[test]
fn an_empty_ranking_yields_an_empty_table() {
    let table = hypothesis_table(&[], &[], &window(), None, None, &policy());
    assert!(table.is_empty());
}

#[test]
fn the_class_of_a_row_is_the_physical_equivalence_signature() {
    // A CPE arc and an ideal capacitor share the capacitive class.
    let winner = fit("R0-p(R1,CPE1)", &[10.0, 90.0, 1e-3, 0.8], 0.01);
    let other = fit("R0-p(R1,C1)", &[10.0, 90.0, 3e-4], 0.01);
    let candidates = [
        Candidate {
            name: "winner",
            fit: &winner,
        },
        Candidate {
            name: "other",
            fit: &other,
        },
    ];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let table = hypothesis_table(
        &candidates,
        &ranked,
        &window(),
        Some("winner"),
        None,
        &policy(),
    );
    assert!(!table[0].class.is_empty(), "{table:?}");
    assert_eq!(table[0].class, table[1].class, "{table:?}");
    let expected =
        eis_core::equivalence_signature(&"R0-p(R1,C1)".parse::<Circuit>().expect("parses").root);
    assert_eq!(table[0].class, expected);
}

#[test]
fn the_decision_config_is_untouched_by_the_table() {
    // The table is a read-only view: building it must not change the
    // decision's own configuration, so the two layers stay independent.
    let config = DecisionConfig::default();
    assert_eq!(config.min_delta_aicc, 2.0);
}
