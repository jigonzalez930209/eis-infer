//! Integration tests of the exported parameter covariance and its propagation.

use eis_core::{Circuit, Point, Spectrum};
use eis_fit::covariance::{
    covariance_from_fit, impedance_covariance, jacobian_rank_from_fit, relative_covariance,
};
use eis_fit::fitting::fit_circuit_with_diagnostics;
use eis_fit::{fit_circuit, FitConfig, FitResult, Weighting};

/// Builds a deterministic noisy spectrum from a circuit.
fn noisy_spectrum(
    code: &str,
    params: &[f64],
    decades: (f64, f64),
    n: usize,
    amplitude: f64,
) -> Spectrum {
    let circuit: Circuit = code.parse().unwrap();
    let points = (0..n)
        .map(|k| {
            let f = 10f64.powf(decades.0 + (decades.1 - decades.0) * k as f64 / (n - 1) as f64);
            let z = circuit.impedance(f, params);
            let phase = k as f64;
            Point {
                frequency_hz: f,
                z_re: z.re * (1.0 + amplitude * (0.7 * phase).sin()),
                z_im: z.im * (1.0 - amplitude * (1.3 * phase + 0.5).cos()),
            }
        })
        .collect();
    Spectrum::new(points).unwrap()
}

fn rc_ranges() -> Vec<(f64, f64)> {
    vec![(1.0, 1e3), (1.0, 1e5), (1e-9, 1.0)]
}

fn rc_fit() -> FitResult {
    let spectrum = noisy_spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50, 0.01);
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let config = FitConfig {
        multistarts: 8,
        seed: 7,
        ..Default::default()
    };
    fit_circuit(&spectrum, &circuit, &rc_ranges(), &config)
        .unwrap_or_else(|error| panic!("fit failed: {error}"))
}

#[test]
fn the_exported_covariance_matches_the_standard_errors() {
    let fit = rc_fit();
    let covariance = fit
        .covariance
        .as_ref()
        .expect("the fit exports a covariance");
    assert_eq!(covariance.len(), 3);
    for row in covariance {
        assert_eq!(row.len(), 3);
    }
    for (row, (line, parameter)) in covariance.iter().zip(&fit.parameters).enumerate() {
        for (column, value) in line.iter().enumerate() {
            assert!(
                (value - covariance[column][row]).abs() <= 1e-12 * line[row].abs().max(1.0),
                "the covariance is not symmetric at ({row}, {column})"
            );
        }
        let sigma = parameter
            .std_error
            .expect("every parameter has a standard error");
        let diagonal = line[row].max(0.0).sqrt();
        assert!(
            (diagonal - sigma).abs() <= 1e-12 * sigma.max(1e-300),
            "covariance diagonal {diagonal} and std_error {sigma} disagree"
        );
        assert!(line[row] >= -1e-12 * line[row].abs().max(f64::MIN_POSITIVE));
    }
    // A covariance is positive semidefinite: |C_ij| <= sqrt(C_ii C_jj).
    let diagonal = (0..3)
        .map(|index| covariance[index][index])
        .collect::<Vec<_>>();
    for (row, line) in covariance.iter().enumerate() {
        for (column, value) in line.iter().enumerate() {
            let bound = (diagonal[row] * diagonal[column]).max(0.0).sqrt();
            assert!(
                value.abs() <= bound * (1.0 + 1e-9),
                "the covariance is not positive semidefinite at ({row}, {column})"
            );
        }
    }
}

#[test]
fn the_rebuilt_covariance_reproduces_the_exported_matrix() {
    let spectrum = noisy_spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50, 0.01);
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let config = FitConfig {
        multistarts: 8,
        seed: 7,
        ..Default::default()
    };
    let fit = fit_circuit(&spectrum, &circuit, &rc_ranges(), &config).unwrap();
    let exported = fit
        .covariance
        .as_ref()
        .expect("the fit exports a covariance");
    let values = fit
        .parameters
        .iter()
        .map(|parameter| parameter.value)
        .collect::<Vec<_>>();
    let points = spectrum
        .points
        .iter()
        .map(|point| (point.frequency_hz, point.z_re, point.z_im))
        .collect::<Vec<_>>();
    let rebuilt = covariance_from_fit(&circuit, &values, &points, fit.rss)
        .expect("the stored fit can rebuild its covariance");
    for row in 0..exported.len() {
        for column in 0..exported.len() {
            let reference = exported[row][column];
            let value = rebuilt[row][column];
            let scale = reference.abs().max(1e-12);
            assert!(
                (value - reference).abs() <= 1e-4 * scale,
                "rebuilt covariance differs at ({row}, {column}): {value} vs {reference}"
            );
        }
    }
}

#[test]
fn the_propagation_matches_the_finite_difference_gradient() {
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let params = [10.0, 200.0, 1e-3];
    let sigmas = [0.2, 5.0, 2e-5];
    let correlations = [[1.0, 0.3, -0.2], [0.3, 1.0, 0.6], [-0.2, 0.6, 1.0]];
    let covariance = (0..3)
        .map(|row| {
            (0..3)
                .map(|column| correlations[row][column] * sigmas[row] * sigmas[column])
                .collect::<Vec<_>>()
        })
        .collect::<Vec<_>>();
    let frequency = 100.0;
    let propagated = impedance_covariance(&circuit, &params, &covariance, frequency)
        .expect("the covariance propagates");

    // Central finite differences of the analytic response.
    let mut gradient = [(0.0, 0.0); 3];
    for index in 0..3 {
        let step = params[index].abs() * 1e-6;
        let mut plus = params;
        let mut minus = params;
        plus[index] += step;
        minus[index] -= step;
        let forward = circuit.impedance(frequency, &plus);
        let backward = circuit.impedance(frequency, &minus);
        gradient[index] = (
            (forward.re - backward.re) / (2.0 * step),
            (forward.im - backward.im) / (2.0 * step),
        );
    }
    let mut variance_re = 0.0;
    let mut variance_im = 0.0;
    let mut covariance_re_im = 0.0;
    for row in 0..3 {
        for column in 0..3 {
            let weight = covariance[row][column];
            variance_re += gradient[row].0 * gradient[column].0 * weight;
            variance_im += gradient[row].1 * gradient[column].1 * weight;
            covariance_re_im += gradient[row].0 * gradient[column].1 * weight;
        }
    }
    for (computed, expected) in [
        (propagated.variance_re, variance_re),
        (propagated.variance_im, variance_im),
        (propagated.covariance_re_im, covariance_re_im),
    ] {
        assert!(
            (computed - expected).abs() <= 1e-5 * expected.abs().max(1e-12),
            "propagation {computed} differs from the finite-difference {expected}"
        );
    }
}

#[test]
fn a_fixed_parameter_keeps_a_zero_row_and_the_band_still_propagates() {
    let spectrum = noisy_spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50, 0.01);
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let config = FitConfig {
        multistarts: 8,
        seed: 11,
        fixed: eis_core::ParameterOrder::bind_fixed(&circuit, vec![Some(10.0), None, None])
            .unwrap(),
        ..Default::default()
    };
    let fit = fit_circuit(&spectrum, &circuit, &rc_ranges(), &config).unwrap();
    let covariance = fit
        .covariance
        .as_ref()
        .expect("the fit exports a covariance");
    assert_eq!(covariance[0][0], 0.0);
    assert!(covariance[1][1] > 0.0);
    assert!(covariance[2][2] > 0.0);
    assert!(fit.parameters[0].std_error.is_none());
    let values = fit
        .parameters
        .iter()
        .map(|parameter| parameter.value)
        .collect::<Vec<_>>();
    let propagated = impedance_covariance(&circuit, &values, covariance, 100.0)
        .expect("a zero row must not invalidate the matrix");
    assert!(propagated.variance_re.is_finite());
    assert!(propagated.variance_re > 0.0);
    assert!((propagated.sigma_along(1.0, 0.0) - propagated.variance_re.sqrt()).abs() < 1e-12);
}

#[test]
fn the_psd_check_rejects_negative_curvature() {
    assert!(eis_fit::covariance::is_positive_semidefinite(&[
        vec![1.0, 0.5],
        vec![0.5, 1.0],
    ]));
    // Positive diagonal, negative eigenvalue.
    assert!(!eis_fit::covariance::is_positive_semidefinite(&[
        vec![1.0, 2.0],
        vec![2.0, 1.0],
    ]));
    // Asymmetric.
    assert!(!eis_fit::covariance::is_positive_semidefinite(&[
        vec![1.0, 1.0],
        vec![0.0, 1.0],
    ]));
    // Fixed parameter: a zero row and column is still PSD.
    assert!(eis_fit::covariance::is_positive_semidefinite(&[
        vec![0.0, 0.0],
        vec![0.0, 1.0],
    ]));
    assert!(!eis_fit::covariance::is_positive_semidefinite(&[
        vec![f64::NAN, 0.0],
        vec![0.0, 1.0],
    ]));
}

#[test]
fn a_malformed_matrix_is_rejected() {
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let params = [10.0, 200.0, 1e-3];
    let covariance = vec![vec![1.0, 0.0], vec![0.0, 1.0]];
    assert!(impedance_covariance(&circuit, &params, &covariance, 100.0).is_none());
    let ragged = vec![vec![1.0; 3], vec![1.0; 3], vec![1.0; 2]];
    assert!(impedance_covariance(&circuit, &params, &ragged, 100.0).is_none());
    assert!(covariance_from_fit(&circuit, &params, &[], 0.1).is_none());
}

#[test]
fn the_fit_exposes_the_jacobian_rank_and_relative_covariance() {
    let spectrum = noisy_spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 50, 0.01);
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let config = FitConfig {
        multistarts: 8,
        seed: 7,
        ..Default::default()
    };
    let (fit, diagnostics) =
        fit_circuit_with_diagnostics(&spectrum, &circuit, &rc_ranges(), &config).unwrap();
    assert_eq!(diagnostics.jacobian_rank, Some(3));
    let relative = diagnostics
        .relative_covariance
        .as_ref()
        .expect("the relative covariance is exported");
    assert_eq!(relative.len(), 3);
    for (index, parameter) in fit.parameters.iter().enumerate() {
        let sigma = parameter.std_error.unwrap();
        let expected = (sigma / parameter.value).powi(2);
        assert!(
            (relative[index][index] - expected).abs() <= 1e-12 * expected.max(1.0),
            "relative variance {} != {expected}",
            relative[index][index]
        );
    }
}

#[test]
fn fixed_parameters_keep_zero_columns_in_the_relative_covariance() {
    let covariance = vec![
        vec![1.0, 2.0, 0.0],
        vec![2.0, 4.0, 0.0],
        vec![0.0, 0.0, 9.0],
    ];
    let values = [2.0, 4.0, 3.0];
    let fixed = [false, false, true];
    let relative = relative_covariance(&covariance, &values, &fixed).unwrap();
    assert!((relative[0][0] - 0.25).abs() < 1e-12);
    assert!((relative[0][1] - 0.25).abs() < 1e-12);
    assert_eq!(relative[2][2], 0.0);
    assert_eq!(
        jacobian_rank_from_fit(
            &"R0-p(R1,C1)".parse::<Circuit>().unwrap(),
            &[10.0, 200.0, 1e-3],
            &[(1.0, 10.0, -0.1), (10.0, 9.0, -0.2)],
            Weighting::Unit,
            &[false, false, true],
            1e-10,
        ),
        Some(2)
    );
}
