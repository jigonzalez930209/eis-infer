//! Unit tests of the private DRT solver internals.

use super::solver::{find_peaks, select_lambda, GridSolution};

fn solution(lambda: f64, residual_rms: f64, roughness: f64) -> GridSolution {
    GridSolution {
        lambda,
        coefficients: Vec::new(),
        series_resistance: 0.0,
        inductance: 0.0,
        residual_rms,
        roughness,
    }
}

#[test]
fn find_peaks_locates_gaussian_in_log_tau() {
    let taus = (0..101)
        .map(|k| 10f64.powf(-3.0 + 6.0 * k as f64 / 100.0))
        .collect::<Vec<_>>();
    let sigma = 0.3;
    let gamma = taus
        .iter()
        .map(|tau| {
            let x = tau.log10() / sigma;
            (-0.5 * x * x).exp()
        })
        .collect::<Vec<_>>();
    let peaks = find_peaks(&taus, &gamma, 0.05);
    assert_eq!(peaks.len(), 1);
    assert!((peaks[0].tau_s - 1.0).abs() < 0.05, "{:?}", peaks[0].tau_s);
    let expected_fwhm = 2.3548 * sigma;
    assert!(
        (peaks[0].width_decades - expected_fwhm).abs() < 0.1,
        "width={}",
        peaks[0].width_decades
    );
}

#[test]
fn find_peaks_ignores_numerical_noise() {
    let taus = (0..50)
        .map(|k| 10f64.powf(-3.0 + 6.0 * k as f64 / 49.0))
        .collect::<Vec<_>>();
    let gamma = vec![1e-16; taus.len()];
    assert!(find_peaks(&taus, &gamma, 0.05).is_empty());
}

#[test]
fn select_lambda_picks_l_curve_corner() {
    let solutions = vec![
        solution(1e-6, 1e-3, 1.0),
        solution(1e-4, 1e-3, 10f64.powf(-0.5)),
        solution(1e-2, 1e-3, 10f64.powf(-1.0)),
        solution(1e0, 1e-2, 10f64.powf(-3.0)),
        solution(1e2, 1e-1, 10f64.powf(-3.5)),
        solution(1e4, 1.0, 10f64.powf(-4.0)),
    ];
    assert_eq!(select_lambda(&solutions), 3);
}

#[test]
fn select_lambda_handles_short_grids() {
    let solutions = vec![solution(1e-6, 1e-3, 1.0)];
    assert_eq!(select_lambda(&solutions), 0);
}

/// A report carrying only the density (the decomposition reads no other
/// field).
fn density_report(taus: Vec<f64>, gamma: Vec<f64>) -> super::DrtReport {
    super::DrtReport {
        method: super::DrtMethod::default(),
        tau_s: taus,
        gamma,
        regularization: 1e-3,
        regularization_grid: Vec::new(),
        residual_rms: 0.0,
        polarization_resistance_ohm: 0.0,
        series_resistance_ohm: 0.0,
        inductance_h: 0.0,
        inductive: false,
        peaks: Vec::new(),
        discarded_peaks: Vec::new(),
        warnings: Vec::new(),
    }
}

/// A logarithmic grid of `n` points between `1e-4 s` and `1e4 s`.
///
/// The grid spans four decades on each side of the second, so a bump at
/// `1 s` and another at `100 s` both sit inside it.
fn grid(n: usize) -> Vec<f64> {
    (0..n)
        .map(|k| 10f64.powf(-4.0 + 8.0 * k as f64 / (n - 1) as f64))
        .collect()
}

#[test]
fn a_single_bump_is_one_block() {
    let taus = grid(201);
    let gamma = taus
        .iter()
        .map(|tau| {
            let x = tau.log10() / 0.2;
            (-0.5 * x * x).exp()
        })
        .collect::<Vec<_>>();
    let blocks = super::decompose(&density_report(taus, gamma), 0.05);
    assert_eq!(blocks.len(), 1);
    assert!((blocks[0].tau_s - 1.0).abs() < 0.2, "{:?}", blocks[0].tau_s);
    assert!((blocks[0].share - 1.0).abs() < 1e-9);
}

#[test]
fn two_separated_bumps_are_two_blocks() {
    let taus = grid(401);
    let gamma = taus
        .iter()
        .map(|tau| {
            let a = (tau.log10() / 0.15).powi(2);
            let b = ((tau.log10() - 2.0) / 0.15).powi(2);
            (-0.5 * a).exp() + 0.6 * (-0.5 * b).exp()
        })
        .collect::<Vec<_>>();
    let blocks = super::decompose(&density_report(taus, gamma), 0.05);
    assert_eq!(blocks.len(), 2, "{blocks:?}");
    assert!((blocks[0].tau_s - 1.0).abs() < 0.2, "{:?}", blocks[0].tau_s);
    assert!(
        (blocks[1].tau_s - 100.0).abs() < 20.0,
        "{:?}",
        blocks[1].tau_s
    );
    // The second block carries the smaller area.
    assert!(blocks[1].resistance_ohm < blocks[0].resistance_ohm);
}

#[test]
fn a_monotone_ramp_is_one_block() {
    // The tail of a non-causal solution: the mass rises to the edge of the
    // grid and no maximum separates two segments.
    let taus = grid(101);
    let gamma = taus.iter().map(|tau| tau.log10() + 4.0).collect::<Vec<_>>();
    let blocks = super::decompose(&density_report(taus, gamma), 0.05);
    assert_eq!(blocks.len(), 1, "{blocks:?}");
}

#[test]
fn a_negligible_bump_is_merged() {
    let taus = grid(401);
    let gamma = taus
        .iter()
        .map(|tau| {
            let a = (tau.log10() / 0.15).powi(2);
            let b = ((tau.log10() - 2.0) / 0.15).powi(2);
            (-0.5 * a).exp() + 0.01 * (-0.5 * b).exp()
        })
        .collect::<Vec<_>>();
    // The second bump carries 1 % of the mass: below the 5 % share, it is
    // merged into the first block.
    let blocks = super::decompose(&density_report(taus, gamma), 0.05);
    assert_eq!(blocks.len(), 1, "{blocks:?}");
    // With a 0.5 % share, the bump is a block of its own.
    let taus = grid(401);
    let gamma = taus
        .iter()
        .map(|tau| {
            let a = (tau.log10() / 0.15).powi(2);
            let b = ((tau.log10() - 2.0) / 0.15).powi(2);
            (-0.5 * a).exp() + 0.01 * (-0.5 * b).exp()
        })
        .collect::<Vec<_>>();
    let blocks = super::decompose(&density_report(taus, gamma), 0.005);
    assert_eq!(blocks.len(), 2, "{blocks:?}");
}

#[test]
fn the_negative_part_carries_no_mass() {
    let taus = grid(201);
    let gamma = taus
        .iter()
        .map(|tau| {
            let x = tau.log10() / 0.2;
            (-0.5 * x * x).exp() - 0.5
        })
        .collect::<Vec<_>>();
    let blocks = super::decompose(&density_report(taus, gamma), 0.05);
    assert_eq!(blocks.len(), 1, "{blocks:?}");
    // The block carries only the positive mass, so its share is the
    // positive part's share of the (clipped) total.
    assert!(blocks[0].resistance_ohm > 0.0);
    assert!((blocks[0].share - 1.0).abs() < 1e-9);
}
