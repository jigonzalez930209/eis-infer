//! The admission rule of the neighbourhood search.

use super::fit_pool::FitPool;
use super::neighbourhood::Admission;
use crate::candidates::Candidate;
use eis_core::Circuit;
use eis_fit::fitting::{FitResult, ParameterEstimate, ResidualPoint};

const WINDOW: f64 = 8.0;

fn admission(adds_diffusion: bool) -> Admission {
    Admission {
        parent_aicc: -100.0,
        adds_diffusion,
    }
}

#[test]
fn a_reduction_must_beat_its_parent_by_akaike_evidence() {
    let rule = admission(false);
    // A reduction that costs no fit gains ~2.2 from the saved parameter.
    assert!(rule.admits(-102.2, WINDOW));
    assert!(rule.admits(-102.0, WINDOW));
    // A noise-level win must not displace the parent.
    assert!(!rule.admits(-101.5, WINDOW));
    assert!(!rule.admits(-99.0, WINDOW));
}

#[test]
fn an_added_diffusion_element_must_clear_the_window() {
    let rule = admission(true);
    assert!(!rule.admits(-105.0, WINDOW));
    assert!(!rule.admits(-108.0, WINDOW));
    assert!(rule.admits(-108.5, WINDOW));
}

#[test]
fn an_exchange_must_beat_its_parent_by_akaike_evidence() {
    let rule = admission(false);
    assert!(!rule.admits(-90.0, WINDOW));
    assert!(!rule.admits(-101.0, WINDOW));
    assert!(rule.admits(-120.0, WINDOW));
}

#[test]
fn a_non_finite_criterion_is_never_admitted() {
    for rule in [admission(false), admission(true), admission(false)] {
        assert!(!rule.admits(f64::INFINITY, WINDOW));
        assert!(!rule.admits(f64::NAN, WINDOW));
    }
}

/// A fit of `code` with `parameters` free parameters over 40 points.
fn fit(code: &str, parameters: usize, rss: f64) -> FitResult {
    FitResult {
        circuit: code.to_string(),
        parameters: (0..parameters)
            .map(|i| ParameterEstimate {
                name: format!("P{i}"),
                value: 1.0,
                std_error: None,
                ci95: None,
                identifiable: true,
                at_bound: false,
                correlated_with: Vec::new(),
            })
            .collect(),
        converged: true,
        stalled: false,
        evaluations: 1,
        iterations: 1,
        rss,
        rmse: 0.0,
        relative_rmse: 0.01,
        residuals: (0..40)
            .map(|i| ResidualPoint {
                frequency_hz: (i + 1) as f64,
                residual_re: 0.0,
                residual_im: 0.0,
                relative: 0.01,
            })
            .collect(),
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

fn candidate(code: &str) -> Candidate {
    Candidate {
        name: code.to_string(),
        circuit: code.parse::<Circuit>().expect("parses"),
        ranges: Vec::new(),
        sources: Vec::new(),
    }
}

#[test]
fn only_neighbours_with_evidence_over_the_library_are_kept() {
    // Same parameter count and 80 observations: the AICc difference is
    // 80 ln(rss_a / rss_b).
    let codes = [
        ("R0-p(R1,CPE1)", 4, 1.0),     // library
        ("R0-p(R1,C1)-W1", 4, 1.0),    // library
        ("R0-p(R1,CPE1)-W1", 4, 0.99), // neighbour inside the tie (Δ ≈ 0.8)
        ("L0-R0-p(R1,CPE1)", 4, 0.9),  // neighbour with evidence (Δ ≈ 8.4)
    ];
    let mut pool = FitPool::default();
    for (code, parameters, rss) in codes {
        pool.candidates.push(candidate(code));
        pool.fits.push(Some(fit(code, parameters, rss)));
        pool.diagnostics.push(None);
    }
    pool.keep_evidenced_neighbours(2);
    let kept = pool
        .candidates
        .iter()
        .map(|c| c.circuit.code.as_str())
        .collect::<Vec<_>>();
    assert_eq!(
        kept,
        ["R0-p(R1,CPE1)", "R0-p(R1,C1)-W1", "L0-R0-p(R1,CPE1)"]
    );
    assert_eq!(pool.fits.len(), 3);
    assert_eq!(pool.diagnostics.len(), 3);
}

fn pool(entries: &[(&str, Option<f64>)]) -> FitPool {
    let mut pool = FitPool::default();
    for &(code, rss) in entries {
        pool.candidates.push(candidate(code));
        pool.fits.push(rss.map(|rss| fit(code, 4, rss)));
        pool.diagnostics.push(None);
    }
    pool
}

#[test]
fn the_union_keeps_every_model_with_its_best_fit_over_the_passes() {
    let first = pool(&[
        ("R0-p(R1,CPE1)", Some(1.0)),
        ("R0-p(R1,C1)-W1", None),
        ("L0-R0-p(R1,CPE1)", Some(0.9)),
    ]);
    // The same library, a better fit of one entry, the other neighbour.
    let second = pool(&[
        ("R0-p(CPE1,R1)", Some(0.8)),
        ("R0-p(R1,C1)-W1", Some(1.2)),
        ("R0-p(R1,CPE1)-W1", Some(0.7)),
    ]);
    let (merged, library) = FitPool::union(vec![first, second], 2);
    assert_eq!(library, 2);
    let rows = merged
        .candidates
        .iter()
        .zip(&merged.fits)
        .map(|(c, f)| (c.circuit.code.as_str(), f.as_ref().map(|f| f.rss)))
        .collect::<Vec<_>>();
    assert_eq!(
        rows,
        [
            // The better fit carries its own candidate (commuted code).
            ("R0-p(CPE1,R1)", Some(0.8)),
            // A failed fit loses to any fit.
            ("R0-p(R1,C1)-W1", Some(1.2)),
            ("L0-R0-p(R1,CPE1)", Some(0.9)),
            ("R0-p(R1,CPE1)-W1", Some(0.7)),
        ]
    );
    assert_eq!(merged.diagnostics.len(), 4);
}
