//! Versioned feature extraction shared by training and inference.

use eis_core::{Point, Spectrum};

/// Feature extractor version stored in the model artifact.
pub const FEATURE_VERSION: &str = "eis-features-v2";

/// Number of channels per bin.
pub const CHANNELS: usize = 6;

/// Feature vector dimension for a given number of bins.
///
/// Channels: `Re Z/s`, `Im Z/s`, `ln(|Z|/s)`, `phase/π`, observation mask and
/// `d log10|Z| / d log10 f`. Three extra features close the vector: minimum
/// and maximum `log10 f` and `log10 s`.
pub fn dimension(bins: usize) -> usize {
    CHANNELS * bins + 3
}

/// Encodes a spectrum into `bins` log-spaced points with six channels.
///
/// All impedance channels are normalized by the maximum `|Z|` of the
/// spectrum, so the representation is invariant to a global impedance scale.
/// Bins without a measured point within half a grid step have mask `0` and
/// zero derivative; the other channels use the nearest observed point.
///
/// # Panics
///
/// Panics if `bins < 2` or the spectrum has no points.
pub fn features(spectrum: &Spectrum, bins: usize) -> Vec<f32> {
    assert!(bins >= 2, "bins must be at least 2");
    let mut points = spectrum.points.clone();
    points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    assert!(!points.is_empty(), "empty spectrum");
    let lo = points[0].frequency_hz.log10();
    let hi = points[points.len() - 1].frequency_hz.log10();
    let scale = points
        .iter()
        .map(Point::z)
        .map(|z| z.norm())
        .fold(0.0, f64::max)
        .max(1e-30);
    let step = (hi - lo) / (bins - 1) as f64;
    let mut out = vec![0.0f32; dimension(bins)];
    for bin in 0..bins {
        let q = lo + step * bin as f64;
        let (index, distance) = nearest_index(&points, q);
        let observed = step <= 0.0 || distance <= 0.5 * step + 1e-12;
        let point = points[index];
        let z = point.z();
        out[bin] = (z.re / scale) as f32;
        out[bins + bin] = (z.im / scale) as f32;
        out[2 * bins + bin] = (z.norm() / scale).max(1e-12).ln() as f32;
        out[3 * bins + bin] = (z.arg() / std::f64::consts::PI) as f32;
        out[4 * bins + bin] = if observed { 1.0 } else { 0.0 };
        out[5 * bins + bin] = if observed {
            log_magnitude_slope(&points, index) as f32
        } else {
            0.0
        };
    }
    out[6 * bins] = lo as f32;
    out[6 * bins + 1] = hi as f32;
    out[6 * bins + 2] = scale.log10() as f32;
    out
}

/// Nearest observed point to a target log-frequency `q`.
fn nearest_index(points: &[Point], q: f64) -> (usize, f64) {
    let mut best = 0;
    let mut best_distance = f64::INFINITY;
    for (index, point) in points.iter().enumerate() {
        let distance = (point.frequency_hz.log10() - q).abs();
        if distance < best_distance {
            best_distance = distance;
            best = index;
        }
    }
    (best, best_distance)
}

/// Central-difference slope of `log10 |Z|` against `log10 f` at `index`.
fn log_magnitude_slope(points: &[Point], index: usize) -> f64 {
    let n = points.len();
    let (left, right) = if index == 0 {
        (0, (1).min(n - 1))
    } else if index + 1 >= n {
        (n.saturating_sub(2), n - 1)
    } else {
        (index - 1, index + 1)
    };
    if left == right {
        return 0.0;
    }
    let x0 = points[left].frequency_hz.log10();
    let x1 = points[right].frequency_hz.log10();
    if (x1 - x0).abs() < 1e-12 {
        return 0.0;
    }
    let y0 = points[left].z().norm().max(1e-300).log10();
    let y1 = points[right].z().norm().max(1e-300).log10();
    (y1 - y0) / (x1 - x0)
}
