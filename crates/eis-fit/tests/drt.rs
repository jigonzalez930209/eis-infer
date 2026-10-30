//! Integration tests of the public DRT API.

use eis_core::{Circuit, Point, Spectrum};
use eis_fit::{drt, DrtConfig, DrtReport};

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

#[test]
fn single_rc_recovers_relaxation_time() {
    let s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 5.0), 60);
    let report = drt(&s, &DrtConfig::default()).unwrap();
    let error = (report.polarization_resistance_ohm - 200.0).abs();
    assert!(error < 20.0, "R_pol={}", report.polarization_resistance_ohm);
    assert_eq!(report.peaks.len(), 1, "{:?}", report.peaks);
    let peak = &report.peaks[0];
    assert!((peak.tau_s - 0.2).abs() / 0.2 < 0.25, "tau={}", peak.tau_s);
    assert!(peak.persistence > 0.5, "persistence={}", peak.persistence);
    assert!(report.residual_rms < 0.01, "rms={}", report.residual_rms);
}

#[test]
fn two_arcs_give_two_peaks() {
    let s = spectrum(
        "R0-p(R1,C1)-p(R2,C2)",
        &[10.0, 100.0, 1e-2, 50.0, 1e-4],
        (-3.0, 5.0),
        80,
    );
    let report = drt(&s, &DrtConfig::default()).unwrap();
    assert_eq!(report.peaks.len(), 2, "{:?}", report.peaks);
    let mut taus = report
        .peaks
        .iter()
        .map(|peak| peak.tau_s)
        .collect::<Vec<_>>();
    taus.sort_by(f64::total_cmp);
    assert!((taus[0] - 0.005).abs() / 0.005 < 0.3, "{taus:?}");
    assert!((taus[1] - 1.0).abs() / 1.0 < 0.3, "{taus:?}");
}

#[test]
fn inductance_is_detected() {
    let s = spectrum(
        "R0-L0-p(R1,CPE1)",
        &[5.0, 2e-6, 100.0, 1e-3, 0.8],
        (-2.0, 5.0),
        60,
    );
    let report = drt(&s, &DrtConfig::default()).unwrap();
    assert!(report.inductive);
    assert!(
        report.inductance_h > 0.5e-6 && report.inductance_h < 4e-6,
        "L={}",
        report.inductance_h
    );
}

#[test]
fn pure_resistor_has_no_peaks() {
    let points = (0..10)
        .map(|k| Point {
            frequency_hz: 10f64.powi(k),
            z_re: 5.0,
            z_im: 0.0,
        })
        .collect();
    let s = Spectrum::new(points).unwrap();
    let report = drt(&s, &DrtConfig::default()).unwrap();
    assert!(report.peaks.is_empty(), "{:?}", report.peaks);
    assert!((report.series_resistance_ohm - 5.0).abs() < 0.1);
}

#[test]
fn deterministic_and_serializable() {
    let s = spectrum("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-3, 0.8], (-2.0, 6.0), 40);
    let a = drt(&s, &DrtConfig::default()).unwrap();
    let b = drt(&s, &DrtConfig::default()).unwrap();
    assert_eq!(a, b);
    let json = serde_json::to_string(&a).unwrap();
    let back: DrtReport = serde_json::from_str(&json).unwrap();
    assert_eq!(a, back);
}

#[test]
fn small_max_terms_caps_the_grid_without_panicking() {
    let s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 5.0), 60);
    let config = DrtConfig {
        max_terms: 8,
        ..DrtConfig::default()
    };
    let report = drt(&s, &config).expect("max_terms = 8 must be accepted");
    assert_eq!(report.tau_s.len(), 8);
    assert_eq!(report.gamma.len(), 8);
    // The default term cap is unchanged.
    let default_report = drt(&s, &DrtConfig::default()).unwrap();
    assert!(default_report.tau_s.len() > 8);
}

#[test]
fn empty_regularization_grid_is_rejected() {
    let s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 5.0), 60);
    let config = DrtConfig {
        regularization_grid: Some(Vec::new()),
        ..DrtConfig::default()
    };
    let error = drt(&s, &config).expect_err("an empty grid must be rejected");
    assert!(error.to_string().contains("regularization_grid"), "{error}");
}

#[test]
fn non_positive_regularization_grid_is_rejected() {
    let s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 5.0), 60);
    let config = DrtConfig {
        regularization_grid: Some(vec![0.0, 1e-3]),
        ..DrtConfig::default()
    };
    let error = drt(&s, &config).expect_err("a non-positive grid must be rejected");
    assert!(error.to_string().contains("regularization_grid"), "{error}");
}
