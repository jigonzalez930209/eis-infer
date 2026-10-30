//! Integration tests of the public fitting API.

use eis_core::{Circuit, ParameterOrder, Point, Spectrum};
use eis_fit::{fit_circuit, FitConfig, FitResult, RobustLoss};

/// Builds a noiseless spectrum from a circuit over a logarithmic frequency range.
fn spectrum(code: &str, params: &[f64], decades: (f64, f64), n: usize) -> Spectrum {
    let circuit: Circuit = code.parse().unwrap();
    let points = (0..n)
        .map(|k| {
            let f = 10f64.powf(decades.0 + (decades.1 - decades.0) * k as f64 / (n - 1) as f64);
            let z = circuit.impedance(f, params);
            Point {
                frequency_hz: f,
                z_re: z.re,
                z_im: z.im,
            }
        })
        .collect();
    Spectrum::new(points).unwrap()
}

fn rc_ranges() -> Vec<(f64, f64)> {
    vec![(1.0, 1e3), (1.0, 1e5), (1e-9, 1.0)]
}

fn value(fit: &FitResult, name: &str) -> f64 {
    fit.parameters
        .iter()
        .find(|parameter| parameter.name == name)
        .unwrap_or_else(|| panic!("missing parameter {name}"))
        .value
}

#[test]
fn recovers_rc_parameters() {
    let s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50);
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let config = FitConfig {
        multistarts: 8,
        seed: 7,
        ..Default::default()
    };
    let fit = fit_circuit(&s, &circuit, &rc_ranges(), &config).unwrap();
    assert!(fit.converged, "{:?}", fit.warnings);
    assert!((value(&fit, "R0") - 10.0).abs() / 10.0 < 0.05);
    assert!((value(&fit, "R1") - 200.0).abs() / 200.0 < 0.05);
    assert!((value(&fit, "C1") - 1e-3).abs() / 1e-3 < 0.05);
    assert!(fit.relative_rmse < 1e-6, "rmse={}", fit.relative_rmse);
    assert!(
        fit.parameters
            .iter()
            .all(|parameter| parameter.identifiable),
        "{:?}",
        fit.parameters
    );
    assert_eq!(fit.residuals.len(), 50);
    assert!(fit.condition_estimate.is_some());
}

#[test]
fn deterministic_with_fixed_seed() {
    let s = spectrum("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-3, 0.8], (-2.0, 5.0), 40);
    let circuit: Circuit = "R0-p(R1,CPE1)".parse().unwrap();
    let ranges = [(1.0, 1e3), (1.0, 1e5), (1e-9, 1.0), (0.5, 1.0)];
    let config = FitConfig {
        multistarts: 4,
        ..Default::default()
    };
    let a = fit_circuit(&s, &circuit, &ranges, &config).unwrap();
    let b = fit_circuit(&s, &circuit, &ranges, &config).unwrap();
    assert_eq!(a, b);
}

#[test]
fn robust_loss_beats_least_squares_with_outlier() {
    let mut s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50);
    s.points[25].z_re *= 1.5;
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let least_squares = fit_circuit(
        &s,
        &circuit,
        &rc_ranges(),
        &FitConfig {
            multistarts: 8,
            ..Default::default()
        },
    )
    .unwrap();
    let huber = fit_circuit(
        &s,
        &circuit,
        &rc_ranges(),
        &FitConfig {
            multistarts: 8,
            robust: RobustLoss::Huber(0.02),
            ..Default::default()
        },
    )
    .unwrap();
    let error = |fit: &FitResult| (value(fit, "R1") - 200.0).abs();
    assert!(
        error(&huber) < error(&least_squares),
        "huber={} least_squares={}",
        error(&huber),
        error(&least_squares)
    );
}

#[test]
fn parameter_at_bound_is_flagged() {
    let s = spectrum("R0-p(R1,C1)", &[10.0, 100.0, 1e-3], (-2.0, 4.0), 40);
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let ranges = [(1.0, 1e3), (1.0, 100.0), (1e-9, 1.0)];
    let fit = fit_circuit(
        &s,
        &circuit,
        &ranges,
        &FitConfig {
            multistarts: 4,
            ..Default::default()
        },
    )
    .unwrap();
    let r1 = fit
        .parameters
        .iter()
        .find(|parameter| parameter.name == "R1")
        .unwrap();
    assert!(r1.at_bound, "value={}", r1.value);
    assert!(!r1.identifiable);
    assert!(fit.warnings.iter().any(|warning| warning.contains("bound")));
}

#[test]
fn rejects_mismatched_or_invalid_ranges() {
    let s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 20);
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    assert!(fit_circuit(&s, &circuit, &[(1.0, 10.0)], &FitConfig::default()).is_err());
    let invalid = [(0.0, 10.0), (1.0, 10.0), (1.0, 10.0)];
    assert!(fit_circuit(&s, &circuit, &invalid, &FitConfig::default()).is_err());
}

#[test]
fn rejects_initial_guess_with_wrong_length() {
    let s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 20);
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let config = FitConfig {
        multistarts: 4,
        initial_guesses: vec![ParameterOrder::from_values(vec![10.0])],
        ..FitConfig::default()
    };
    let error = fit_circuit(&s, &circuit, &rc_ranges(), &config)
        .expect_err("a guess with the wrong length must be rejected");
    assert!(error.to_string().contains("initial guess"), "{error}");
}

#[test]
fn fixed_parameters_have_no_interval_and_are_not_identifiable() {
    let s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 40);
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let config = FitConfig {
        multistarts: 8,
        fixed: ParameterOrder::from_values(vec![None, None, Some(1e-3)]),
        ..FitConfig::default()
    };
    let fit = fit_circuit(&s, &circuit, &rc_ranges(), &config).unwrap();
    let c1 = fit
        .parameters
        .iter()
        .find(|parameter| parameter.name == "C1")
        .unwrap();
    assert!((c1.value - 1e-3).abs() / 1e-3 < 1e-9, "{c1:?}");
    assert!(c1.std_error.is_none(), "{c1:?}");
    assert!(c1.ci95.is_none(), "{c1:?}");
    assert!(!c1.identifiable, "{c1:?}");
    // Free parameters keep their intervals: the degrees of freedom use the
    // free-parameter count.
    for name in ["R0", "R1"] {
        let parameter = fit
            .parameters
            .iter()
            .find(|parameter| parameter.name == name)
            .unwrap();
        assert!(parameter.std_error.is_some(), "{parameter:?}");
        assert!(parameter.identifiable, "{parameter:?}");
    }
}

#[test]
fn adaptive_widening_recovers_parameter_outside_the_box() {
    // Truth R1 = 500 sits above the tight box (1, 100). The 0.1 % bound
    // flag plus a large RMSE must open the upper edge and recover R1.
    let s = spectrum("R0-p(R1,C1)", &[10.0, 500.0, 1e-3], (-2.0, 4.0), 40);
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let ranges = [(1.0, 1e3), (1.0, 100.0), (1e-9, 1.0)];
    let fit = fit_circuit(
        &s,
        &circuit,
        &ranges,
        &FitConfig {
            multistarts: 8,
            seed: 3,
            ..Default::default()
        },
    )
    .unwrap();
    let r1 = value(&fit, "R1");
    assert!(
        (r1 - 500.0).abs() / 500.0 < 0.1,
        "R1={r1} warnings={:?}",
        fit.warnings
    );
    assert!(fit.relative_rmse < 1e-3, "rmse={}", fit.relative_rmse);
}

#[test]
fn fit_canonicalizes_swapped_debye_arcs() {
    let truth = [5.0, 50.0, 1e-4, 200.0, 1e-2];
    let s = spectrum("R0-p(R1,C1)-p(R2,C2)", &truth, (-3.0, 5.0), 50);
    let circuit: Circuit = "R0-p(R1,C1)-p(R2,C2)".parse().unwrap();
    let ranges = [(0.1, 1e3), (1.0, 1e4), (1e-8, 1.0), (1.0, 1e4), (1e-8, 1.0)];
    let fit = fit_circuit(
        &s,
        &circuit,
        &ranges,
        &FitConfig {
            multistarts: 16,
            seed: 11,
            ..Default::default()
        },
    )
    .unwrap();
    let r1 = value(&fit, "R1");
    let c1 = value(&fit, "C1");
    let r2 = value(&fit, "R2");
    let c2 = value(&fit, "C2");
    assert!(r1 * c1 <= r2 * c2, "tau1={} tau2={}", r1 * c1, r2 * c2);
}

/// SplitMix64: explicit-seed deterministic PRNG (no external dependency).
struct SplitMix64(u64);

impl SplitMix64 {
    /// Uniform in `[0, 1)`.
    fn uniform(&mut self) -> f64 {
        self.0 = self.0.wrapping_add(0x9E37_79B9_7F4A_7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
        ((z ^ (z >> 31)) >> 11) as f64 / (1u64 << 53) as f64
    }
}

/// Spectrum from a circuit over logarithmic decades, 1 % multiplicative noise.
fn noisy_spectrum(
    code: &str,
    params: &[f64],
    decades: (f64, f64),
    n: usize,
    seed: u64,
) -> Spectrum {
    let circuit: Circuit = code.parse().unwrap();
    let mut rng = SplitMix64(seed);
    let points = (0..n)
        .map(|k| {
            let f = 10f64.powf(decades.0 + (decades.1 - decades.0) * k as f64 / (n - 1) as f64);
            let z = circuit.impedance(f, params);
            Point {
                frequency_hz: f,
                z_re: z.re * (1.0 + 0.01 * (2.0 * rng.uniform() - 1.0)),
                z_im: z.im * (1.0 + 0.01 * (2.0 * rng.uniform() - 1.0)),
            }
        })
        .collect();
    Spectrum::new(points).unwrap()
}

#[test]
fn warburg_fits_report_convergence() {
    // Regression for the frozen500 diagnosis: Warburg candidates landed on
    // the objective floor and still ended flagged non-converged, and the
    // ranking discards those fits, which cost top-1 accuracy on `zarc2_w`
    // and the `randles_w*` families (`docs/DATA.md` §8.4).
    let code = "R0-p(R1,CPE1)-p(R2,CPE2)-W1";
    let params = [5.0, 120.0, 2e-3, 0.85, 60.0, 1e-3, 0.9, 30.0];
    let s = noisy_spectrum(code, &params, (-2.0, 5.0), 61, 2026);
    let circuit: Circuit = code.parse().unwrap();
    let ranges = [
        (1.0, 1e3),
        (1.0, 1e5),
        (1e-6, 1.0),
        (0.5, 1.0),
        (1.0, 1e5),
        (1e-6, 1.0),
        (0.5, 1.0),
        (1e-2, 1e3),
    ];
    let config = FitConfig {
        multistarts: 32,
        seed: 7,
        ..Default::default()
    };
    let fit = fit_circuit(&s, &circuit, &ranges, &config).unwrap();
    assert!(fit.converged, "warnings: {:?}", fit.warnings);
    assert!(fit.relative_rmse < 0.05, "rmse={}", fit.relative_rmse);
    assert!(
        fit.parameters
            .iter()
            .all(|parameter| parameter.value.is_finite()),
        "{:?}",
        fit.parameters
    );
}
