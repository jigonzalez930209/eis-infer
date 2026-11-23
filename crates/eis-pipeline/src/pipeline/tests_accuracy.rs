//! Instrument-accuracy parsimony (`pipeline::accuracy`).

use super::accuracy::{all_candidates_active, reduce_all_within, reduce_within};
use eis_fit::stats::ModelStatistics;
use eis_fit::stats::RankedCandidate;

fn entry(circuit: &str, parameters: usize, aicc: f64, rmse: f64) -> RankedCandidate {
    RankedCandidate {
        name: circuit.to_string(),
        circuit: circuit.to_string(),
        statistics: ModelStatistics {
            observations: 120,
            parameters,
            rss: 0.0,
            aic: aicc,
            aicc,
            bic: aicc,
        },
        relative_rmse: rmse,
        converged: true,
        identifiable: true,
        boundary_only: false,
        worst_relative_error: None,
        weight: 0.0,
        discarded: None,
    }
}

fn ranking() -> Vec<RankedCandidate> {
    vec![
        entry("L0-R0-p(R1,CPE1)-p(R2,CPE2)", 8, -1066.0, 4.0e-4),
        entry("L0-R0-p(R1,CPE1)", 5, -1036.0, 5.2e-4),
        entry("R0-p(CPE1,R1-G1)", 6, -1030.0, 6.0e-4),
        entry("R0-p(R1,CPE1)", 4, -950.0, 1.0e-3),
        entry("R0-p(R1,C1)", 3, -880.0, 1.8e-3),
    ]
}

#[test]
fn the_simplest_submodel_within_the_accuracy_leads() {
    let mut ranked = ranking();
    let selection = reduce_within(&mut ranked, 0.003).expect("a submodel fits within 0.3 %");
    assert_eq!(selection.circuit, "R0-p(R1,C1)");
    assert_eq!(selection.aicc_winner, "L0-R0-p(R1,CPE1)-p(R2,CPE2)");
    assert_eq!(ranked[0].circuit, "R0-p(R1,C1)");
    assert_eq!(ranked[1].circuit, "L0-R0-p(R1,CPE1)-p(R2,CPE2)");
    assert_eq!(ranked.len(), 5);
}

#[test]
fn a_tighter_accuracy_keeps_more_structure() {
    let mut ranked = ranking();
    let selection = reduce_within(&mut ranked, 0.0012).expect("R0-p(R1,CPE1) fits within 0.12 %");
    assert_eq!(selection.circuit, "R0-p(R1,CPE1)");
}

#[test]
fn a_non_nested_model_is_never_selected() {
    let mut ranked = vec![
        entry("L0-R0-p(R1,CPE1)-p(R2,CPE2)", 8, -1066.0, 4.0e-4),
        entry("R0-p(CPE1,R1-G1)", 6, -1030.0, 6.0e-4),
    ];
    assert!(reduce_within(&mut ranked, 0.003).is_none());
    assert_eq!(ranked[0].circuit, "L0-R0-p(R1,CPE1)-p(R2,CPE2)");
}

#[test]
fn a_submodel_without_the_series_resistance_is_never_selected() {
    let mut ranked = vec![
        entry("R0-p(R1,CPE1)-G1", 6, -900.0, 2.0e-4),
        entry("p(R0,C0)-G0", 4, -880.0, 9.0e-4),
        entry("R0-p(R1,CPE1)", 4, -860.0, 1.5e-3),
    ];
    let selection = reduce_within(&mut ranked, 0.003).expect("R0-p(R1,CPE1) fits");
    assert_eq!(selection.circuit, "R0-p(R1,CPE1)");
}

#[test]
fn ideal_elements_break_a_tie_in_parameters() {
    let mut ranked = vec![
        entry("L0-R0-p(R1,CPE1)-p(R2,CPE2)", 8, -1066.0, 4.0e-4),
        entry("R0-p(R1,CPE1)", 4, -1040.0, 6.0e-4),
        entry("L0-R0-p(R1,C1)", 4, -1030.0, 9.0e-4),
    ];
    let selection = reduce_within(&mut ranked, 0.003).expect("both fit");
    assert_eq!(selection.circuit, "L0-R0-p(R1,C1)");
}

#[test]
fn no_submodel_within_the_accuracy_changes_nothing() {
    let mut ranked = ranking();
    assert!(reduce_within(&mut ranked, 3.0e-4).is_none());
    assert_eq!(ranked[0].circuit, "L0-R0-p(R1,CPE1)-p(R2,CPE2)");
}

#[test]
fn the_mode_parts_switch_the_rule_and_the_reserve_independently() {
    use crate::config::{AccuracyParts, AnalysisConfig};
    // On by default at 0.003; 0 turns both parts off.
    let mut config = AnalysisConfig::default();
    assert_eq!(config.accuracy_rule(), 0.003);
    assert!(config.ideal_reserve());
    config.instrument_accuracy = 0.0;
    assert_eq!(config.accuracy_rule(), 0.0);
    assert!(!config.ideal_reserve());
    config.instrument_accuracy = 0.003;
    assert_eq!(config.accuracy_rule(), 0.003);
    assert!(config.ideal_reserve());
    config.accuracy_parts = AccuracyParts::Rule;
    assert_eq!(config.accuracy_rule(), 0.003);
    assert!(!config.ideal_reserve());
    config.accuracy_parts = AccuracyParts::Reserve;
    assert_eq!(config.accuracy_rule(), 0.0);
    assert!(config.ideal_reserve());
}

#[test]
fn the_all_candidates_scope_is_a_measured_data_policy() {
    assert!(!all_candidates_active(0.003));
    assert!(!all_candidates_active(0.009));
    assert!(all_candidates_active(0.01));
    assert!(all_candidates_active(0.12));
}

#[test]
fn the_all_candidates_scope_can_pick_a_non_nested_simpler_model() {
    let mut ranked = vec![
        entry("R0-p(R1,CPE1)-p(R2,CPE2)", 7, -1000.0, 5.0e-2),
        entry("R0-C1", 2, -800.0, 1.0e-1),
    ];
    let selection = reduce_all_within(&mut ranked, 0.12).expect("selection");
    assert_eq!(selection.circuit, "R0-C1");
    assert_eq!(ranked[0].circuit, "R0-C1");
}

#[test]
fn the_all_candidates_scope_leaves_an_already_simple_winner_alone() {
    let mut ranked = vec![
        entry("R0-C1", 2, -800.0, 1.0e-1),
        entry("R0-p(R1,C1)", 3, -700.0, 8.0e-2),
    ];
    assert!(reduce_all_within(&mut ranked, 0.12).is_none());
    assert_eq!(ranked[0].circuit, "R0-C1");
}
