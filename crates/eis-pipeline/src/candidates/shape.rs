//! Shape tests on the measured spectrum that gate candidate families, and the
//! data-derived parameter ranges of a candidate.

use super::*;

/// True when the high-frequency real intercept is a small fraction of |Z|.
pub(crate) fn parallel_first_suspected(spectrum: &Spectrum) -> bool {
    let max_abs = spectrum
        .points
        .iter()
        .map(|point| point.z().norm())
        .fold(0.0, f64::max);
    let min_re = spectrum
        .points
        .iter()
        .map(|point| point.z_re)
        .fold(f64::INFINITY, f64::min);
    max_abs > 0.0 && min_re <= 0.03 * max_abs
}

/// True when the low-frequency tail suggests diffusion control.
/// A blocking (ideally polarizable) electrode: the low-frequency phase is
/// steeply capacitive and the magnitude still grows toward the lowest
/// measured frequency (a relaxation would flatten into a plateau).
pub(super) fn blocking_suspected(spectrum: &Spectrum) -> bool {
    let mut points = spectrum.points.clone();
    points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    if points.len() < 6 {
        return false;
    }
    let low_phase = points[0].z().arg().to_degrees();
    let low_abs = points[0].z().norm();
    let mid_abs = points[points.len() / 2].z().norm();
    low_phase < -60.0 && low_abs > 1.5 * mid_abs
}

/// A low-frequency inductive loop: a capacitive arc in the band and at least
/// two of the lowest-frequency fifth of the points with `z_im > 0` (above
/// 1 % of the largest capacitive `|z_im|`, so noise around zero does not fire
/// it).
pub(crate) fn low_frequency_inductive(spectrum: &Spectrum) -> bool {
    let mut points = spectrum.points.clone();
    points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    if points.len() < 10 {
        return false;
    }
    let capacitive = points.iter().map(|point| -point.z_im).fold(0.0, f64::max);
    if capacitive <= 0.0 {
        return false;
    }
    let low = points.len().div_ceil(5);
    points[..low]
        .iter()
        .filter(|point| point.z_im > 0.01 * capacitive)
        .count()
        >= 2
}

/// A parallel resonance: as the frequency rises, `z_im` turns from clearly
/// inductive to clearly capacitive (both beyond 5 % of the largest `|z_im|`).
/// A coil in parallel with a capacitor does this around its resonance, which
/// need not be near the lowest measured frequency. The series lead
/// inductance gives the opposite order (capacitive below, inductive above)
/// and does not fire it.
pub(crate) fn resonance_suspected(spectrum: &Spectrum) -> bool {
    let mut points = spectrum.points.clone();
    points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    if points.len() < 6 {
        return false;
    }
    let largest = points
        .iter()
        .map(|point| point.z_im.abs())
        .fold(0.0, f64::max);
    if largest <= 0.0 {
        return false;
    }
    let threshold = 0.05 * largest;
    let mut seen_inductive = false;
    for point in &points {
        if point.z_im > threshold {
            seen_inductive = true;
        } else if seen_inductive && point.z_im < -threshold {
            return true;
        }
    }
    false
}

pub(super) fn diffusion_suspected(spectrum: &Spectrum) -> bool {
    let mut points = spectrum.points.clone();
    points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    if points.len() < 6 {
        return false;
    }
    let low_phase = points[0].z().arg().to_degrees();
    let low_abs_im = points[0].z_im.abs();
    let mid_abs_im = points[points.len() / 2].z_im.abs();
    let max_abs_im = points
        .iter()
        .map(|point| point.z_im.abs())
        .fold(0.0, f64::max);
    (low_phase < -40.0 && low_abs_im > mid_abs_im)
        || (low_abs_im > 1.2 * mid_abs_im && low_abs_im > 0.05 * max_abs_im)
}

/// Parameter ranges derived from the data and the DRT peaks.
///
/// Only the peaks **inside the measured band** are read: a distribution
/// whose grid extends beyond the band carries a relaxation the measurement
/// cannot see (the low-frequency tail), and that relaxation is not an arc
/// of the measured circuit.
///
/// The heuristic itself lives in [`eis_fit::fitting::data_ranges`], beside
/// the DRT, so the production pipeline and the WASM surface apply the same
/// boxes.
pub fn data_ranges(circuit: &Circuit, spectrum: &Spectrum, drt: &DrtReport) -> Vec<(f64, f64)> {
    eis_fit::fitting::data_ranges(circuit, spectrum, drt)
}
