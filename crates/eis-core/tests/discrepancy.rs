//! Integration tests of the impedance-space discrepancy primitive.

use eis_core::discrepancy::{impedance_discrepancy, is_indistinguishable, response_discrepancy};
use eis_core::Circuit;

/// Frequencies of a decade-spaced window, in hertz.
fn window() -> Vec<f64> {
    (0..20).map(|index| 10.0f64.powi(index - 10)).collect()
}

#[test]
fn identical_circuits_have_no_discrepancy() {
    // `R0-p(R1,CPE1)` has four parameters: R0, R1, Q and the CPE exponent n.
    let circuit: Circuit = "R0-p(R1,CPE1)".parse().expect("parses");
    let parameters = [10.0, 90.0, 1e-3, 0.8];
    let discrepancy =
        impedance_discrepancy(&circuit, &parameters, &circuit, &parameters, &window())
            .expect("a discrepancy is computed");
    assert_eq!(discrepancy.max_relative, 0.0);
    assert_eq!(discrepancy.rms_relative, 0.0);
}

#[test]
fn the_discrepancy_is_invariant_under_a_global_scaling() {
    // Scaling every impedance by `k` scales the resistances by `k` and the
    // capacitances by `1/k`; the measure is modulus-relative, so the ratio
    // must not move.
    let reference: Circuit = "R0-p(R1,C1)".parse().expect("parses");
    let other: Circuit = "R0-p(R1,C1)-p(R2,C2)".parse().expect("parses");
    let factor = 100.0;
    let plain = impedance_discrepancy(
        &other,
        &[10.0, 90.0, 3e-4, 20.0, 400.0],
        &reference,
        &[10.0, 90.0, 3e-4],
        &window(),
    )
    .expect("a discrepancy is computed");
    let scaled = impedance_discrepancy(
        &other,
        &[
            10.0 * factor,
            90.0 * factor,
            3e-4 / factor,
            20.0 * factor,
            400.0 / factor,
        ],
        &reference,
        &[10.0 * factor, 90.0 * factor, 3e-4 / factor],
        &window(),
    )
    .expect("a discrepancy is computed");
    assert!(
        (plain.max_relative - scaled.max_relative).abs() < 1e-9,
        "{} {}",
        plain.max_relative,
        scaled.max_relative
    );
}

#[test]
fn a_different_model_departs_from_the_reference() {
    let reference: Circuit = "R0-p(R1,C1)".parse().expect("parses");
    let other: Circuit = "R0-p(R1,C1)-p(R2,C2)".parse().expect("parses");
    let discrepancy = impedance_discrepancy(
        &other,
        &[10.0, 90.0, 3e-4, 20.0, 400.0],
        &reference,
        &[10.0, 90.0, 3e-4],
        &window(),
    )
    .expect("a discrepancy is computed");
    assert!(discrepancy.max_relative > 0.0, "{discrepancy:?}");
    assert!(discrepancy.rms_relative > 0.0, "{discrepancy:?}");
    assert!(discrepancy.frequency_hz > 0.0, "{discrepancy:?}");
}

#[test]
fn a_parameter_mismatch_yields_no_discrepancy() {
    let circuit: Circuit = "R0-p(R1,C1)".parse().expect("parses");
    assert!(
        impedance_discrepancy(&circuit, &[10.0], &circuit, &[10.0, 90.0, 3e-4], &window())
            .is_none()
    );
}

#[test]
fn an_empty_window_yields_no_discrepancy() {
    let circuit: Circuit = "R0-p(R1,C1)".parse().expect("parses");
    assert!(impedance_discrepancy(
        &circuit,
        &[10.0, 90.0, 3e-4],
        &circuit,
        &[10.0, 90.0, 3e-4],
        &[]
    )
    .is_none());
}

#[test]
fn responses_of_different_lengths_yield_no_discrepancy() {
    let response = num_complex::Complex64::new(1.0, 0.0);
    assert!(response_discrepancy(&[response], &[response, response], &[1.0]).is_none());
    assert!(response_discrepancy(&[response], &[response], &[]).is_none());
}

#[test]
fn a_degenerate_reference_yields_no_discrepancy() {
    let response = num_complex::Complex64::new(0.0, 0.0);
    assert!(response_discrepancy(&[response], &[response], &[1.0]).is_none());
}

#[test]
fn indistinguishability_is_decided_by_the_tolerance() {
    let circuit: Circuit = "R0-p(R1,C1)".parse().expect("parses");
    let other: Circuit = "R0-p(R1,C1)-p(R2,C2)".parse().expect("parses");
    let discrepancy = impedance_discrepancy(
        &other,
        &[10.0, 90.0, 3e-4, 20.0, 400.0],
        &circuit,
        &[10.0, 90.0, 3e-4],
        &window(),
    )
    .expect("a discrepancy is computed");
    assert!(is_indistinguishable(
        &discrepancy,
        discrepancy.max_relative * 2.0
    ));
    assert!(!is_indistinguishable(
        &discrepancy,
        discrepancy.max_relative * 0.5
    ));
}
