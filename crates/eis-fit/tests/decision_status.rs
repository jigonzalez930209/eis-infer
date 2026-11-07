//! Integration tests of the graduated decision status.

use eis_core::Circuit;
use eis_fit::decision::{
    active_frequencies, decide, decide_with_noise, DecisionConfig, DecisionStatus,
};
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
    }
}

#[test]
fn poor_fit_is_rejected() {
    let bad = fit("R0-p(R1,C1)", &[5.0, 90.0, 3e-4], 0.5, true);
    let ranked = rank_candidates(
        &[Candidate {
            name: "bad",
            fit: &bad,
        }],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let decision = decide(&ranked, &DecisionConfig::default());
    assert_eq!(decision.status, DecisionStatus::Rejected, "{decision:?}");
    assert!(decision.abstain);
    assert!(decision.reason.is_some());
}

#[test]
fn marginal_fit_is_qualified() {
    let marginal = fit("R0-p(R1,C1)", &[5.0, 90.0, 3e-4], 0.08, true);
    let ranked = rank_candidates(
        &[Candidate {
            name: "m",
            fit: &marginal,
        }],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let decision = decide(&ranked, &DecisionConfig::default());
    assert_eq!(decision.status, DecisionStatus::Qualified, "{decision:?}");
    assert!(!decision.abstain);
    assert!(decision
        .warnings
        .iter()
        .any(|warning| warning.contains("marginal")));
}

#[test]
fn active_frequencies_pick_the_largest_difference() {
    let frequencies = (0..20)
        .map(|index| 1e-2 * 10f64.powf(7.0 * index as f64 / 19.0))
        .collect::<Vec<_>>();
    let a = fit("R0-p(R1,C1)", &[5.0, 90.0, 3e-4], 0.01, true);
    let b = fit("R0-p(R1,CPE1)", &[5.0, 90.0, 3e-4, 0.85], 0.01, true);
    let candidates = [
        Candidate { name: "a", fit: &a },
        Candidate { name: "b", fit: &b },
    ];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let suggested = active_frequencies(&candidates, &ranked, &frequencies, 3);
    assert_eq!(suggested.len(), 3);

    // Independent expectation: the three frequencies with the largest
    // |Z_a - Z_b|, recomputed with the core simulator.
    let circuit_a = "R0-p(R1,C1)".parse::<Circuit>().unwrap();
    let circuit_b = "R0-p(R1,CPE1)".parse::<Circuit>().unwrap();
    let mut differences = frequencies
        .iter()
        .map(|frequency| {
            let za = circuit_a.impedance(*frequency, &[5.0, 90.0, 3e-4]);
            let zb = circuit_b.impedance(*frequency, &[5.0, 90.0, 3e-4, 0.85]);
            (*frequency, (za - zb).norm())
        })
        .collect::<Vec<_>>();
    differences.sort_by(|a, b| b.1.total_cmp(&a.1));
    let expected = differences
        .iter()
        .take(3)
        .map(|(frequency, _)| *frequency)
        .collect::<Vec<_>>();
    assert_eq!(suggested, expected);
}

#[test]
fn non_converged_candidates_are_rejected() {
    let bad = fit("R0-p(R1,C1)", &[5.0, 90.0, 3e-4], 0.01, false);
    let ranked = rank_candidates(
        &[Candidate {
            name: "bad",
            fit: &bad,
        }],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let decision = decide(&ranked, &DecisionConfig::default());
    assert_eq!(decision.status, DecisionStatus::Rejected, "{decision:?}");
    assert!(decision
        .reason
        .as_deref()
        .is_some_and(|reason| reason.contains("convergent")));
}

/// Same synthetic fit with an explicit RSS (to tune the AICc difference).
fn fit_with_rss(circuit: &str, values: &[f64], rss: f64) -> FitResult {
    let mut result = fit(circuit, values, 0.01, true);
    result.rss = rss;
    result
}

#[test]
fn evidence_bands_follow_the_gate_thresholds() {
    use eis_fit::decision::{evidence_band, EvidenceBand};
    let config = DecisionConfig::default();
    assert_eq!(evidence_band(0.5, &config), EvidenceBand::Ambiguous);
    assert_eq!(evidence_band(1.99, &config), EvidenceBand::Ambiguous);
    assert_eq!(evidence_band(2.0, &config), EvidenceBand::Weak);
    assert_eq!(evidence_band(5.99, &config), EvidenceBand::Weak);
    assert_eq!(evidence_band(6.0, &config), EvidenceBand::Resolved);
    assert_eq!(evidence_band(20.0, &config), EvidenceBand::Resolved);
}

#[test]
fn frequency_directive_detects_a_low_frequency_discrepancy() {
    use eis_fit::decision::{frequency_directive, DiscrepancyLocation};
    let frequencies = (0..20)
        .map(|index| 1e-2 * 10f64.powf(7.0 * index as f64 / 19.0))
        .collect::<Vec<_>>();
    // A pure resistor and a blocking RC diverge toward low frequency, so the
    // maximum discrepancy sits below the measured window. The RSS values
    // offset the parameter-count penalty so the AICc difference stays inside
    // the ambiguous band (< 2).
    let a = fit_with_rss("R0", &[100.0], 1e-6);
    let b = fit_with_rss("R0-C1", &[100.0, 1e-3], 9.5e-7);
    let candidates = [
        Candidate { name: "a", fit: &a },
        Candidate { name: "b", fit: &b },
    ];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    let directive = frequency_directive(
        &candidates,
        &ranked,
        &frequencies,
        &DecisionConfig::default(),
    )
    .expect("ambiguous evidence yields a directive");
    assert_eq!(directive.location, DiscrepancyLocation::BelowWindow);
    let f_min = frequencies.first().copied().unwrap();
    assert!(
        directive.frequency_hz < f_min,
        "{} vs {f_min}",
        directive.frequency_hz
    );
    assert!(directive.message.contains("low frequency"));
    assert!(directive.delta_aicc < 2.0, "{}", directive.delta_aicc);
}

#[test]
fn frequency_directive_is_silent_when_evidence_is_resolved() {
    use eis_fit::decision::frequency_directive;
    let frequencies = (0..20)
        .map(|index| 1e-2 * 10f64.powf(7.0 * index as f64 / 19.0))
        .collect::<Vec<_>>();
    // A large AICc difference (better RSS) resolves the evidence: no
    // directive is emitted.
    let a = fit_with_rss("R0", &[100.0], 1e-6);
    let b = fit_with_rss("R0-C1", &[100.0, 1e-3], 1e-9);
    let candidates = [
        Candidate { name: "a", fit: &a },
        Candidate { name: "b", fit: &b },
    ];
    let ranked = rank_candidates(&candidates, false, eis_fit::stats::PARSIMONY_DELTA_AICC);
    assert!(frequency_directive(
        &candidates,
        &ranked,
        &frequencies,
        &DecisionConfig::default()
    )
    .is_none());
}

#[test]
fn equivalent_variants_are_reported_next_to_the_winner() {
    // The galeotti split (docs/DATA.md): three diffusion variants
    // of the same structural class are interchangeable at the fit's
    // resolution, so the decision lists the class beside the winner.
    let w1 = fit(
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1",
        &[1e-7, 5.0, 100.0, 1e-3, 0.8, 80.0, 1e-2, 0.9, 10.0],
        1e-3,
        true,
    );
    let wo = fit(
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)-Wo1",
        &[1e-7, 5.0, 100.0, 1e-3, 0.8, 80.0, 1e-2, 0.9, 10.0, 1.0],
        9e-4,
        true,
    );
    let ws = fit(
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)-Ws1",
        &[1e-7, 5.0, 100.0, 1e-3, 0.8, 80.0, 1e-2, 0.9, 10.0, 1.0],
        9.5e-4,
        true,
    );
    let mut unrelated = fit("R0-p(R1,CPE1)", &[5.0, 90.0, 3e-4, 0.8], 0.05, true);
    // The helper fixes the RSS: push the unrelated candidate far above the
    // diffusion family so the ranking sees the real competition.
    unrelated.rss = 1e-3;
    let ranked = rank_candidates(
        &[
            Candidate {
                name: "zarc2_wo_inductive",
                fit: &wo,
            },
            Candidate {
                name: "zarc2_w_inductive",
                fit: &w1,
            },
            Candidate {
                name: "zarc2_ws_inductive",
                fit: &ws,
            },
            Candidate {
                name: "unrelated",
                fit: &unrelated,
            },
        ],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let decision = decide(&ranked, &DecisionConfig::default());
    assert_eq!(decision.selected.as_deref(), Some("zarc2_w_inductive"));
    assert_eq!(
        decision.equivalent_variants,
        vec![
            "zarc2_w_inductive".to_string(),
            "zarc2_wo_inductive".to_string(),
            "zarc2_ws_inductive".to_string()
        ]
    );
}

#[test]
fn a_lone_candidate_reports_no_equivalents() {
    let single = fit("R0-p(R1,C1)", &[5.0, 90.0, 3e-4], 1e-3, true);
    let ranked = rank_candidates(
        &[Candidate {
            name: "rc",
            fit: &single,
        }],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let decision = decide(&ranked, &DecisionConfig::default());
    assert!(decision.equivalent_variants.is_empty());
}

#[test]
fn parsimony_promotes_the_simpler_model_within_the_tie_window() {
    // Two candidates inside ΔAICc <= 2: the complex one leads on raw AICc
    // but Occam's rule promotes the simpler topology.
    // n = 40 observations: ΔAICc = 40·ln(rss_simple/rss_complex) − 2.62.
    let simple = fit("R0-p(R1,CPE1)", &[5.0, 90.0, 3e-4, 0.8], 1.0e-3, true);
    let mut complex = fit(
        "L0-R0-p(R1,CPE1)",
        &[1e-7, 5.0, 90.0, 3e-4, 0.8],
        9.5e-4,
        true,
    );
    complex.rss = 1e-6;
    let mut inside = simple;
    inside.rss = 1.095e-6; // complex leads by ~1.0 AICc: inside the window
    let ranked = rank_candidates(
        &[
            Candidate {
                name: "simple",
                fit: &inside,
            },
            Candidate {
                name: "complex",
                fit: &complex,
            },
        ],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    assert_eq!(ranked[0].name, "simple", "{ranked:?}");
    assert!(ranked[0].statistics.aicc > ranked[1].statistics.aicc);

    // Outside the window the raw AICc order stays.
    let mut outside = fit("R0-p(R1,CPE1)", &[5.0, 90.0, 3e-4, 0.8], 1.0e-3, true);
    outside.rss = 1.2e-6; // complex leads by ~4.7 AICc: no promotion
    let ranked = rank_candidates(
        &[
            Candidate {
                name: "simple",
                fit: &outside,
            },
            Candidate {
                name: "complex",
                fit: &complex,
            },
        ],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    assert_eq!(ranked[0].name, "complex", "{ranked:?}");
}

#[test]
fn noise_aware_threshold_accepts_fits_at_the_measurement_noise() {
    // A fit above the fixed 0.1 threshold whose residual is at the
    // spectrum's noise (the Lin-KK high-band residual) is acceptable
    // without the noise scale it stays rejected.
    let noisy = fit("R0-p(R1,CPE1)", &[5.0, 90.0, 3e-4, 0.8], 0.12, true);
    let ranked = rank_candidates(
        &[Candidate {
            name: "noisy",
            fit: &noisy,
        }],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let rejected = decide(&ranked, &DecisionConfig::default());
    assert_eq!(rejected.status, DecisionStatus::Rejected, "{rejected:?}");
    let accepted = decide_with_noise(&ranked, &DecisionConfig::default(), Some(0.11));
    assert_ne!(accepted.status, DecisionStatus::Rejected, "{accepted:?}");
    assert!(
        accepted
            .warnings
            .iter()
            .any(|warning| warning.contains("noise level")),
        "{accepted:?}"
    );
    // A genuinely bad fit stays rejected even with a high noise scale.
    let bad = fit("R0-p(R1,CPE1)", &[5.0, 90.0, 3e-4, 0.8], 0.5, true);
    let ranked = rank_candidates(
        &[Candidate {
            name: "bad",
            fit: &bad,
        }],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let still = decide_with_noise(&ranked, &DecisionConfig::default(), Some(0.11));
    assert_eq!(still.status, DecisionStatus::Rejected, "{still:?}");
}

#[test]
fn non_identifiable_topology_is_reported_when_the_fit_is_at_the_noise() {
    // when no candidate is identifiable but the best fit is at the
    // noise level, the topology is selected as Qualified with the caveat.
    let mut good = fit("R0-p(R1,CPE1)", &[5.0, 90.0, 3e-4, 0.8], 0.05, true);
    for parameter in &mut good.parameters {
        parameter.identifiable = false;
    }
    let ranked = rank_candidates(
        &[Candidate {
            name: "corr",
            fit: &good,
        }],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let decision = decide(&ranked, &DecisionConfig::default());
    assert_eq!(decision.status, DecisionStatus::Qualified, "{decision:?}");
    assert!(!decision.abstain);
    assert_eq!(decision.selected.as_deref(), Some("corr"));
    assert!(
        decision
            .warnings
            .iter()
            .any(|warning| warning.contains("non-identifiable")),
        "{decision:?}"
    );

    // A poor fit keeps the rejection.
    let mut bad = fit("R0-p(R1,CPE1)", &[5.0, 90.0, 3e-4, 0.8], 0.5, true);
    for parameter in &mut bad.parameters {
        parameter.identifiable = false;
    }
    let ranked = rank_candidates(
        &[Candidate {
            name: "bad",
            fit: &bad,
        }],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    let decision = decide(&ranked, &DecisionConfig::default());
    assert_eq!(decision.status, DecisionStatus::Rejected, "{decision:?}");
}

#[test]
fn parsimony_promotion_never_drops_diffusion() {
    // the promotion is blocked when it would remove a diffusion
    // element. This is the nrel case: the unguarded promotion lifted a
    // no-diffusion 2-arc model over the published 2-arc+Wo1+C3 truth and
    // cost 17.7 pp top-1. Dropping an L/R/C stays allowed.
    let mut truth = fit(
        "L0-R0-p(R1,C1)-p(R2,C2)-Wo1-C3",
        &[1e-7, 5.0, 100.0, 1e-3, 80.0, 1e-2, 10.0, 1.0, 1e-4],
        1.0e-3,
        true,
    );
    truth.rss = 1e-6; // the lower AICc: the truth leads
    let mut promoted = fit(
        "L0-R0-p(R1,CPE1)-p(R2,CPE2)",
        &[1e-7, 5.0, 100.0, 1e-3, 0.8, 80.0, 1e-2, 0.9],
        9.5e-4,
        true,
    );
    promoted.rss = 1.095e-6; // ΔAICc ≈ +0.3: inside the tie window
    let ranked = rank_candidates(
        &[
            Candidate {
                name: "truth",
                fit: &truth,
            },
            Candidate {
                name: "promoted",
                fit: &promoted,
            },
        ],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    assert_eq!(ranked[0].name, "truth", "{ranked:?}");
    assert_eq!(ranked[1].name, "promoted", "{ranked:?}");
}

#[test]
fn an_inadequate_preferred_model_yields_to_an_identifiable_one_that_fits() {
    // The simpler model ranks first (same RSS, fewer parameters) but fits
    // above the 10 % limit; the larger identifiable model fits below it.
    let simple = fit("R0-p(R1,C1)", &[5.0, 90.0, 3e-4], 0.11, true);
    let larger = fit(
        "R0-p(R1,C1)-p(R2,C2)",
        &[5.0, 90.0, 3e-4, 40.0, 1e-2],
        0.095,
        true,
    );
    let ranked = rank_candidates(
        &[
            Candidate {
                name: "simple",
                fit: &simple,
            },
            Candidate {
                name: "larger",
                fit: &larger,
            },
        ],
        false,
        eis_fit::stats::PARSIMONY_DELTA_AICC,
    );
    assert_eq!(ranked[0].name, "simple");
    let decision = decide(&ranked, &DecisionConfig::default());
    assert_eq!(decision.selected.as_deref(), Some("larger"), "{decision:?}");
    assert_eq!(decision.status, DecisionStatus::Qualified);
    assert!(decision
        .warnings
        .iter()
        .any(|warning| warning.contains("fits above the acceptance limit")));
}
