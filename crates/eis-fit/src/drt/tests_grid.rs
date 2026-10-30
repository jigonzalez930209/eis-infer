//! Tests of the DRT's time-constant grid and of the in-band reading of the
//! distribution.
//!
//! The grid of a measured band cannot represent a relaxation faster than the
//! fastest measured frequency or slower than the slowest one: the solution
//! then piles its mass up on the boundary cell, which reads as a
//! distribution with no resolved structure.

use super::super::{drt, DrtConfig, DrtPeak, DrtReport};
use crate::drt::DrtMethod;
use eis_core::{Circuit, Point, Spectrum};

/// A spectrum of a single RC arc over 1e-2 to 1e4 Hz.
fn arc_spectrum() -> Spectrum {
    let circuit = "R0-p(R1,C1)".parse::<Circuit>().expect("valid circuit");
    let parameters = [10.0, 100.0, 1e-3];
    let points = (0..30)
        .map(|index| {
            let frequency_hz = 10f64.powf(-2.0 + 6.0 * index as f64 / 29.0);
            let impedance = circuit.impedance(frequency_hz, &parameters);
            Point {
                frequency_hz,
                z_re: impedance.re,
                z_im: impedance.im,
            }
        })
        .collect::<Vec<_>>();
    Spectrum::new(points).expect("valid spectrum")
}

/// The fastest and the slowest measured time constants of a spectrum.
fn band(spectrum: &Spectrum) -> (f64, f64) {
    let mut frequencies = spectrum
        .points
        .iter()
        .map(|point| point.frequency_hz)
        .collect::<Vec<_>>();
    frequencies.sort_by(f64::total_cmp);
    let tau_min = 1.0 / (std::f64::consts::TAU * frequencies[frequencies.len() - 1]);
    let tau_max = 1.0 / (std::f64::consts::TAU * frequencies[0]);
    (tau_min, tau_max)
}

#[test]
fn the_grid_stops_at_the_measured_band_by_default() {
    let spectrum = arc_spectrum();
    let report = drt(&spectrum, &DrtConfig::default()).expect("the DRT runs");
    let (tau_min, tau_max) = band(&spectrum);
    assert!(
        (report.tau_s[0] - tau_min).abs() <= tau_min * 1e-9,
        "the grid starts at {} instead of {tau_min}",
        report.tau_s[0]
    );
    let last = report.tau_s[report.tau_s.len() - 1];
    assert!(
        (last - tau_max).abs() <= tau_max * 1e-9,
        "the grid ends at {last} instead of {tau_max}"
    );
}

#[test]
fn the_extension_widens_the_grid_on_both_sides() {
    let spectrum = arc_spectrum();
    let config = DrtConfig {
        tau_extension_decades: 2.0,
        ..DrtConfig::default()
    };
    let report = drt(&spectrum, &config).expect("the DRT runs");
    let (tau_min, tau_max) = band(&spectrum);
    assert!(
        report.tau_s[0] <= tau_min / 99.0,
        "the grid starts at {} instead of below {tau_min}",
        report.tau_s[0]
    );
    let last = report.tau_s[report.tau_s.len() - 1];
    assert!(
        last >= tau_max * 99.0,
        "the grid ends at {last} instead of above {tau_max}"
    );
}

#[test]
fn a_negative_extension_is_rejected() {
    let spectrum = arc_spectrum();
    let config = DrtConfig {
        tau_extension_decades: -1.0,
        ..DrtConfig::default()
    };
    assert!(drt(&spectrum, &config).is_err());
}

#[test]
fn the_in_band_peaks_exclude_the_tail() {
    let mut report = DrtReport {
        method: DrtMethod::default(),
        tau_s: Vec::new(),
        gamma: Vec::new(),
        regularization: 1e-3,
        regularization_grid: Vec::new(),
        residual_rms: 0.0,
        polarization_resistance_ohm: 0.0,
        series_resistance_ohm: 0.0,
        inductance_h: 0.0,
        inductive: false,
        peaks: Vec::new(),
        discarded_peaks: Vec::new(),
        warnings: Vec::new(),
    };
    for tau_s in [1e-4, 1e0, 1e4] {
        report.peaks.push(DrtPeak {
            tau_s,
            frequency_hz: 1.0 / (std::f64::consts::TAU * tau_s),
            amplitude: 1.0,
            width_decades: 1.0,
            persistence: 1.0,
            amplitude_std: 0.0,
        });
    }
    let in_band = report.in_band_peaks(1e-5, 1e1);
    assert_eq!(in_band.len(), 2);
    assert!((in_band[0].tau_s - 1e-4).abs() < 1e-12);
    assert!((in_band[1].tau_s - 1e0).abs() < 1e-12);
}

#[test]
fn the_boundary_mass_is_reported() {
    // A distribution whose mass piles up on the last cell of the grid: the
    // band cannot resolve the relaxation that sits there.
    let taus: Vec<f64> = (0..51)
        .map(|k| 10f64.powf(-4.0 + 6.0 * k as f64 / 50.0))
        .collect();
    let mut gamma = vec![1e-3; taus.len()];
    gamma[taus.len() - 1] = 100.0;
    let share = super::boundary_mass_share(&gamma, &taus);
    assert!(share > super::BOUNDARY_MASS_WARN, "{share}");
    // A distribution in the middle of the grid carries no boundary mass.
    let mut centred = vec![0.0; taus.len()];
    centred[taus.len() / 2] = 1.0;
    let share = super::boundary_mass_share(&centred, &taus);
    assert!(share <= super::BOUNDARY_MASS_WARN, "{share}");
}
