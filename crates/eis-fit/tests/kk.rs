//! Integration tests of the public Lin-KK API.

use eis_core::{Circuit, Point, Spectrum};
use eis_fit::{lin_kk, KkConfig, KkReport, Weighting};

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
fn rc_spectrum_passes() {
    let s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 5.0), 60);
    let report = lin_kk(&s, &KkConfig::default()).unwrap();
    assert_eq!(report.status, "pass", "{report:?}");
    assert!(report.relative_rms < 0.01, "rms={}", report.relative_rms);
    assert!(!report.suspected_drift);
    assert!(!report.relative_rms_by_terms.is_empty());
}

#[test]
fn single_point_artifact_is_localized() {
    let mut s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 5.0), 60);
    let index = 30;
    let frequency = s.points[index].frequency_hz;
    s.points[index].z_re *= 1.5;
    let report = lin_kk(&s, &KkConfig::default()).unwrap();
    assert_ne!(report.status, "pass", "{report:?}");
    assert!(
        report
            .problematic_frequencies_hz
            .iter()
            .any(|f| (f - frequency).abs() < 1e-9),
        "artifact at {frequency} Hz was not localized"
    );
}

#[test]
fn low_frequency_drift_is_detected() {
    let mut s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 5.0), 60);
    let lo = s.points.first().unwrap().frequency_hz.log10();
    let hi = s.points.last().unwrap().frequency_hz.log10();
    for point in &mut s.points {
        let q = (point.frequency_hz.log10() - lo) / (hi - lo);
        if q < 0.2 {
            point.z_re *= 1.15;
            point.z_im *= 1.15;
        }
    }
    let report = lin_kk(&s, &KkConfig::default()).unwrap();
    assert!(report.suspected_drift, "{report:?}");
    assert!(
        report.warnings.iter().any(|w| w.contains("drift")),
        "{:?}",
        report.warnings
    );
}

#[test]
fn deterministic_and_serializable() {
    let s = spectrum("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-3, 0.8], (-2.0, 6.0), 40);
    let a = lin_kk(&s, &KkConfig::default()).unwrap();
    let b = lin_kk(&s, &KkConfig::default()).unwrap();
    assert_eq!(a, b);
    let json = serde_json::to_string(&a).unwrap();
    let back: KkReport = serde_json::from_str(&json).unwrap();
    assert_eq!(a, back);
}

#[test]
fn works_without_extra_terms_and_with_few_points() {
    let s = spectrum("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-3, 0.8], (0.0, 4.0), 4);
    let config = KkConfig {
        with_inductance: false,
        with_capacitance: false,
        weighting: Weighting::Unit,
        ..Default::default()
    };
    let report = lin_kk(&s, &config).unwrap();
    assert!(report.relative_rms.is_finite());
    assert!(report.relative_rms_by_terms.len() <= 3);
}

#[test]
fn schoenleber_ladder_reaches_the_cutoff() {
    let s = spectrum("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-3, 0.8], (-2.0, 6.0), 40);
    let report = lin_kk(&s, &KkConfig::default()).unwrap();
    let m = report.schoenleber_m.expect("scan enabled by default");
    let mu = report.schoenleber_mu.expect("mu reported");
    assert!((1..=50).contains(&m), "M {m}");
    assert!(mu < 0.85, "mu {mu} did not reach the cutoff");
}

#[test]
fn schoenleber_scan_can_be_disabled() {
    let s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 5.0), 40);
    let config = KkConfig {
        schoenleber_max_terms: 0,
        ..KkConfig::default()
    };
    let report = lin_kk(&s, &config).unwrap();
    assert!(report.schoenleber_m.is_none() && report.schoenleber_mu.is_none());
}

#[test]
fn robust_reweighting_protects_the_clean_points() {
    let mut s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 5.0), 60);
    let index = 30;
    s.points[index].z_re *= 1.5;
    let base = KkConfig {
        with_inductance: false,
        with_capacitance: false,
        weighting: Weighting::Unit,
        ..KkConfig::default()
    };
    let robust = KkConfig {
        robust: true,
        ..base.clone()
    };
    let plain = lin_kk(&s, &base).unwrap();
    let robust_report = lin_kk(&s, &robust).unwrap();
    assert!(!plain.robust);
    assert!(robust_report.robust);
    let clean = |report: &eis_fit::KkReport| {
        let mut values = report
            .points
            .iter()
            .enumerate()
            .filter(|(i, _)| *i != index)
            .map(|(_, point)| point.relative_residual)
            .collect::<Vec<_>>();
        values.sort_by(f64::total_cmp);
        values[values.len() / 2]
    };
    assert!(
        clean(&robust_report) <= clean(&plain),
        "robust {} plain {}",
        clean(&robust_report),
        clean(&plain)
    );
}
