//! The evidence for a diffusion element in the parsimony tie-break.

use eis_fit::fitting::{FitResult, ParameterEstimate, ResidualPoint};
use eis_fit::stats::diffusion::{diffusion_count, indistinguishable, noise_level};
use eis_fit::stats::{rank_candidates, Candidate};

/// A fit of `circuit` with `values` and a relative RMSE of 0.5 %, observed at
/// 10 mHz – 100 kHz.
fn fit(circuit: &str, values: &[f64], rss: f64) -> FitResult {
    let frequencies = (0..29).map(|i| 1e-2 * 10f64.powf(i as f64 / 4.0));
    FitResult {
        circuit: circuit.to_string(),
        parameters: values
            .iter()
            .enumerate()
            .map(|(i, &value)| ParameterEstimate {
                name: format!("P{i}"),
                value,
                std_error: Some(0.01 * value),
                ci95: None,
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
        rmse: 0.0,
        relative_rmse: 0.005,
        residuals: frequencies
            .map(|frequency_hz| ResidualPoint {
                frequency_hz,
                residual_re: 0.0,
                residual_im: 0.0,
                relative: 0.005,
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

fn rank<'a>(models: &'a [(&'a str, &'a FitResult)]) -> Vec<String> {
    let candidates = models
        .iter()
        .map(|(name, fit)| Candidate { name, fit })
        .collect::<Vec<_>>();
    rank_candidates(&candidates, false, 8.0)
        .into_iter()
        .map(|entry| entry.name)
        .collect()
}

#[test]
fn diffusion_elements_are_counted_by_kind() {
    assert_eq!(diffusion_count("R0-p(R1,CPE1)-Wsg1-G2"), Some(2));
    assert_eq!(diffusion_count("R0-p(R1,C1)"), Some(0));
    assert_eq!(diffusion_count("R0-X1"), None);
    assert!((noise_level(&fit("R0", &[1.0], 1.0)) - 0.005).abs() < 1e-15);
}

#[test]
fn a_negligible_tail_is_indistinguishable() {
    let zarc = fit("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-4, 0.9], 1.0);
    // σ = 1e-3 Ω s^-½ against a 105 Ω spectrum.
    let ghost = fit("R0-p(R1,CPE1)-W1", &[5.0, 100.0, 1e-4, 0.9, 1e-3], 1.0);
    assert!(indistinguishable(&zarc, &ghost));
    let tail = fit("R0-p(R1,CPE1)-W1", &[5.0, 100.0, 1e-4, 0.9, 30.0], 1.0);
    assert!(!indistinguishable(&zarc, &tail));
}

#[test]
fn a_fractal_gerischer_at_unit_order_is_an_rc_arc() {
    let rc = fit("R0-p(R1,C1)", &[5.0, 100.0, 1e-5], 1.0);
    let gf = fit("R0-Gf1", &[5.0, 100.0, 1e-3, 1.0], 1.0);
    assert!(indistinguishable(&rc, &gf));
}

#[test]
fn parsimony_drops_an_unevidenced_tail_but_keeps_an_evidenced_one() {
    // The tail model wins on AICc by ~5, inside the window of 8.
    let zarc = fit("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-4, 0.9], 1.0);
    let ghost = fit(
        "R0-p(R1,CPE1)-Ws1",
        &[5.0, 100.0, 1e-4, 0.9, 1e-3, 0.1],
        0.85,
    );
    assert_eq!(rank(&[("ghost", &ghost), ("zarc", &zarc)])[0], "zarc");
    let tail = fit(
        "R0-p(R1,CPE1)-Ws1",
        &[5.0, 100.0, 1e-4, 0.9, 80.0, 0.1],
        0.85,
    );
    assert_eq!(rank(&[("tail", &tail), ("zarc", &zarc)])[0], "tail");
}

#[test]
fn a_warburg_may_replace_a_half_order_cpe() {
    // `R0-p(R1,W1)` carries more diffusion than `R0-p(R1,CPE1)`; promoting
    // it keeps (adds) diffusion.
    let cpe = fit("R0-p(R1,CPE1)", &[5.0, 100.0, 0.01, 0.5], 0.99);
    let warburg = fit("R0-p(R1,W1)", &[5.0, 100.0, 70.7], 1.0);
    assert_eq!(rank(&[("cpe", &cpe), ("warburg", &warburg)])[0], "warburg");
}

#[test]
fn unusable_values_keep_the_structural_rule() {
    // Five values for a six-parameter circuit: the discrepancy cannot be
    // evaluated, so the diffusion element is protected.
    let zarc = fit("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-4, 0.9], 1.0);
    let broken = fit("R0-p(R1,CPE1)-Ws1", &[5.0, 100.0, 1e-4, 0.9, 1e-3], 0.85);
    assert!(!indistinguishable(&zarc, &broken));
    assert_eq!(rank(&[("broken", &broken), ("zarc", &zarc)])[0], "broken");
}

#[test]
fn the_promotion_continues_from_a_submodel_whose_diffusion_term_fits_nothing() {
    // The raw winner carries a real finite tail, so the plain arc may not
    // replace it directly; the same arc with a vanishing Warburg keeps the
    // diffusion count and is promoted first. Its Warburg fits nothing, so
    // the promotion goes on to the plain arc (all three inside the window
    // of the raw winner).
    let tail = fit(
        "R0-p(R1,CPE1)-Wo1",
        &[5.0, 100.0, 1e-4, 0.9, 80.0, 1.0],
        0.70,
    );
    let ghost = fit("R0-p(R1,C1)-W1", &[5.0, 100.0, 1e-4, 1e-6], 0.85);
    let arc = fit("R0-p(R1,C1)", &[5.0, 100.0, 1e-4], 0.86);
    assert!(!indistinguishable(&arc, &tail));
    assert!(indistinguishable(&arc, &ghost));
    let candidates = [("tail", &tail), ("ghost", &ghost), ("arc", &arc)];
    let raw = candidates.map(|(name, fit)| (name, fit.ranking_statistics().aicc));
    assert!(
        raw.iter()
            .all(|&(_, aicc)| aicc >= raw[0].1 && aicc <= raw[0].1 + 8.0),
        "{raw:?}"
    );
    let order = rank(&candidates);
    assert_eq!(order[0], "arc", "{order:?}");
}
