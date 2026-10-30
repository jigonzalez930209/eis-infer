//! The parameter ranges derived from the DRT's peaks.
//!
//! The engine reads the DRT's **in-band** peaks: a relaxation outside the
//! measured band is the tail the band cannot resolve, not an arc of the
//! circuit.

use super::super::candidates::data_ranges;
use super::tests::test_spectrum;
use eis_core::Circuit;
use eis_fit::drt::{DrtMethod, DrtPeak, DrtReport};

/// Two DRT peaks with very different contributions (1e-3 and 1e0).
///
/// Both peaks lie **inside the measured band** of `test_spectrum` (1e-2 to
/// 1e4 Hz, so 1.6e-5 s to 15.9 s): a real DRT report cannot carry a peak
/// outside the band it was computed on, and the engine reads the in-band
/// peaks only.
fn two_peak_drt() -> DrtReport {
    DrtReport {
        method: DrtMethod::default(),
        tau_s: vec![1e-3, 1e1],
        gamma: vec![1e-3, 1e0],
        regularization: 1e-6,
        regularization_grid: vec![1e-6],
        residual_rms: 1e-4,
        polarization_resistance_ohm: 1.0,
        series_resistance_ohm: 10.0,
        inductance_h: 0.0,
        inductive: false,
        discarded_peaks: Vec::new(),
        peaks: vec![
            DrtPeak {
                tau_s: 1e-3,
                frequency_hz: 1.0 / (std::f64::consts::TAU * 1e-3),
                amplitude: 1e-3,
                width_decades: 1.0,
                persistence: 1.0,
                amplitude_std: 0.0,
            },
            DrtPeak {
                tau_s: 1e1,
                frequency_hz: 1.0 / (std::f64::consts::TAU * 1e1),
                amplitude: 1e0,
                width_decades: 1.0,
                persistence: 1.0,
                amplitude_std: 0.0,
            },
        ],
        warnings: Vec::new(),
    }
}

#[test]
fn multi_arc_bulk_resistance_uses_its_own_peak() {
    let circuit = "R0-p(R1,CPE1)-p(R2,CPE2)"
        .parse::<Circuit>()
        .expect("valid circuit");
    let spectrum = test_spectrum();
    let drt = two_peak_drt();
    let ranges = data_ranges(&circuit, &spectrum, &drt);
    // Depth-first order: R0, R1, CPE1.Q, CPE1.n, R2, CPE2.Q, CPE2.n.
    assert_eq!(ranges.len(), 7);
    let ln10 = std::f64::consts::LN_10;
    let c0 = 1e-3 * ln10;
    let c1 = ln10;
    assert!((ranges[1].0 - c0 * 0.005).abs() <= c0 * 0.005 * 1e-12);
    assert!((ranges[1].1 - c0 * 200.0).abs() <= c0 * 200.0 * 1e-12);
    // R2 opens the second arc block: it must read peak 1, not the previous
    // arc's peak 0.
    assert!(
        (ranges[4].0 - c1 * 0.005).abs() <= c1 * 0.005 * 1e-12,
        "R2 lower bound {:?} is not derived from the second peak",
        ranges[4]
    );
    assert!(
        (ranges[4].1 - c1 * 200.0).abs() <= c1 * 200.0 * 1e-12,
        "R2 upper bound {:?} is not derived from the second peak",
        ranges[4]
    );
    // CPE2 (Q, then the exponent) also reads peak 1.
    let q1 = 1e1f64.powf(0.8) / c1;
    assert!(
        (ranges[5].0 - q1 / 1e6).abs() <= q1 / 1e6 * 1e-12,
        "CPE2 Q lower bound {:?} is not derived from the second peak",
        ranges[5]
    );
    assert!(
        (ranges[5].1 - q1 * 1e6).abs() <= q1 * 1e6 * 1e-12,
        "CPE2 Q upper bound {:?} is not derived from the second peak",
        ranges[5]
    );
    assert_eq!(ranges[6], (0.4, 1.0));
}
