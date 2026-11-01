//! Closed-form identities of the distributed elements.
//!
//! The generalised elements must reduce to the classical ones at their
//! special exponents, and every element must reach its documented limits;
//! the candidate neighbourhood and the benchmark's in-band labels rely on
//! these identities.

use eis_core::{Circuit, ElementKind};
use num_complex::Complex64;

const TAU: f64 = std::f64::consts::TAU;

fn close(a: Complex64, b: Complex64, tolerance: f64) -> bool {
    (a - b).norm() <= tolerance * b.norm().max(1e-300)
}

fn omegas() -> Vec<f64> {
    (0..13).map(|index| TAU * 10f64.powi(-4 + index)).collect()
}

#[test]
fn generalised_elements_reduce_to_the_classical_ones() {
    for w in omegas() {
        let (r, tau) = (37.0, 0.8);
        assert!(close(
            ElementKind::WoGeneral.impedance_at(w, &[r, tau, 0.5]),
            ElementKind::Wo.impedance_at(w, &[r, tau]),
            1e-10
        ));
        assert!(close(
            ElementKind::WsGeneral.impedance_at(w, &[r, tau, 0.5]),
            ElementKind::Ws.impedance_at(w, &[r, tau]),
            1e-10
        ));
        assert!(close(
            ElementKind::GerischerFractal.impedance_at(w, &[r, tau, 0.5]),
            ElementKind::Gerischer.impedance_at(w, &[r, tau]),
            1e-10
        ));
        // A long finite Gerischer is the semi-infinite one.
        assert!(close(
            ElementKind::GerischerFinite.impedance_at(w, &[r, tau, 40.0]),
            ElementKind::Gerischer.impedance_at(w, &[r, tau]),
            1e-10
        ));
    }
}

#[test]
fn fractal_gerischer_with_unit_exponent_is_a_parallel_rc() {
    let (r, tau) = (12.0, 3e-3);
    let rc: Circuit = "p(R1,C1)".parse().expect("parses");
    for w in omegas() {
        let expected = rc.impedance(w / TAU, &[r, tau / r]);
        let z = ElementKind::GerischerFractal.impedance_at(w, &[r, tau, 1.0]);
        assert!(close(z, expected, 1e-10));
    }
}

#[test]
fn every_diffusion_element_is_a_warburg_far_above_its_corner() {
    // R/√(j ω τ) = σ (1 - j)/√ω with σ = R/√(2τ).
    let (r, tau): (f64, f64) = (50.0, 10.0);
    let w = TAU * 1e4;
    let warburg = ElementKind::W.impedance_at(w, &[r / (2.0 * tau).sqrt()]);
    for kind in [
        ElementKind::Wo,
        ElementKind::Ws,
        ElementKind::Gerischer,
        ElementKind::WarburgSpherical,
    ] {
        let z = kind.impedance_at(w, &[r, tau]);
        assert!(close(z, warburg, 1e-2), "{kind:?}: {z} vs {warburg}");
    }
    for kind in [ElementKind::WoGeneral, ElementKind::WsGeneral] {
        let z = kind.impedance_at(w, &[r, tau, 0.5]);
        assert!(close(z, warburg, 1e-2), "{kind:?}");
    }
}

#[test]
fn low_frequency_limits() {
    let (r, tau) = (20.0, 0.5);
    let w = TAU * 1e-7;
    let j = Complex64::new(0.0, 1.0);
    // Transmissive: a resistance R.
    let ws = ElementKind::WsGeneral.impedance_at(w, &[r, tau, 0.4]);
    assert!(close(ws, Complex64::new(r, 0.0), 1e-3));
    // Reflective: R/3 in series with C = τ/R (φ = ½).
    let wo = ElementKind::WoGeneral.impedance_at(w, &[r, tau, 0.5]);
    assert!(close(wo, r / 3.0 + 1.0 / (j * w * (tau / r)), 1e-6));
    // Spherical: R/5 in series with C = τ/(3R).
    let sph = ElementKind::WarburgSpherical.impedance_at(w, &[r, tau]);
    let expected = r / 5.0 + 1.0 / (j * w * (tau / (3.0 * r)));
    assert!(close(sph, expected, 1e-6), "{sph} vs {expected}");
    assert!((sph.re - r / 5.0).abs() < 1e-3 * r, "{sph}");
    // Finite Gerischer: R / tanh(φ).
    let gs = ElementKind::GerischerFinite.impedance_at(w, &[r, tau, 0.7]);
    assert!(close(gs, Complex64::new(r / 0.7f64.tanh(), 0.0), 1e-6));
}

#[test]
fn spherical_series_branch_is_continuous() {
    // The Taylor branch and the closed form agree across the switch.
    let (r, tau) = (1.0, 1.0);
    let below = TAU * 1e-2_f64.powi(2) / TAU * 0.999_f64.powi(2);
    let above = TAU * 1e-2_f64.powi(2) / TAU * 1.001_f64.powi(2);
    let a = ElementKind::WarburgSpherical.impedance_at(below, &[r, tau]);
    let b = ElementKind::WarburgSpherical.impedance_at(above, &[r, tau]);
    assert!(close(a, b, 5e-3), "{a} vs {b}");
}

#[test]
fn tokens_round_trip_and_classify() {
    for (code, kind, count) in [
        ("Wog1", ElementKind::WoGeneral, 3),
        ("Wsg1", ElementKind::WsGeneral, 3),
        ("Gf1", ElementKind::GerischerFractal, 3),
        ("Gs1", ElementKind::GerischerFinite, 3),
        ("Wsph1", ElementKind::WarburgSpherical, 2),
    ] {
        let circuit: Circuit = format!("R0-{code}").parse().expect("parses");
        let element = circuit.elements()[1].clone();
        assert_eq!(element.kind, kind);
        assert_eq!(kind.param_count(), count);
        assert_eq!(kind.parameter_suffixes().len(), count);
        assert!(kind.is_diffusion());
        assert!(kind.is_extended());
        assert!(circuit.uses_extended_elements());
        assert_eq!(format!("{}1", kind.token()), code);
        assert_eq!(eis_core::equivalence_signature(&circuit.root), "s(R-D)");
    }
    for kind in [
        ElementKind::R,
        ElementKind::C,
        ElementKind::L,
        ElementKind::Cpe,
    ] {
        assert!(!kind.is_diffusion());
    }
}
