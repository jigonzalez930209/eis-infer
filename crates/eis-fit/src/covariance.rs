//! Propagation of a fitted parameter covariance to the model response.
//!
//! The fit exports its parameter covariance in natural units
//! (`FitResult::covariance`). This module turns that matrix into the
//! covariance of the complex impedance at any frequency,
//!
//! ```text
//! Cov(Z(f)) = J_Z(f) · Cov(θ) · J_Z(f)ᵀ
//! ```
//!
//! with `J_Z(f)` the analytic sensitivity of the circuit response to its
//! parameters. It also rebuilds the covariance from a stored fit and its
//! measured points, for reports written before the matrix was exported.
//!
//! The propagation is deterministic and allocation-light: one circuit
//! evaluation per frequency, no re-fitting.

use crate::linalg::{lstsq_qr, matrix_rank};
use crate::weighting::Weighting;
use eis_core::Circuit;
use serde::{Deserialize, Serialize};

/// Covariance of the complex impedance at one frequency.
///
/// The real and imaginary parts are correlated through the shared parameters,
/// so the off-diagonal term is as important as the variances.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct ImpedanceCovariance {
    /// `Var(Z')` in Ω².
    pub variance_re: f64,
    /// `Var(Z'')` in Ω².
    pub variance_im: f64,
    /// `Cov(Z', Z'')` in Ω².
    pub covariance_re_im: f64,
}

impl ImpedanceCovariance {
    /// Standard deviation along the unit direction `(normal_re, normal_im)`.
    ///
    /// The direction is the local normal of the curve in the Nyquist plane;
    /// the result is the half-width of the ±1σ band there. A negative
    /// projection (possible only through round-off) is clamped to zero.
    pub fn sigma_along(&self, normal_re: f64, normal_im: f64) -> f64 {
        let variance = normal_re * normal_re * self.variance_re
            + 2.0 * normal_re * normal_im * self.covariance_re_im
            + normal_im * normal_im * self.variance_im;
        variance.max(0.0).sqrt()
    }
}

/// Propagates a parameter covariance to the impedance at `frequency_hz`.
///
/// `covariance` is the natural-unit matrix exported by the fit (`k × k`,
/// symmetric, zero rows and columns for fixed parameters).
///
/// Returns `None` when the parameter count does not match the circuit, the
/// matrix is not square, or any input or output is not finite.
pub fn impedance_covariance(
    circuit: &Circuit,
    parameters: &[f64],
    covariance: &[Vec<f64>],
    frequency_hz: f64,
) -> Option<ImpedanceCovariance> {
    let k = circuit.param_count();
    if parameters.len() != k
        || covariance.len() != k
        || covariance.iter().any(|row| row.len() != k)
        || parameters.iter().any(|value| !value.is_finite())
        || !frequency_hz.is_finite()
        || frequency_hz <= 0.0
    {
        return None;
    }
    if covariance.iter().flatten().any(|value| !value.is_finite()) {
        return None;
    }
    // A covariance is symmetric with a non-negative diagonal. Reject obvious
    // garbage (a near-singular inverse can produce it) before propagating.
    let scale = covariance
        .iter()
        .enumerate()
        .map(|(index, row)| row[index].abs())
        .fold(0.0, f64::max)
        .max(1.0);
    let tolerance = 1e-9 * scale;
    if (0..k).any(|index| covariance[index][index] < -tolerance) {
        return None;
    }
    let symmetric = covariance.iter().enumerate().all(|(row, line)| {
        line.iter()
            .enumerate()
            .all(|(column, value)| (value - covariance[column][row]).abs() <= tolerance)
    });
    if !symmetric {
        return None;
    }
    let (_, gradient) = circuit.impedance_with_gradient(frequency_hz, parameters);
    let mut propagated = ImpedanceCovariance {
        variance_re: 0.0,
        variance_im: 0.0,
        covariance_re_im: 0.0,
    };
    for row in 0..k {
        for column in 0..k {
            let weight = covariance[row][column];
            propagated.variance_re += gradient[row].re * gradient[column].re * weight;
            propagated.variance_im += gradient[row].im * gradient[column].im * weight;
            propagated.covariance_re_im += gradient[row].re * gradient[column].im * weight;
        }
    }
    let finite = propagated.variance_re.is_finite()
        && propagated.variance_im.is_finite()
        && propagated.covariance_re_im.is_finite();
    finite.then_some(propagated)
}

/// Rebuilds the natural-unit parameter covariance of a stored fit.
///
/// This is the fallback for reports written before `FitResult::covariance`
/// was exported. It recovers the same matrix from the fit's parameters, its
/// weighted residual sum of squares and the measured points:
///
/// ```text
/// Cov(θ) = σ² · (JᵀWJ)⁻¹,   σ² = RSS / (2n − k),   W = 1 / |Z_measured|²
/// ```
///
/// which is the local covariance the fitter published as the marginal
/// standard errors. The inversion runs on the correlation matrix (unit
/// diagonal) so parameters spanning many orders of magnitude stay well
/// conditioned; a rank-deficient matrix is damped by `1e-9` on the diagonal,
/// as the fitter does.
///
/// `points` are `(frequency_hz, z_re, z_im)` of the measured spectrum and
/// `weighted_rss` is `FitResult::rss` of the same fit. Returns `None` when the
/// inputs are inconsistent, when the residual degrees of freedom are
/// exhausted, or when a parameter column is identically zero.
pub fn covariance_from_fit(
    circuit: &Circuit,
    parameters: &[f64],
    points: &[(f64, f64, f64)],
    weighted_rss: f64,
) -> Option<Vec<Vec<f64>>> {
    let k = circuit.param_count();
    if parameters.len() != k
        || parameters.iter().any(|value| !value.is_finite())
        || !weighted_rss.is_finite()
        || weighted_rss < 0.0
        || points.len() * 2 <= k
    {
        return None;
    }
    let mut normal = vec![vec![0.0; k]; k];
    for &(frequency, measured_re, measured_im) in points {
        if !frequency.is_finite()
            || frequency <= 0.0
            || !measured_re.is_finite()
            || !measured_im.is_finite()
        {
            return None;
        }
        let (_, gradient) = circuit.impedance_with_gradient(frequency, parameters);
        let weight = 1.0 / measured_re.hypot(measured_im).max(1e-300);
        let weight = weight * weight;
        for row in 0..k {
            for column in row..k {
                let value = weight
                    * (gradient[row].re * gradient[column].re
                        + gradient[row].im * gradient[column].im);
                normal[row][column] += value;
                if row != column {
                    normal[column][row] += value;
                }
            }
        }
    }
    // Scale to a correlation matrix before inverting: the diagonal of JᵀWJ
    // mixes parameter units (Ω², F⁻², ...), and the correlation matrix is the
    // dimensionless form of the same information.
    let scale = (0..k)
        .map(|index| normal[index][index].max(0.0).sqrt())
        .collect::<Vec<_>>();
    if scale
        .iter()
        .any(|value| !value.is_finite() || *value <= 0.0)
    {
        return None;
    }
    let mut correlation = vec![vec![0.0; k]; k];
    for row in 0..k {
        for column in 0..k {
            correlation[row][column] = normal[row][column] / (scale[row] * scale[column]);
        }
    }
    let inverse = invert(&correlation).or_else(|| {
        let mut damped = correlation.clone();
        for (index, row) in damped.iter_mut().enumerate() {
            row[index] += 1e-9;
        }
        invert(&damped)
    })?;
    let sigma2 = weighted_rss / (points.len() * 2 - k) as f64;
    let mut covariance = vec![vec![0.0; k]; k];
    for row in 0..k {
        for column in 0..k {
            let value = sigma2 * inverse[row][column] / (scale[row] * scale[column]);
            if !value.is_finite() {
                return None;
            }
            covariance[row][column] = value;
        }
    }
    // The inverse is symmetric in exact arithmetic; symmetrise the numerical
    // result so consumers can rely on `C[row][column] == C[column][row]`.
    let mut symmetric = covariance;
    for row in 1..k {
        let (head, tail) = symmetric.split_at_mut(row);
        let line = &mut tail[0];
        for (column, value) in line.iter_mut().enumerate().take(row) {
            let mean = 0.5 * (*value + head[column][row]);
            *value = mean;
            head[column][row] = mean;
        }
    }
    Some(symmetric)
}

/// True when `matrix` is symmetric positive semidefinite within tolerance.
///
/// A covariance built from a near-singular normal matrix can keep a positive
/// diagonal while having negative curvature along some direction; Cholesky
/// detects that where a diagonal-only check cannot. The tolerance scales with
/// the largest diagonal entry, so a matrix in Ω² and one in F⁻² are judged by
/// the same relative criterion.
pub fn is_positive_semidefinite(matrix: &[Vec<f64>]) -> bool {
    let k = matrix.len();
    if k == 0 || matrix.iter().any(|row| row.len() != k) {
        return false;
    }
    if matrix.iter().flatten().any(|value| !value.is_finite()) {
        return false;
    }
    let scale = matrix
        .iter()
        .enumerate()
        .map(|(index, row)| row[index].abs())
        .fold(0.0, f64::max)
        .max(1.0);
    let tolerance = 1e-9 * scale;
    let symmetric = matrix.iter().enumerate().all(|(row, line)| {
        line.iter()
            .enumerate()
            .take(row)
            .all(|(column, value)| (value - matrix[column][row]).abs() <= tolerance)
    });
    if !symmetric {
        return false;
    }
    // Cholesky without an explicit square root of a negative pivot: a pivot
    // below `-tolerance` is a negative direction; a pivot inside the
    // tolerance band is treated as zero and its row is left at zero.
    let mut lower = vec![vec![0.0; k]; k];
    for row in 0..k {
        for column in 0..=row {
            let sum = matrix[row][column]
                - lower[row][..column]
                    .iter()
                    .zip(&lower[column][..column])
                    .map(|(left, right)| left * right)
                    .sum::<f64>();
            if row == column {
                if sum < -tolerance {
                    return false;
                }
                lower[row][column] = sum.max(0.0).sqrt();
            } else if lower[column][column] > 0.0 {
                lower[row][column] = sum / lower[column][column];
            } else if sum.abs() > tolerance {
                // A zero pivot with a non-zero entry below it cannot be PSD.
                return false;
            }
        }
    }
    true
}

/// Builds the weighted Jacobian of the complex response at the measured
/// points.
///
/// The matrix has `2n` rows (`Re`, `Im` per point) and one column per circuit
/// parameter. `weighting` is the same weighting the fit used: `Unit` gives
/// every scalar residual weight one, `Modulus` gives `1 / |Z|`. The result is
/// the Jacobian of the weighted residuals in natural parameter units; the
/// robust reweighting of the final iteration is not applied, so this is the
/// geometric rank of the weighted response.
///
/// # Returns
///
/// `None` when the parameter count does not match the circuit, a point is not
/// finite or has a non-positive frequency, or the response gradient is not
/// finite.
pub fn weighted_jacobian(
    circuit: &Circuit,
    parameters: &[f64],
    points: &[(f64, f64, f64)],
    weighting: Weighting,
) -> Option<Vec<Vec<f64>>> {
    let k = circuit.param_count();
    if parameters.len() != k
        || parameters.iter().any(|value| !value.is_finite())
        || points.is_empty()
    {
        return None;
    }
    let mut jacobian: Vec<Vec<f64>> = Vec::with_capacity(2 * points.len());
    for &(frequency, measured_re, measured_im) in points {
        if !frequency.is_finite()
            || frequency <= 0.0
            || !measured_re.is_finite()
            || !measured_im.is_finite()
        {
            return None;
        }
        let (_, gradient) = circuit.impedance_with_gradient(frequency, parameters);
        let weight = match weighting {
            Weighting::Unit => 1.0,
            Weighting::Modulus => 1.0 / measured_re.hypot(measured_im).max(1e-300),
        };
        jacobian.push(gradient.iter().map(|value| weight * value.re).collect());
        jacobian.push(gradient.iter().map(|value| weight * value.im).collect());
    }
    jacobian
        .iter()
        .flatten()
        .all(|value| value.is_finite())
        .then_some(jacobian)
}

/// Numerical rank of the weighted Jacobian at the fitted parameters.
///
/// Fixed parameters contribute a zero column and do not increase the rank.
/// The tolerance is relative to the largest scaled column (see
/// [`matrix_rank`]).
///
/// # Returns
///
/// `None` when the inputs are inconsistent or a value is not finite.
pub fn jacobian_rank_from_fit(
    circuit: &Circuit,
    parameters: &[f64],
    points: &[(f64, f64, f64)],
    weighting: Weighting,
    fixed: &[bool],
    relative_tolerance: f64,
) -> Option<usize> {
    if fixed.len() != circuit.param_count() {
        return None;
    }
    let mut jacobian = weighted_jacobian(circuit, parameters, points, weighting)?;
    for (column, is_fixed) in fixed.iter().enumerate() {
        if *is_fixed {
            for row in &mut jacobian {
                row[column] = 0.0;
            }
        }
    }
    matrix_rank(&jacobian, relative_tolerance)
}

/// Converts a natural-unit parameter covariance to relative (log-space)
/// units.
///
/// Entry `[i][j]` is `Cov(θ_i, θ_j) / (θ_i θ_j)`, the first-order
/// approximation of `Cov(ln θ_i, ln θ_j)`. Fixed parameters keep a zero row
/// and column, matching the natural covariance.
///
/// # Returns
///
/// `None` when the matrix is not square, the lengths disagree, or a value is
/// not finite.
pub fn relative_covariance(
    covariance: &[Vec<f64>],
    values: &[f64],
    fixed: &[bool],
) -> Option<Vec<Vec<f64>>> {
    let k = covariance.len();
    if values.len() != k || fixed.len() != k || covariance.iter().any(|row| row.len() != k) {
        return None;
    }
    if values.iter().any(|value| !value.is_finite()) {
        return None;
    }
    let mut relative = vec![vec![0.0; k]; k];
    for row in 0..k {
        for column in 0..k {
            let value = if fixed[row] || fixed[column] {
                0.0
            } else {
                covariance[row][column]
                    / (values[row].abs().max(f64::MIN_POSITIVE)
                        * values[column].abs().max(f64::MIN_POSITIVE))
            };
            if !value.is_finite() {
                return None;
            }
            relative[row][column] = value;
        }
    }
    Some(relative)
}

/// Inverse of a small square matrix, column by column, through the shared
/// least-squares solver (which rejects numerically singular systems).
fn invert(matrix: &[Vec<f64>]) -> Option<Vec<Vec<f64>>> {
    let k = matrix.len();
    if k == 0 || matrix.iter().any(|row| row.len() != k) {
        return None;
    }
    let mut inverse = vec![vec![0.0; k]; k];
    for column in 0..k {
        let mut unit = vec![0.0; k];
        unit[column] = 1.0;
        let solution = lstsq_qr(matrix.to_vec(), unit)?;
        for row in 0..k {
            inverse[row][column] = solution[row];
        }
    }
    inverse
        .iter()
        .flatten()
        .all(|value| value.is_finite())
        .then_some(inverse)
}
