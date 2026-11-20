//! Integration tests of the circuit parser, the AST and impedance evaluation.

use eis_core::{complex_tanh, Circuit, ElementKind, MAX_DEPTH, MAX_ELEMENTS};
use num_complex::Complex64;

fn parse(code: &str) -> Circuit {
    code.parse()
        .unwrap_or_else(|error| panic!("{code}: {error}"))
}

#[test]
fn sim() {
    let c = parse("R0-p(R1,CPE1)");
    assert_eq!(c.param_count(), 4);
    assert!(c.impedance(1.0, &[5., 100., 1e-3, 0.8]).re.is_finite());
}

#[test]
fn parse_parallel_topology() {
    let c = parse("R0-p(R1,CPE1)-Wo1");
    assert_eq!(c.elements().len(), 4);
    assert_eq!(c.param_count(), 6);
    let names = c
        .elements()
        .iter()
        .map(|element| element.name.as_str())
        .collect::<Vec<_>>();
    assert_eq!(names, ["R0", "R1", "CPE1", "Wo1"]);
    let z = c.impedance(1.0, &[5., 100., 1e-3, 0.8, 1., 1.]);
    assert!(z.re.is_finite() && z.im.is_finite());
}

#[test]
fn nested_parallel_matches_manual_formula() {
    let c = parse("R0-p(R1,CPE1)-p(R2,W1)");
    assert_eq!(c.param_count(), 6);
    let names = c
        .elements()
        .iter()
        .map(|element| element.name.as_str())
        .collect::<Vec<_>>();
    assert_eq!(names, ["R0", "R1", "CPE1", "R2", "W1"]);

    let p = [5.0, 100.0, 1e-3, 0.8, 30.0, 7.0];
    let f = 3.0;
    let w = std::f64::consts::TAU * f;
    let j = Complex64::new(0.0, 1.0);
    let par = |a: Complex64, b: Complex64| 1.0 / (1.0 / a + 1.0 / b);
    let cpe = 1.0 / (p[2] * (j * w).powf(p[3]));
    let warburg = Complex64::new(1.0, -1.0) * p[5] / w.sqrt();
    let expected = Complex64::new(p[0], 0.0)
        + par(Complex64::new(p[1], 0.0), cpe)
        + par(Complex64::new(p[4], 0.0), warburg);
    let got = c.impedance(f, &p);
    assert!((got - expected).norm() < 1e-12, "{got} != {expected}");
}

#[test]
fn series_inside_parallel() {
    let c = parse("R0-p(R1-L1,CPE1)");
    assert_eq!(c.param_count(), 5);
    let names = c
        .elements()
        .iter()
        .map(|element| element.name.as_str())
        .collect::<Vec<_>>();
    assert_eq!(names, ["R0", "R1", "L1", "CPE1"]);

    let p = [1.0, 2.0, 3.0, 1e-3, 0.9];
    let f = 10.0;
    let w = std::f64::consts::TAU * f;
    let j = Complex64::new(0.0, 1.0);
    let expected = Complex64::new(p[0], 0.0)
        + 1.0 / (1.0 / (Complex64::new(p[1], 0.0) + j * w * p[2]) + p[3] * (j * w).powf(p[4]));
    let got = c.impedance(f, &p);
    assert!((got - expected).norm() < 1e-12, "{got} != {expected}");
}

#[test]
fn element_impedance_matches_closed_forms() {
    let w = std::f64::consts::TAU * 2.0;
    let j = Complex64::new(0.0, 1.0);
    assert!((ElementKind::R.impedance_at(w, &[7.0]) - Complex64::new(7.0, 0.0)).norm() < 1e-12);
    assert!((ElementKind::C.impedance_at(w, &[1e-3]) - 1.0 / (j * w * 1e-3)).norm() < 1e-12);
    assert!((ElementKind::L.impedance_at(w, &[2e-6]) - j * w * 2e-6).norm() < 1e-12);
    let la = ElementKind::InductorAnomalous.impedance_at(w, &[2e-6, 0.9]);
    assert!((la - 2e-6 * (j * w).powf(0.9)).norm() < 1e-12);
    let cpe = ElementKind::Cpe.impedance_at(w, &[3e-3, 0.85]);
    assert!((cpe - 1.0 / (3e-3 * (j * w).powf(0.85))).norm() < 1e-12);
    let w_diff = ElementKind::W.impedance_at(w, &[0.5]);
    assert!((w_diff - Complex64::new(1.0, -1.0) * 0.5 / w.sqrt()).norm() < 1e-12);
    let gerischer = ElementKind::Gerischer.impedance_at(w, &[4.0, 0.25]);
    assert!((gerischer - 4.0 / (1.0 + j * w * 0.25).sqrt()).norm() < 1e-12);
}

#[test]
fn gerischer_parses_and_matches_the_closed_form() {
    // `G` is the Gerischer element of the BatteryDEV taxonomy:
    // `Z = R / sqrt(1 + j ω τ)`.
    let c = parse("R0-G1");
    assert_eq!(c.param_count(), 3);
    let names = c
        .elements()
        .iter()
        .map(|element| element.name.as_str())
        .collect::<Vec<_>>();
    assert_eq!(names, ["R0", "G1"]);
    let frequency = 10.0;
    let w = 2.0 * std::f64::consts::PI * frequency;
    let j = Complex64::new(0.0, 1.0);
    let z = c.impedance(frequency, &[5.0, 2.0, 0.5]);
    let expected = Complex64::new(5.0, 0.0) + 2.0 / (1.0 + j * w * 0.5).sqrt();
    assert!((z - expected).norm() < 1e-12);
    // Low-frequency limit: the Gerischer impedance tends to its resistance.
    let low = ElementKind::Gerischer.impedance_at(1e-9, &[2.0, 0.5]);
    assert!((low.re - 2.0).abs() < 1e-6 && low.im.abs() < 1e-6);
}

#[test]
fn taxonomy_codes_match_explicit_formulas() {
    // Same parameters and formulas as the default taxonomy of `eis-ml`; this
    // protects the parameter order of the AST.
    let f = 12.0;
    let w = std::f64::consts::TAU * f;
    let j = Complex64::new(0.0, 1.0);
    let par = |a: Complex64, b: Complex64| 1.0 / (1.0 / a + 1.0 / b);
    let cpe = |q: f64, n: f64| 1.0 / (q * (j * w).powf(n));
    let warburg = |sigma: f64| Complex64::new(1.0, -1.0) * sigma / w.sqrt();
    let finite = |r: f64, tau: f64, open: bool| {
        let x = (j * w * tau).sqrt();
        if open {
            r / (x * complex_tanh(x))
        } else {
            r * complex_tanh(x) / x
        }
    };

    let cases: [(&str, Vec<f64>, Complex64); 7] = [
        (
            "R0-p(R1,CPE1)",
            vec![5.0, 100.0, 1e-3, 0.8],
            Complex64::new(5.0, 0.0) + par(Complex64::new(100.0, 0.0), cpe(1e-3, 0.8)),
        ),
        (
            "R0-p(R1,C1)",
            vec![5.0, 100.0, 1e-3],
            Complex64::new(5.0, 0.0) + par(Complex64::new(100.0, 0.0), 1.0 / (j * w * 1e-3)),
        ),
        (
            "R0-p(R1,CPE1)-p(R2,CPE2)",
            vec![5.0, 100.0, 1e-3, 0.8, 30.0, 2e-4, 0.9],
            Complex64::new(5.0, 0.0)
                + par(Complex64::new(100.0, 0.0), cpe(1e-3, 0.8))
                + par(Complex64::new(30.0, 0.0), cpe(2e-4, 0.9)),
        ),
        (
            "R0-p(R1,CPE1)-W1",
            vec![5.0, 100.0, 1e-3, 0.8, 7.0],
            Complex64::new(5.0, 0.0)
                + par(Complex64::new(100.0, 0.0), cpe(1e-3, 0.8))
                + warburg(7.0),
        ),
        (
            "R0-p(R1,CPE1)-Wo1",
            vec![5.0, 100.0, 1e-3, 0.8, 1e4, 1e5],
            Complex64::new(5.0, 0.0)
                + par(Complex64::new(100.0, 0.0), cpe(1e-3, 0.8))
                + finite(1e4, 1e5, true),
        ),
        (
            "R0-p(R1,CPE1)-Ws1",
            vec![5.0, 100.0, 1e-3, 0.8, 1e4, 1e5],
            Complex64::new(5.0, 0.0)
                + par(Complex64::new(100.0, 0.0), cpe(1e-3, 0.8))
                + finite(1e4, 1e5, false),
        ),
        (
            "R0-L0-p(R1,CPE1)",
            vec![5.0, 2e-6, 100.0, 1e-3, 0.8],
            Complex64::new(5.0, 0.0)
                + j * w * 2e-6
                + par(Complex64::new(100.0, 0.0), cpe(1e-3, 0.8)),
        ),
    ];

    for (code, params, expected) in cases {
        let circuit = parse(code);
        assert_eq!(circuit.param_count(), params.len(), "{code}");
        let got = circuit.impedance(f, &params);
        assert!(
            (got - expected).norm() < 1e-12,
            "{code}: {got} != {expected}"
        );
    }
}

#[test]
fn display_round_trips() {
    for code in [
        "R0-p(R1,CPE1)",
        "R0-p(R1,CPE1)-p(R2,C2)",
        "R0-p(R1-L1,CPE1)-Wo1",
    ] {
        let circuit = parse(code);
        let rendered = circuit.root.to_string();
        let reparsed = parse(&rendered);
        assert_eq!(circuit.root, reparsed.root);
        assert_eq!(rendered, code);
    }
}

#[test]
fn finite_warburg_stays_finite_at_high_frequency() {
    for code in ["R0-p(R1,CPE1)-Wo1", "R0-p(R1,CPE1)-Ws1"] {
        let c = parse(code);
        for f in [1e-3, 1.0, 1e6] {
            let z = c.impedance(f, &[5., 100., 1e-3, 0.8, 1e4, 1e5]);
            assert!(z.re.is_finite() && z.im.is_finite(), "{code} @ {f} Hz: {z}");
        }
    }
}

#[test]
fn parser_rejects_invalid_codes() {
    for code in [
        "",
        "R0-X1",
        "R0-",
        "-R0",
        "R0--R1",
        "p(R1)",
        "p()",
        "p(R1,)",
        "R0-p(R1,CPE1",
        "R0-p(R1,CPE1))",
        "R0 R1",
        "R0-p(R1,CPE1)-",
        "R",
        "R0-p(R1,C)",
    ] {
        assert!(code.parse::<Circuit>().is_err(), "should fail: '{code}'");
    }
}

#[test]
fn parser_enforces_max_depth_boundary() {
    let mut accepted = "R0".to_string();
    for i in 0..MAX_DEPTH - 1 {
        accepted = format!("p({accepted},R{})", i + 1);
    }
    let circuit = parse(&accepted);
    assert_eq!(circuit.depth(), MAX_DEPTH);

    let rejected = format!("p({accepted},R{MAX_DEPTH})");
    assert!(
        rejected.parse::<Circuit>().is_err(),
        "depth {} must fail",
        MAX_DEPTH + 1
    );
}

#[test]
fn parser_rejects_duplicate_ids() {
    assert!("R0-R0".parse::<Circuit>().is_err());
    assert!("R0-p(R1,R1)".parse::<Circuit>().is_err());
}

#[test]
fn parser_enforces_limits() {
    let mut code = "R0".to_string();
    for i in 0..MAX_DEPTH + 2 {
        code = format!("p({code},R{})", i + 1);
    }
    assert!(code.parse::<Circuit>().is_err(), "unbounded depth");

    let too_many = (0..=MAX_ELEMENTS)
        .map(|i| format!("R{i}"))
        .collect::<Vec<_>>()
        .join("-");
    assert!(
        too_many.parse::<Circuit>().is_err(),
        "unbounded element count"
    );
}

#[test]
fn a_constant_phase_inductance_parses_and_is_an_inductance_at_unit_exponent() {
    let circuit: Circuit = "R0-La0-p(R1,CPE1)".parse().expect("La parses");
    assert_eq!(circuit.param_count(), 6);
    let w = std::f64::consts::TAU * 1e4;
    let j = Complex64::new(0.0, 1.0);
    let la = ElementKind::InductorAnomalous.impedance_at(w, &[3e-7, 1.0]);
    assert!((la - j * w * 3e-7).norm() < 1e-15);
    // Below unit exponent the element dissipates: its resistance rises with
    // frequency, which an ideal inductance cannot do.
    let low = ElementKind::InductorAnomalous.impedance_at(w, &[3e-7, 0.9]);
    let high = ElementKind::InductorAnomalous.impedance_at(10.0 * w, &[3e-7, 0.9]);
    assert!(low.re > 0.0 && high.re > low.re && high.im > 0.0);
}
