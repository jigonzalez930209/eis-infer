//! The in-band identifiable form of a circuit.

use eis_core::{commutative_signature, in_band_form, Band, Circuit};

const BAND: Band = Band {
    low_hz: 1e-2,
    high_hz: 1e5,
};

fn form(code: &str, values: &[f64]) -> (Circuit, Vec<f64>) {
    let circuit: Circuit = code.parse().expect("parses");
    in_band_form(&circuit, values, BAND).expect("a form exists")
}

fn signature(code: &str) -> String {
    commutative_signature(&code.parse::<Circuit>().expect("parses").root)
}

/// The largest relative impedance difference over the band.
fn mismatch(a: (&Circuit, &[f64]), b: (&Circuit, &[f64])) -> f64 {
    (0..=56)
        .map(|i| 1e-2 * 10f64.powf(i as f64 / 8.0))
        .map(|f| {
            let za = a.0.impedance(f, a.1);
            let zb = b.0.impedance(f, b.1);
            (za - zb).norm() / za.norm()
        })
        .fold(0.0, f64::max)
}

#[test]
fn an_element_with_its_corner_in_band_is_kept() {
    let values = [5.0, 100.0, 1e-4, 0.9, 80.0, 0.1];
    let (circuit, reduced) = form("R0-p(R1,CPE1)-Ws1", &values);
    assert_eq!(circuit.code, "R0-p(R1,CPE1)-Ws1");
    assert_eq!(reduced, values);
}

#[test]
fn a_transmissive_element_above_the_band_is_a_resistor() {
    // Corner at 160 MHz: three decades above the band.
    let original: Circuit = "R0-p(R1,CPE1)-Ws1".parse().expect("parses");
    let values = [5.0, 100.0, 1e-4, 0.9, 80.0, 1e-9];
    let (circuit, reduced) = form("R0-p(R1,CPE1)-Ws1", &values);
    // The limit resistor merges into the series resistance.
    assert_eq!(signature(&circuit.code), signature("R0-p(R1,CPE1)"));
    assert!((reduced[0] - 85.0).abs() < 1e-12);
    // The first-order term is ωτ/3 ≈ 2e-4 at the top of the band.
    assert!(mismatch((&original, &values), (&circuit, &reduced)) < 1e-3);
}

#[test]
fn a_reflective_element_above_the_band_is_a_capacitor() {
    let original: Circuit = "R0-p(R1,CPE1)-Wo1".parse().expect("parses");
    let values = [5.0, 100.0, 1e-4, 0.9, 80.0, 1e-9];
    let (circuit, reduced) = form("R0-p(R1,CPE1)-Wo1", &values);
    assert_eq!(signature(&circuit.code), signature("R0-p(R1,CPE1)-C1"));
    // R/3 in series is dropped from the form, so the match is to ~R/3.
    assert!(mismatch((&original, &values), (&circuit, &reduced)) < 0.3);
}

#[test]
fn a_finite_element_below_the_band_is_a_warburg_or_a_cpe() {
    // Corner at 1.6 µHz: four decades below the band.
    let values = [5.0, 100.0, 1e-4, 0.9, 80.0, 1e5];
    let original: Circuit = "R0-p(R1,CPE1)-Wo1".parse().expect("parses");
    let (circuit, reduced) = form("R0-p(R1,CPE1)-Wo1", &values);
    assert_eq!(signature(&circuit.code), signature("R0-p(R1,CPE1)-W1"));
    assert!(mismatch((&original, &values), (&circuit, &reduced)) < 1e-3);
    // An anomalous exponent becomes a CPE of that exponent.
    let values = [5.0, 100.0, 1e-4, 0.9, 80.0, 1e5, 0.4];
    let original: Circuit = "R0-p(R1,CPE1)-Wsg1".parse().expect("parses");
    let (circuit, reduced) = form("R0-p(R1,CPE1)-Wsg1", &values);
    assert_eq!(signature(&circuit.code), signature("R0-p(R1,CPE1)-CPE2"));
    assert!((reduced[5] - 0.4).abs() < 1e-12);
    assert!(mismatch((&original, &values), (&circuit, &reduced)) < 1e-3);
}

#[test]
fn a_half_order_cpe_is_a_warburg() {
    let values = [5.0, 100.0, 0.02, 0.5];
    let original: Circuit = "R0-p(R1,CPE1)".parse().expect("parses");
    let (circuit, reduced) = form("R0-p(R1,CPE1)", &values);
    assert_eq!(signature(&circuit.code), signature("R0-p(R1,W1)"));
    assert!(mismatch((&original, &values), (&circuit, &reduced)) < 1e-12);
}

#[test]
fn every_new_element_reaches_its_limits() {
    for (code, high, low) in [
        ("R0-Gf1", "R0", "R0-CPE1"),
        ("R0-Gs1", "R0", "R0-W1"),
        ("R0-Wsph1", "R0-C1", "R0-W1"),
        ("R0-Wog1", "R0-C1", "R0-CPE1"),
    ] {
        let third = if code.contains("Wsph") {
            vec![]
        } else {
            vec![0.7]
        };
        let mut above = vec![5.0, 80.0, 1e-9];
        above.extend(&third);
        let mut below = vec![5.0, 80.0, 1e5];
        below.extend(&third);
        let (reduced, _) = form(code, &above);
        assert_eq!(signature(&reduced.code), signature(high), "{code} above");
        let (reduced, _) = form(code, &below);
        // `Gs`'s third parameter is a length, so its asymptote is a Warburg.
        assert_eq!(signature(&reduced.code), signature(low), "{code} below");
    }
}

#[test]
fn invalid_input_is_rejected() {
    let circuit: Circuit = "R0-W1".parse().expect("parses");
    assert!(in_band_form(&circuit, &[1.0], BAND).is_none());
    let empty = Band {
        low_hz: 0.0,
        high_hz: 1.0,
    };
    assert!(in_band_form(&circuit, &[1.0, 2.0], empty).is_none());
}

#[test]
fn elements_are_matched_across_spellings() {
    use eis_core::edit::match_elements;
    let a: Circuit = "R0-p(R1,CPE1)-p(R2,C2)-W1".parse().expect("parses");
    let b: Circuit = "W9-p(C4,R7)-R5-p(CPE3,R8)".parse().expect("parses");
    let mut pairs = match_elements(&a.root, &b.root).expect("equal topologies");
    pairs.sort();
    assert_eq!(
        pairs,
        [
            ("C2", "C4"),
            ("CPE1", "CPE3"),
            ("R0", "R5"),
            ("R1", "R8"),
            ("R2", "R7"),
            ("W1", "W9"),
        ]
        .map(|(x, y)| (x.to_string(), y.to_string()))
    );
    let other: Circuit = "R0-p(R1,CPE1)-W1".parse().expect("parses");
    assert!(match_elements(&a.root, &other.root).is_none());
}
