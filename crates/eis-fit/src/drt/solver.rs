//! Internal solver of the regularized DRT linear system.

use super::{DrtConfig, DrtMethod};
use crate::linalg::lstsq_qr;
use crate::weighting::Weighting;
use num_complex::Complex64;

/// Solution of the regularized system for one regularization strength.
pub(super) struct GridSolution {
    pub lambda: f64,
    /// Impedance contribution of each grid term, `γ_k · Δln τ` (Ω).
    pub coefficients: Vec<f64>,
    /// Series resistance fitted together with the distribution (Ω).
    pub series_resistance: f64,
    /// Series inductance fitted together with the distribution (H).
    pub inductance: f64,
    /// Relative RMS residual of the data rows.
    pub residual_rms: f64,
    /// Scaled norm of the second differences of the coefficients.
    pub roughness: f64,
}

/// Peak found on a single solution, before cross-regularization analysis.
pub(super) struct RawPeak {
    pub tau_s: f64,
    pub amplitude: f64,
    pub width_decades: f64,
}

/// Logarithmic grid of time constants covering the measured window.
///
/// The number of terms is `decades × terms_per_decade`, clamped to
/// `[min(10, max_terms), max_terms]` (`drt` validates `max_terms >= 2`).
/// `extension_decades` widens the grid beyond the measured band on both
/// sides: a relaxation faster than the fastest measured frequency or slower
/// than the slowest one is still a real process, and a grid that stops at
/// the band's edge forces the solution to pile its mass up on the boundary
/// cell.
pub(super) fn build_tau_grid(
    frequencies: &[f64],
    terms_per_decade: usize,
    max_terms: usize,
    extension_decades: f64,
) -> Vec<f64> {
    let f_min = frequencies.iter().copied().fold(f64::INFINITY, f64::min);
    let f_max = frequencies.iter().copied().fold(0.0, f64::max);
    let decades = (f_max / f_min).log10();
    // `clamp` panics when the lower bound exceeds the upper one, so a small
    // term cap lowers the density floor instead of aborting.
    let lower = 10.min(max_terms);
    let extension = extension_decades.max(0.0);
    let terms = ((decades + 2.0 * extension) * terms_per_decade as f64).round() as usize;
    let terms = terms.clamp(lower, max_terms);
    let tau_min = 1.0 / (std::f64::consts::TAU * f_max) / 10f64.powf(extension);
    let tau_max = 1.0 / (std::f64::consts::TAU * f_min) * 10f64.powf(extension);
    let (lo, hi) = (tau_min.ln(), tau_max.ln());
    (0..terms)
        .map(|k| (lo + (hi - lo) * k as f64 / (terms - 1) as f64).exp())
        .collect()
}

/// Default logarithmic regularization grid.
pub(super) fn regularization_grid() -> Vec<f64> {
    let (lo, hi) = (-6.0, 0.0);
    (0..13)
        .map(|k| 10f64.powf(lo + (hi - lo) * k as f64 / 12.0))
        .collect()
}

/// Solves the regularized system for every regularization strength.
pub(super) fn solve_grid(
    frequencies: &[f64],
    impedances: &[Complex64],
    taus: &[f64],
    config: &DrtConfig,
    lambdas: &[f64],
) -> anyhow::Result<Vec<GridSolution>> {
    match config.method {
        DrtMethod::TrNnls => lambdas
            .iter()
            .map(|lambda| solve_one(frequencies, impedances, taus, config, *lambda))
            .collect(),
        DrtMethod::TrRbf => super::rbf::solve_grid(frequencies, impedances, taus, config, lambdas),
    }
}

/// Builds and solves the augmented system `[A; √λ·s·D] x = [b; 0]`.
fn solve_one(
    frequencies: &[f64],
    impedances: &[Complex64],
    taus: &[f64],
    config: &DrtConfig,
    lambda: f64,
) -> anyhow::Result<GridSolution> {
    anyhow::ensure!(lambda > 0.0, "regularization must be positive");
    let m = taus.len();
    let has_inductance = config.include_inductance;
    let columns = m + 1 + usize::from(has_inductance);
    let data_rows = frequencies.len() * 2;
    let regular_rows = m.saturating_sub(2);
    let mut design = vec![vec![0.0f64; columns]; data_rows + regular_rows];
    let mut rhs = vec![0.0f64; data_rows + regular_rows];

    let mut data_norm2 = 0.0f64;
    for (i, (&frequency, impedance)) in frequencies.iter().zip(impedances).enumerate() {
        let w = std::f64::consts::TAU * frequency;
        let weight = match config.weighting {
            Weighting::Unit => 1.0,
            Weighting::Modulus => 1.0 / impedance.norm().max(1e-300),
        };
        let real_row = 2 * i;
        let imag_row = real_row + 1;
        design[real_row][m] = weight;
        rhs[real_row] = impedance.re * weight;
        for (k, tau) in taus.iter().enumerate() {
            let x = w * tau;
            design[real_row][k] = weight / (1.0 + x * x);
            design[imag_row][k] = -weight * x / (1.0 + x * x);
        }
        if has_inductance {
            design[imag_row][m + 1] = weight * w;
        }
        rhs[imag_row] = impedance.im * weight;
        // Scale the regularization only against the distribution columns.
        for value in &design[real_row][..m] {
            data_norm2 += value * value;
        }
        for value in &design[imag_row][..m] {
            data_norm2 += value * value;
        }
    }

    // Scale D so that λ is dimensionless relative to the data rows.
    let d_norm = (6.0 * regular_rows as f64).sqrt().max(f64::MIN_POSITIVE);
    let scale = data_norm2.sqrt() / d_norm;
    let factor = lambda.sqrt() * scale;
    for k in 1..m - 1 {
        let row = data_rows + k - 1;
        design[row][k - 1] = factor;
        design[row][k] = -2.0 * factor;
        design[row][k + 1] = factor;
    }

    // Scale columns to unit norm so that the QR solve is well conditioned
    // even when `ωL` dominates the scale at high frequency.
    let mut norms = vec![0.0f64; columns];
    for row in &design {
        for (j, value) in row.iter().enumerate() {
            norms[j] += value * value;
        }
    }
    for (j, norm) in norms.iter_mut().enumerate() {
        *norm = norm.sqrt();
        anyhow::ensure!(*norm > 0.0, "column {j} carries no information in DRT");
        for row in &mut design {
            row[j] /= *norm;
        }
    }

    let scaled = lstsq_qr(design, rhs)
        .ok_or_else(|| anyhow::anyhow!("could not solve the DRT system (singular matrix)"))?;
    let solution = scaled
        .iter()
        .zip(&norms)
        .map(|(value, norm)| value / norm)
        .collect::<Vec<_>>();
    let coefficients = solution[..m].to_vec();
    let series_resistance = solution[m];
    let inductance = if has_inductance { solution[m + 1] } else { 0.0 };

    let mut squared = 0.0;
    for (&frequency, impedance) in frequencies.iter().zip(impedances) {
        let w = std::f64::consts::TAU * frequency;
        let mut fit = Complex64::new(series_resistance, inductance * w);
        for (k, tau) in taus.iter().enumerate() {
            let x = w * tau;
            let denom = 1.0 + x * x;
            fit += Complex64::new(coefficients[k] / denom, -coefficients[k] * x / denom);
        }
        let relative = (impedance - fit).norm() / impedance.norm().max(1e-300);
        squared += relative * relative;
    }
    let residual_rms = (squared / frequencies.len() as f64).sqrt();

    let mut roughness2 = 0.0;
    for k in 1..m - 1 {
        let second = coefficients[k - 1] - 2.0 * coefficients[k] + coefficients[k + 1];
        roughness2 += second * second;
    }
    let roughness = roughness2.sqrt() * scale;

    Ok(GridSolution {
        lambda,
        coefficients,
        series_resistance,
        inductance,
        residual_rms,
        roughness,
    })
}

/// Selects the L-curve corner with the triangle method in log-log space.
pub(super) fn select_lambda(solutions: &[GridSolution]) -> usize {
    if solutions.len() <= 2 {
        return solutions.len() / 2;
    }
    let points = solutions
        .iter()
        .map(|s| {
            (
                s.roughness.max(1e-300).log10(),
                s.residual_rms.max(1e-300).log10(),
            )
        })
        .collect::<Vec<_>>();
    let (x1, y1) = points[0];
    let (x2, y2) = points[points.len() - 1];
    let (dx, dy) = (x2 - x1, y2 - y1);
    let chord = (dx * dx + dy * dy).sqrt();
    if chord <= f64::MIN_POSITIVE {
        return solutions.len() / 2;
    }
    let mut best = 0;
    let mut best_distance = -1.0;
    for (i, (x, y)) in points.iter().enumerate() {
        let distance = (dx * (y1 - y) - (x1 - x) * dy).abs() / chord;
        if distance > best_distance {
            best_distance = distance;
            best = i;
        }
    }
    best
}

/// Finds local maxima of `γ` above `threshold × max(γ)`.
///
/// The peak position is refined by quadratic interpolation in `log10 τ` and
/// the width is the full width at half maximum in decades.
pub(super) fn find_peaks(taus: &[f64], gamma: &[f64], threshold: f64) -> Vec<RawPeak> {
    if gamma.len() < 3 {
        return Vec::new();
    }
    let max = gamma.iter().copied().fold(0.0, f64::max);
    // Absolute floor: avoid reporting numerical noise as peaks.
    if max <= 1e-12 {
        return Vec::new();
    }
    let cutoff = threshold * max;
    let mut peaks = Vec::new();
    for i in 1..gamma.len() - 1 {
        if gamma[i] < gamma[i - 1] || gamma[i] < gamma[i + 1] || gamma[i] <= cutoff {
            continue;
        }
        let x1 = taus[i].log10();
        let x2 = taus[i + 1].log10();
        let (y0, y1, y2) = (gamma[i - 1], gamma[i], gamma[i + 1]);
        let denom = y0 - 2.0 * y1 + y2;
        let delta = if denom.abs() > f64::MIN_POSITIVE {
            0.5 * (y0 - y2) / denom
        } else {
            0.0
        };
        let tau_s = 10f64.powf(x1 + delta * (x2 - x1));
        let half = y1 / 2.0;
        let left = crossing(taus, gamma, i, half, false);
        let right = crossing(taus, gamma, i, half, true);
        peaks.push(RawPeak {
            tau_s,
            amplitude: y1,
            width_decades: right - left,
        });
    }
    peaks
}

/// Interpolated `log10 τ` where `γ` crosses `level`, searching left or right.
fn crossing(taus: &[f64], gamma: &[f64], from: usize, level: f64, forward: bool) -> f64 {
    let mut previous = from;
    loop {
        let current = if forward {
            if previous + 1 >= gamma.len() {
                return taus[gamma.len() - 1].log10();
            }
            previous + 1
        } else {
            if previous == 0 {
                return taus[0].log10();
            }
            previous - 1
        };
        if gamma[current] <= level {
            let x_prev = taus[previous].log10();
            let x_cur = taus[current].log10();
            let y_prev = gamma[previous];
            let y_cur = gamma[current];
            let span = y_prev - y_cur;
            if span.abs() <= f64::MIN_POSITIVE {
                return x_cur;
            }
            return x_cur + (level - y_cur) / span * (x_prev - x_cur);
        }
        previous = current;
    }
}
