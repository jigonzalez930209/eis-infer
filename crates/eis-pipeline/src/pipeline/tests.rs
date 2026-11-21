//! Unit tests of the private orchestration helpers.
//!
//! Regressions covered here: ranking alignment after a failed fit, DRT block
//! bookkeeping in `data_ranges`, ML-veto evidence preservation, QC/Lin-KK
//! evidence combination, engine-extension truncation, initial-guess merging,
//! duplicate-name candidate resolution and the engine manifest.

use super::evidence::{apply_evidence, reject_ml_disagreement};
use super::helpers::initial_guesses;
use super::{selected_candidate_index, successful_pairs};
use crate::candidates::Candidate as ProposedCandidate;
use eis_core::{Circuit, ParameterOrder, Point, Spectrum};
use eis_fit::decision::{Decision, DecisionStatus, Hypothesis};
use eis_fit::fitting::FitResult;
use eis_fit::kk::{lin_kk, KkConfig, KkReport};
use eis_fit::quality::{assess, QualityConfig, QualityReport};
use eis_fit::stats::{ModelStatistics, RankedCandidate};

fn candidate(name: &str, code: &str) -> ProposedCandidate {
    ProposedCandidate {
        name: name.to_string(),
        circuit: code.parse::<Circuit>().expect("valid circuit"),
        ranges: Vec::new(),
        sources: Vec::new(),
    }
}

fn fit(code: &str) -> FitResult {
    FitResult {
        circuit: code.to_string(),
        parameters: Vec::new(),
        converged: true,
        stalled: false,
        evaluations: 1,
        iterations: 1,
        rss: 1.0,
        rmse: 0.1,
        relative_rmse: 0.1,
        residuals: Vec::new(),
        condition_estimate: None,
        covariance: None,
        warnings: Vec::new(),
        ranking_floor_relative: 0.0,
        effective_fraction: 1.0,
        nominal_small_sample: false,
        known_variance: false,
        floor_weight: 1.0,
    }
}

/// A valid ranked entry (never discarded).
fn ranked(name: &str, circuit: &str, identifiable: bool) -> RankedCandidate {
    RankedCandidate {
        name: name.to_string(),
        circuit: circuit.to_string(),
        statistics: ModelStatistics {
            observations: 20,
            parameters: 3,
            rss: 1.0,
            aic: 1.0,
            aicc: 1.0,
            bic: 1.0,
        },
        relative_rmse: 0.01,
        converged: true,
        identifiable,
        boundary_only: false,
        worst_relative_error: None,
        weight: 1.0,
        discarded: None,
    }
}

/// A simulated spectrum valid for the QC, Lin-KK and range helpers.
pub(super) fn test_spectrum() -> Spectrum {
    let circuit = "R0-p(R1,C1)".parse::<Circuit>().expect("valid circuit");
    let parameters = [10.0, 100.0, 1e-3];
    let points = (0..30)
        .map(|index| {
            let frequency_hz = 10f64.powf(-2.0 + 6.0 * index as f64 / 29.0);
            let impedance = circuit.impedance(frequency_hz, &parameters);
            Point {
                frequency_hz,
                z_re: impedance.re,
                z_im: impedance.im,
            }
        })
        .collect::<Vec<_>>();
    Spectrum::new(points).expect("valid spectrum")
}

/// A QC report with the given fitting usability flag.
fn quality_report(usable_for_fitting: bool) -> QualityReport {
    let mut report = assess(&test_spectrum(), &QualityConfig::default());
    report.usable_for_fitting = usable_for_fitting;
    report
}

/// A Lin-KK report whose status is forced to `status`.
fn kk_report(status: &str) -> KkReport {
    let mut report = lin_kk(&test_spectrum(), &KkConfig::default()).expect("Lin-KK runs");
    report.status = status.to_string();
    report
}

fn valid_decision() -> Decision {
    Decision {
        status: DecisionStatus::Valid,
        abstain: false,
        reason: None,
        selected: Some("rc".to_string()),
        selected_circuit: Some("R0-p(R1,C1)".to_string()),
        recommended_actions: Vec::new(),
        warnings: Vec::new(),
        equivalent_variants: Vec::new(),
        active_frequencies: Vec::new(),
        evidence_band: None,
        frequency_directive: None,
        hypotheses: Vec::new(),
    }
}

#[test]
fn pairing_stays_aligned_after_a_failed_fit() {
    let candidates = vec![
        candidate("a", "R0-p(R1,CPE1)"),
        candidate("b", "R0-p(R1,C1)"),
        candidate("c", "R0-L0-p(R1,CPE1)"),
    ];
    let fits = vec![
        Some(fit("R0-p(R1,CPE1)")),
        None,
        Some(fit("R0-L0-p(R1,CPE1)")),
    ];
    let pairs = successful_pairs(&candidates, &fits);
    assert_eq!(pairs.len(), 2);
    assert_eq!(pairs[0].name, "a");
    assert_eq!(pairs[0].fit.circuit, "R0-p(R1,CPE1)");
    assert_eq!(pairs[1].name, "c");
    assert_eq!(pairs[1].fit.circuit, "R0-L0-p(R1,CPE1)");
}

#[test]
fn pairing_is_empty_when_every_fit_fails() {
    let candidates = vec![
        candidate("a", "R0-p(R1,CPE1)"),
        candidate("b", "R0-p(R1,C1)"),
    ];
    let fits = vec![None, None];
    assert!(successful_pairs(&candidates, &fits).is_empty());
}

#[test]
fn ml_veto_preserves_physics_evidence() {
    let decision = Decision {
        status: DecisionStatus::Qualified,
        abstain: false,
        reason: Some("qualified decision with 1 warning(s)".to_string()),
        selected: Some("zarc".to_string()),
        selected_circuit: Some("R0-p(R1,CPE1)".to_string()),
        recommended_actions: vec!["measure the suggested active frequencies".to_string()],
        warnings: vec!["statistically tied hypotheses".to_string()],
        equivalent_variants: vec!["zarc_w".to_string(), "zarc_wo".to_string()],
        active_frequencies: vec![1.0, 10.0],
        evidence_band: Some(eis_fit::decision::EvidenceBand::Ambiguous),
        frequency_directive: None,
        hypotheses: Vec::new(),
    };
    let vetoed = reject_ml_disagreement(decision);
    assert_eq!(vetoed.status, DecisionStatus::Rejected);
    assert!(vetoed.abstain);
    assert_eq!(vetoed.selected, None);
    assert!(vetoed
        .warnings
        .iter()
        .any(|w| w == "statistically tied hypotheses"));
    assert!(vetoed
        .warnings
        .iter()
        .any(|w| w.contains("strong disagreement")));
    assert!(vetoed
        .recommended_actions
        .iter()
        .any(|action| action == "measure the suggested active frequencies"));
    assert!(vetoed
        .recommended_actions
        .iter()
        .any(|action| action.contains("collect replicates")));
    assert_eq!(vetoed.active_frequencies, vec![1.0, 10.0]);
    assert!(vetoed
        .reason
        .as_deref()
        .unwrap_or_default()
        .contains("strong disagreement"));
}

#[test]
fn the_ml_veto_keeps_the_hypothesis_table() {
    // A rejection is exactly when the operator needs to see the table: what
    // was tried and how far each alternative was from the selection.
    let hypothesis = Hypothesis {
        name: "zarc".to_string(),
        circuit: "R0-p(R1,CPE1)".to_string(),
        class: "s(R-p(R,C))".to_string(),
        delta_aicc: 0.0,
        weight: 1.0,
        relative_rmse: 0.01,
        parameters: 4,
        identifiable: true,
        converged: true,
        discarded: None,
        max_discrepancy: Some(0.0),
        discrepancy_hz: Some(1.0),
        indistinguishable: false,
        is_reference: false,
        is_selection: true,
        dominates_reference: false,
    };
    let decision = Decision {
        status: DecisionStatus::Qualified,
        abstain: false,
        reason: Some("qualified decision with 1 warning(s)".to_string()),
        selected: Some("zarc".to_string()),
        selected_circuit: Some("R0-p(R1,CPE1)".to_string()),
        recommended_actions: Vec::new(),
        warnings: vec!["statistically tied hypotheses".to_string()],
        equivalent_variants: vec!["zarc_w".to_string()],
        active_frequencies: vec![1.0],
        evidence_band: Some(eis_fit::decision::EvidenceBand::Ambiguous),
        frequency_directive: None,
        hypotheses: vec![hypothesis.clone()],
    };
    let vetoed = reject_ml_disagreement(decision);
    assert_eq!(vetoed.hypotheses, vec![hypothesis]);
}

#[test]
fn apply_evidence_rejects_unusable_quality() {
    let unusable = quality_report(false);
    let passing = kk_report("pass");
    let decision = apply_evidence(valid_decision(), &unusable, &passing, None);
    assert_eq!(decision.status, DecisionStatus::Rejected);
    assert!(decision.abstain);
    assert_eq!(decision.selected, None);
    assert!(decision
        .reason
        .as_deref()
        .unwrap_or_default()
        .contains("quality control"));
    assert!(!decision.recommended_actions.is_empty());
    assert!(decision
        .warnings
        .iter()
        .any(|w| w.contains("quality control")));
}

#[test]
fn apply_evidence_rejects_failed_lin_kk() {
    let usable = quality_report(true);
    let failing = kk_report("fail");
    let decision = apply_evidence(valid_decision(), &usable, &failing, None);
    assert_eq!(decision.status, DecisionStatus::Rejected);
    assert!(decision.abstain);
    assert!(decision
        .reason
        .as_deref()
        .unwrap_or_default()
        .contains("Lin-KK"));
    assert!(!decision.recommended_actions.is_empty());
}

#[test]
fn apply_evidence_keeps_a_decision_without_failures() {
    let decision = valid_decision();
    let usable = quality_report(true);
    let passing = kk_report("pass");
    let conditional = kk_report("conditional_pass");
    assert_eq!(
        apply_evidence(decision.clone(), &usable, &passing, None),
        decision
    );
    assert_eq!(
        apply_evidence(decision.clone(), &usable, &conditional, None),
        decision
    );
}

#[test]
fn initial_guesses_start_with_the_data_guess() {
    let data = ParameterOrder::from_values(vec![1.0, 2.0]);
    let user = vec![
        ParameterOrder::from_values(vec![3.0, 4.0]),
        ParameterOrder::from_values(vec![5.0, 6.0]),
    ];
    let guesses = initial_guesses(data.clone(), &user);
    assert_eq!(guesses.len(), 3);
    assert_eq!(guesses[0], data);
    assert_eq!(guesses[1], user[0]);
    assert_eq!(guesses[2], user[1]);
}

#[test]
fn selected_candidate_index_disambiguates_duplicate_names() {
    let candidates = vec![
        candidate("dup", "R0-p(R1,CPE1)"),
        candidate("dup", "R0-p(R1,CPE1)-p(R2,CPE2)"),
        candidate("solo", "R0-p(R1,C1)"),
    ];
    let ranked = vec![
        ranked("dup", "R0-p(R1,CPE1)", false),
        ranked("dup", "R0-p(R1,CPE1)-p(R2,CPE2)", true),
    ];
    assert_eq!(
        selected_candidate_index(&ranked, &candidates, "dup", None),
        Some(1),
        "the identifiable ranked entry pins the circuit"
    );
    assert_eq!(
        selected_candidate_index(&ranked, &candidates, "missing", None),
        None
    );
    // The decision carries the selected circuit: it wins over the
    // name-based rule, so the report, the ML veto and the uncertainty
    // analysis always target the model the decision chose.
    assert_eq!(
        selected_candidate_index(&ranked, &candidates, "dup", Some("R0-p(R1,CPE1)"),),
        Some(0),
        "the selected circuit pins the model"
    );
}

#[test]
fn selected_ranked_entry_prefers_the_selected_circuit() {
    let ranked = vec![
        ranked("dup", "R0-p(R1,CPE1)", false),
        ranked("dup", "R0-p(R1,CPE1)-p(R2,CPE2)", true),
    ];
    let entry = crate::report::selected_ranked_entry(&ranked, Some("dup"), Some("R0-p(R1,CPE1)"))
        .expect("entry");
    assert_eq!(entry.circuit, "R0-p(R1,CPE1)");
}

#[test]
fn selected_ranked_entry_prefers_the_identifiable_candidate() {
    let ranked = vec![
        ranked("dup", "R0-p(R1,CPE1)", false),
        ranked("dup", "R0-p(R1,CPE1)-p(R2,CPE2)", true),
    ];
    let selected = crate::report::selected_ranked_entry(&ranked, Some("dup"), None);
    let entry = selected.expect("entry");
    assert_eq!(entry.circuit, "R0-p(R1,CPE1)-p(R2,CPE2)");
    let none = crate::report::selected_ranked_entry(&ranked, None, None);
    assert!(none.is_none());
    let absent = crate::report::selected_ranked_entry(&ranked, Some("missing"), None);
    assert!(absent.is_none());
}

#[test]
fn a_declared_instrument_accuracy_keeps_a_clean_measurement_measured() {
    use super::accuracy::measured_at_declared_accuracy;
    // A residual still falling with the ladder, far above the scale no
    // instrument reaches: noise-free by the decay rule only.
    let mut report = kk_report("pass");
    report.noise_free = true;
    report.relative_rms = 2e-4;
    let mut undeclared = report.clone();
    assert!(!measured_at_declared_accuracy(
        &mut undeclared,
        0.0,
        Some(2e-4)
    ));
    assert!(undeclared.noise_free);
    // A ladder-level stochastic error is a model-generated spectrum.
    let mut exact = report.clone();
    assert!(!measured_at_declared_accuracy(
        &mut exact,
        0.003,
        Some(4e-6)
    ));
    assert!(exact.noise_free);
    assert!(measured_at_declared_accuracy(
        &mut report,
        0.003,
        Some(2e-4)
    ));
    assert!(!report.noise_free);
}

#[test]
fn a_residual_no_instrument_reaches_stays_noise_free() {
    use super::accuracy::measured_at_declared_accuracy;
    let mut report = kk_report("pass");
    report.noise_free = true;
    report.relative_rms = 1e-7;
    assert!(!measured_at_declared_accuracy(
        &mut report,
        0.003,
        Some(2e-4)
    ));
    assert!(report.noise_free);
}

fn band(structured: f64) -> eis_fit::kk::ErrorBand {
    eis_fit::kk::ErrorBand {
        stochastic: 1e-4,
        structured,
        rms: structured,
    }
}

/// A report with correlated residuals whose structured error is `low` in the
/// low band and 0.001 elsewhere.
fn correlated_report(low: f64) -> KkReport {
    let mut report = kk_report("pass");
    report.noise_free = false;
    report.sweep_drift = false;
    report.residual_runs_z = Some(-4.0);
    report.error_profile = Some(eis_fit::kk::ErrorProfile {
        model_parameters: 10,
        stochastic: 1e-4,
        structured: 0.001_f64.max(low),
        high: band(0.001),
        mid: band(0.001),
        low: band(low),
        points: Vec::new(),
    });
    report
}

#[test]
fn correlated_bias_below_the_declared_accuracy_is_sub_instrument() {
    use eis_fit::kk::KkValidity;
    let report = correlated_report(0.002);
    assert_eq!(
        KkValidity::grade(&report, 0.003),
        KkValidity::SubInstrumentBias
    );
    // No accuracy declared (model-generated data): the correlation stands.
    assert_eq!(KkValidity::grade(&report, 0.0), KkValidity::Correlated);
    // One band above the accuracy is enough to keep it correlated.
    assert_eq!(
        KkValidity::grade(&correlated_report(0.005), 0.003),
        KkValidity::Correlated
    );
}

#[test]
fn the_validity_grade_orders_inconsistency_first() {
    use eis_fit::kk::KkValidity;
    let mut report = correlated_report(0.002);
    report.status = "fail".to_string();
    assert_eq!(KkValidity::grade(&report, 0.003), KkValidity::Inconsistent);
    let mut report = correlated_report(0.002);
    report.residual_runs_z = Some(0.5);
    assert_eq!(KkValidity::grade(&report, 0.003), KkValidity::Independent);
    let mut report = correlated_report(0.002);
    report.noise_free = true;
    assert_eq!(KkValidity::grade(&report, 0.003), KkValidity::NoiseFree);
}
