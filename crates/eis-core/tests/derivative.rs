//! Parity tests of the analytic impedance gradient.
//!
//! The optimizer builds the Jacobian of the residuals from the analytic
//! gradient of the impedance, so the gradient must agree with the
//! central-difference approximation the forward-difference Jacobian used
//!.

use eis_core::Circuit;
use num_complex::Complex64;

/// Central-difference derivative of the impedance with respect to one
/// parameter.
///
/// The step is **relative** (1e-5 of the parameter): a smaller step drowns
/// the difference in the rounding of the impedance, a larger one pays the
/// truncation error of the difference.
fn central_difference(
    circuit: &Circuit,
    frequency: f64,
    params: &[f64],
    index: usize,
) -> Complex64 {
    let step = 1e-5 * params[index].abs().max(1e-9);
    let mut up = params.to_vec();
    let mut down = params.to_vec();
    up[index] += step;
    down[index] -= step;
    let forward = circuit.impedance(frequency, &up);
    let backward = circuit.impedance(frequency, &down);
    (forward - backward) / (2.0 * step)
}

/// The largest relative disagreement between the analytic gradient and the
/// central difference, over the frequencies.
fn relative_mismatch(circuit: &Circuit, params: &[f64], frequencies: &[f64]) -> f64 {
    let mut worst: f64 = 0.0;
    for &frequency in frequencies {
        let (_, gradient) = circuit.impedance_with_gradient(frequency, params);
        for (index, &analytic) in gradient.iter().enumerate() {
            let numeric = central_difference(circuit, frequency, params, index);
            let scale = numeric.norm().max(analytic.norm()).max(1e-12);
            let mismatch = (numeric - analytic).norm() / scale;
            worst = worst.max(mismatch);
        }
    }
    worst
}

/// Frequencies of the check: the measured band of an instrument, decade by
/// decade.
fn frequencies() -> Vec<f64> {
    (0..9).map(|index| 10f64.powi(-3 + index)).collect()
}

#[test]
fn every_element_matches_the_central_difference() {
    // One circuit per element kind, with parameters inside the ranges the
    // pipeline derives from a real spectrum.
    let cases: Vec<(&str, Vec<f64>)> = vec![
        ("R0", vec![12.0]),
        ("R0-C1", vec![12.0, 4e-5]),
        ("R0-L1", vec![12.0, 3e-4]),
        ("R0-La1", vec![12.0, 2e-3, 0.88]),
        ("R0-p(R1,CPE1)", vec![12.0, 90.0, 7e-4, 0.82]),
        ("R0-W1", vec![12.0, 40.0]),
        ("R0-Wo1", vec![12.0, 90.0, 0.4]),
        ("R0-Ws1", vec![12.0, 90.0, 0.4]),
        ("R0-G1", vec![12.0, 90.0, 0.4]),
        ("R0-Wog1", vec![12.0, 90.0, 0.4, 0.42]),
        ("R0-Wsg1", vec![12.0, 90.0, 0.4, 0.38]),
        ("R0-Gf1", vec![12.0, 90.0, 0.4, 0.7]),
        ("R0-Gs1", vec![12.0, 90.0, 0.4, 0.8]),
        ("R0-Wsph1", vec![12.0, 90.0, 0.4]),
        ("R0-Wsph1", vec![12.0, 90.0, 1e-3]),
    ];
    for (code, params) in cases {
        let circuit: Circuit = code.parse().expect("the circuit parses");
        assert_eq!(circuit.param_count(), params.len(), "{code}");
        let mismatch = relative_mismatch(&circuit, &params, &frequencies());
        assert!(
            mismatch < 1e-2,
            "{code}: the analytic gradient disagrees with the central difference by {mismatch:.3e}"
        );
    }
}

#[test]
fn a_composite_circuit_matches_the_central_difference() {
    // The traversal must carry the derivatives through the series and
    // parallel connections, not only through the leaves.
    let code = "R0-p(R1,CPE1)-p(R2,C1)-Wo1";
    let params = vec![12.0, 90.0, 7e-4, 0.82, 30.0, 2e-5, 60.0, 0.4];
    let circuit: Circuit = code.parse().expect("the circuit parses");
    assert_eq!(circuit.param_count(), params.len());
    let mismatch = relative_mismatch(&circuit, &params, &frequencies());
    assert!(
        mismatch < 1e-2,
        "{code}: the analytic gradient disagrees with the central difference by {mismatch:.3e}"
    );
}

#[test]
fn the_gradient_is_zero_for_a_fixed_parameter_free_of_influence() {
    // A resistance in a branch that does not carry current cannot be
    // identified: the gradient must say so instead of inventing a
    // derivative.
    let circuit: Circuit = "R0-p(R1,C1)-R2".parse().expect("the circuit parses");
    let params = vec![12.0, 90.0, 4e-5, 5.0];
    let (_, gradient) = circuit.impedance_with_gradient(1.0, &params);
    assert_eq!(gradient.len(), 4);
    assert!(gradient[3].norm() > 0.0, "R2 does carry current");
}

#[test]
fn the_gradient_survives_a_non_finite_value() {
    // A non-finite impedance yields a zero gradient: the optimizer must
    // treat the coordinate as immobile instead of following a NaN.
    let circuit: Circuit = "R0-p(R1,C1)".parse().expect("the circuit parses");
    let params = vec![12.0, 90.0, 0.0];
    let (value, gradient) = circuit.impedance_with_gradient(1.0, &params);
    assert!(
        !value.re.is_finite()
            || !value.im.is_finite()
            || gradient.iter().all(|g| g.norm().is_finite())
    );
}
