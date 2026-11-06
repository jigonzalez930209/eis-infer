//! Internal linear algebra of the Lin-KK measurement model.

use super::{KkConfig, Weighting};
use crate::linalg::lstsq_qr;
use num_complex::Complex64;

/// Fits the measurement model and returns the reconstructed impedance.
///
/// When `config.robust` is set, the modulus-weighted solve is repeated with
/// Huber IRLS weights on the relative residual. The Schönleber scan stays
/// non-robust; the report says which path produced the main fit.
pub(super) fn fit(
    frequencies: &[f64],
    impedances: &[Complex64],
    terms: usize,
    config: &KkConfig,
) -> anyhow::Result<Vec<Complex64>> {
    let mut point_weights = vec![1.0f64; frequencies.len()];
    let mut solution = solve(frequencies, impedances, terms, config, &point_weights, &[])?;
    if config.robust {
        let delta = config.robust_delta.max(1e-12);
        for _ in 0..config.robust_iterations.max(1) {
            let fitted = reconstruct(&solution, frequencies);
            let mut next = Vec::with_capacity(frequencies.len());
            let mut change = 0.0f64;
            for ((observed, predicted), previous) in
                impedances.iter().zip(&fitted).zip(&point_weights)
            {
                let relative = (*predicted - *observed).norm() / observed.norm().max(1e-300);
                let weight = if relative <= delta {
                    1.0
                } else {
                    delta / relative
                };
                change = change.max((weight - previous).abs());
                next.push(weight);
            }
            point_weights = next;
            solution = solve(frequencies, impedances, terms, config, &point_weights, &[])?;
            if change < 1e-6 {
                break;
            }
        }
    }
    Ok(reconstruct(&solution, frequencies))
}

/// Internal solution of the normalized system and its layout.
struct Solution {
    /// `[R0, R_1..R_terms]` followed by the optional capacitance and
    /// inductance coefficients, in the original units.
    values: Vec<f64>,
    /// Time constants of the RC terms.
    taus: Vec<f64>,
    /// Column of the series capacitance, when present.
    c_column: Option<usize>,
    /// Column of the series inductance, when present.
    l_column: Option<usize>,
    /// Coefficients of the extra regressors, in the order given.
    extra: Vec<f64>,
}

/// Builds and solves the normalized design system (shared by [`fit`], the
/// Schönleber scan and the sweep-drift test).
///
/// `extra` holds additional complex regressors, one value per frequency, each
/// with one real coefficient (the drift term of [`drift_test`]).
///
/// The design matrix has two rows per frequency (real and imaginary parts)
/// and one column per unknown: `R0`, one `R_k` per term, and optionally `L`
/// and `1/C`. Columns are normalized before the QR solve so that terms with
/// very different scales (for example `ωL` at high frequency) do not destroy
/// the conditioning.
fn solve(
    frequencies: &[f64],
    impedances: &[Complex64],
    terms: usize,
    config: &KkConfig,
    point_weights: &[f64],
    extra: &[Vec<Complex64>],
) -> anyhow::Result<Solution> {
    anyhow::ensure!(
        point_weights.len() == frequencies.len(),
        "Lin-KK point weights must match the frequencies"
    );
    let terms = terms.max(1);
    let taus = tau_grid(frequencies, terms);
    let mut columns = 1 + terms;
    let l_column = config.with_inductance.then(|| {
        let column = columns;
        columns += 1;
        column
    });
    let c_column = config.with_capacitance.then(|| {
        let column = columns;
        columns += 1;
        column
    });
    let extra_column = columns;
    columns += extra.len();

    let rows = frequencies.len() * 2;
    let mut design = vec![vec![0.0f64; columns]; rows];
    let mut rhs = vec![0.0f64; rows];

    for (i, (&frequency, impedance)) in frequencies.iter().zip(impedances).enumerate() {
        let w = std::f64::consts::TAU * frequency;
        let weight = match config.weighting {
            Weighting::Unit => 1.0,
            Weighting::Modulus => 1.0 / impedance.norm().max(1e-300),
        };
        let weight = weight * point_weights[i].max(0.0).sqrt();
        let real_row = 2 * i;
        let imag_row = real_row + 1;

        // Real part: R0 + Σ a_k R_k = Re Z, with a_k = 1 / (1 + (ωτ_k)²).
        design[real_row][0] = weight;
        rhs[real_row] = impedance.re * weight;
        for (k, tau) in taus.iter().enumerate() {
            let x = w * tau;
            design[real_row][1 + k] = weight / (1.0 + x * x);
            design[imag_row][1 + k] = -weight * x / (1.0 + x * x);
        }
        // Imaginary part: Σ b_k R_k + ωL - c/ω = Im Z.
        if let Some(column) = l_column {
            design[imag_row][column] = weight * w;
        }
        if let Some(column) = c_column {
            design[imag_row][column] = -weight / w;
        }
        rhs[imag_row] = impedance.im * weight;
        for (j, regressor) in extra.iter().enumerate() {
            design[real_row][extra_column + j] = weight * regressor[i].re;
            design[imag_row][extra_column + j] = weight * regressor[i].im;
        }
    }

    // Normalize columns to unit norm and remember the scales.
    let mut norms = vec![0.0f64; columns];
    for row in &design {
        for (j, value) in row.iter().enumerate() {
            norms[j] += value * value;
        }
    }
    for (j, norm) in norms.iter_mut().enumerate() {
        *norm = norm.sqrt();
        anyhow::ensure!(*norm > 0.0, "column {j} carries no information in Lin-KK");
        for row in &mut design {
            row[j] /= *norm;
        }
    }

    // Optional regularization on the normalized coefficients.
    let lambda = config.tikhonov.max(0.0).sqrt();
    if lambda > 0.0 {
        for j in 0..columns {
            let mut row = vec![0.0f64; columns];
            row[j] = lambda;
            design.push(row);
            rhs.push(0.0);
        }
    }

    let scaled = lstsq_qr(design, rhs)
        .ok_or_else(|| anyhow::anyhow!("could not solve the Lin-KK system (singular matrix)"))?;
    let values = scaled
        .iter()
        .zip(&norms)
        .map(|(value, norm)| value / norm)
        .collect::<Vec<_>>();
    Ok(Solution {
        extra: values[extra_column..].to_vec(),
        values: values[..extra_column].to_vec(),
        taus,
        c_column,
        l_column,
    })
}

/// Reconstructs the model impedance at the measured frequencies.
fn reconstruct(solution: &Solution, frequencies: &[f64]) -> Vec<Complex64> {
    frequencies
        .iter()
        .map(|&frequency| {
            let w = std::f64::consts::TAU * frequency;
            let mut z = Complex64::new(solution.values[0], 0.0);
            for (k, tau) in solution.taus.iter().enumerate() {
                let x = w * tau;
                let denom = 1.0 + x * x;
                z += Complex64::new(
                    solution.values[1 + k] / denom,
                    -solution.values[1 + k] * x / denom,
                );
            }
            if let Some(column) = solution.l_column {
                z.im += solution.values[column] * w;
            }
            if let Some(column) = solution.c_column {
                z.im -= solution.values[column] / w;
            }
            z
        })
        .collect()
}

/// The sweep-drift test: does a measurement that changes during the sweep
/// explain the data better than any Kramers–Kronig-consistent spectrum?
///
/// The drift model scales the whole impedance linearly in the sweep position,
/// `Z_k (1 + β t_k)` with `t_k` from 0 to 1 over the points in frequency
/// order: the first-order effect of resistances that drift during the
/// measurement. It is one extra regressor, `t_k Ẑ_k`, beside the measurement
/// model fitted with `terms` RC elements. Returns the F statistic of that
/// regressor (one numerator degree of freedom) and `β`, the relative change of
/// the impedance over the sweep.
///
/// The test does not depend on the sweep direction: `(1 - t) Ẑ` and `-t Ẑ`
/// differ by `Ẑ`, which the measurement model already spans, so the F statistic
/// is the same and only the sign of `β` changes.
pub(super) fn drift_test(
    frequencies: &[f64],
    impedances: &[Complex64],
    terms: usize,
    config: &KkConfig,
) -> anyhow::Result<(f64, f64)> {
    let n = frequencies.len();
    anyhow::ensure!(n >= 3, "the drift test needs at least three points");
    let unit = vec![1.0f64; n];
    let base = solve(frequencies, impedances, terms, config, &unit, &[])?;
    let fitted = reconstruct(&base, frequencies);
    let regressor = fitted
        .iter()
        .enumerate()
        .map(|(k, z)| z * (k as f64 / (n - 1) as f64))
        .collect::<Vec<_>>();
    let drifted = solve(
        frequencies,
        impedances,
        terms,
        config,
        &unit,
        std::slice::from_ref(&regressor),
    )?;
    let beta = drifted.extra[0];
    let refitted = reconstruct(&drifted, frequencies)
        .into_iter()
        .zip(&regressor)
        .map(|(z, r)| z + r * beta)
        .collect::<Vec<_>>();
    let sum_squares = |model: &[Complex64]| {
        impedances
            .iter()
            .zip(model)
            .map(|(z, m)| (z - m).norm_sqr() / z.norm_sqr().max(1e-300))
            .sum::<f64>()
    };
    let (before, after) = (sum_squares(&fitted), sum_squares(&refitted));
    let parameters = base.values.len() + 1;
    let freedom = (2 * n).saturating_sub(parameters).max(1) as f64;
    let f_statistic = if after > 0.0 {
        ((before - after).max(0.0)) / (after / freedom)
    } else {
        0.0
    };
    Ok((f_statistic, beta))
}

/// Logarithmic grid of `terms` time constants covering the measured window.
pub(super) fn tau_grid(frequencies: &[f64], terms: usize) -> Vec<f64> {
    let f_min = frequencies.iter().copied().fold(f64::INFINITY, f64::min);
    let f_max = frequencies.iter().copied().fold(0.0, f64::max);
    let tau_min = 1.0 / (std::f64::consts::TAU * f_max);
    let tau_max = 1.0 / (std::f64::consts::TAU * f_min);
    if terms == 1 {
        return vec![(tau_min * tau_max).sqrt()];
    }
    let (lo, hi) = (tau_min.ln(), tau_max.ln());
    (0..terms)
        .map(|k| (lo + (hi - lo) * k as f64 / (terms - 1) as f64).exp())
        .collect()
}

/// Schönleber criterion: the smallest ladder whose resistances carry enough
/// negative mass (`mu < cutoff`), scanning `M = 1..=max_terms` like the
/// published protocol (`impedance.py` `linKK(c=0.85, max_M=50)`).
///
/// Returns `(M, mu)`; when no ladder reaches the cutoff within the cap the
/// last scanned pair is returned.
pub(super) fn schoenleber(
    frequencies: &[f64],
    impedances: &[Complex64],
    config: &KkConfig,
) -> anyhow::Result<(usize, f64)> {
    let limit = config
        .schoenleber_max_terms
        .clamp(1, 200)
        .min(frequencies.len().max(1));
    let mut last = (limit, 1.0);
    let unit = vec![1.0f64; frequencies.len()];
    for terms in 1..=limit {
        let solution = solve(frequencies, impedances, terms, config, &unit, &[])?;
        let mu = mu_of(&solution.values[1..=terms]);
        last = (terms, mu);
        if mu < config.schoenleber_cutoff {
            break;
        }
    }
    Ok(last)
}

/// Schönleber under/over-fitting measure `1 - negative mass / positive mass`
/// of the ladder resistances (positive when the fit carries few negative
/// resistors, the published cutoff is 0.85).
fn mu_of(resistances: &[f64]) -> f64 {
    let positive = resistances
        .iter()
        .filter(|value| **value >= 0.0)
        .map(|value| value.abs())
        .sum::<f64>();
    let negative = resistances
        .iter()
        .filter(|value| **value < 0.0)
        .map(|value| value.abs())
        .sum::<f64>();
    1.0 - negative / positive.max(1e-300)
}

/// Relative residual `|Z - Ẑ| / |Z|` for each point.
pub(super) fn relative_residuals(measured: &[Complex64], fitted: &[Complex64]) -> Vec<f64> {
    measured
        .iter()
        .zip(fitted)
        .map(|(z, fit)| (z - fit).norm() / z.norm().max(1e-300))
        .collect()
}

/// One signed component of `(Z - Ẑ) / |Z|` for each point.
pub(super) fn signed_residuals(
    measured: &[Complex64],
    fitted: &[Complex64],
    component: impl Fn(Complex64) -> f64,
) -> Vec<f64> {
    measured
        .iter()
        .zip(fitted)
        .map(|(z, fit)| component(z - fit) / z.norm().max(1e-300))
        .collect()
}

/// Wald–Wolfowitz runs statistic of the signs of a residual series in
/// frequency order, as a z-score (`None` with fewer than 8 non-zero values or a
/// single sign).
///
/// Random noise alternates sign freely (z near 0); a Kramers–Kronig
/// inconsistency or drift leaves long same-sign stretches (z strongly
/// negative).
pub(super) fn runs_z(values: &[f64]) -> Option<f64> {
    let signs = values
        .iter()
        .filter(|value| **value != 0.0)
        .map(|value| *value > 0.0)
        .collect::<Vec<_>>();
    let positive = signs.iter().filter(|sign| **sign).count() as f64;
    let negative = signs.len() as f64 - positive;
    if signs.len() < 8 || positive == 0.0 || negative == 0.0 {
        return None;
    }
    let n = positive + negative;
    let runs = 1.0 + signs.windows(2).filter(|pair| pair[0] != pair[1]).count() as f64;
    let mean = 2.0 * positive * negative / n + 1.0;
    let variance =
        2.0 * positive * negative * (2.0 * positive * negative - n) / (n * n * (n - 1.0));
    (variance > 0.0).then(|| (runs - mean) / variance.sqrt())
}

/// Share of consecutive residuals whose sign changes, in frequency order
/// (`None` below eight non-zero values, as for [`runs_z`]).
pub(super) fn sign_change_fraction(values: &[f64]) -> Option<f64> {
    let signs = values
        .iter()
        .filter(|value| **value != 0.0)
        .map(|value| *value > 0.0)
        .collect::<Vec<_>>();
    if signs.len() < 8 {
        return None;
    }
    let changes = signs.windows(2).filter(|pair| pair[0] != pair[1]).count();
    Some(changes as f64 / (signs.len() - 1) as f64)
}

/// Root mean square of a slice (0 for an empty slice).
pub(super) fn rms(values: &[f64]) -> f64 {
    if values.is_empty() {
        return 0.0;
    }
    (values.iter().map(|v| v * v).sum::<f64>() / values.len() as f64).sqrt()
}

/// RMS of the residuals in the three thirds of the logarithmic window.
///
/// Returns `(high, mid, low)`.
pub(super) fn band_residuals(frequencies: &[f64], residuals: &[f64]) -> (f64, f64, f64) {
    let lo = frequencies.first().copied().unwrap_or(1.0).log10();
    let hi = frequencies.last().copied().unwrap_or(10.0).log10();
    let span = hi - lo;
    let mut bands = [Vec::new(), Vec::new(), Vec::new()];
    for (&frequency, &residual) in frequencies.iter().zip(residuals) {
        let band = if span <= 0.0 {
            1
        } else {
            (((frequency.log10() - lo) / span * 3.0) as usize).min(2)
        };
        bands[band].push(residual);
    }
    (rms(&bands[2]), rms(&bands[1]), rms(&bands[0]))
}
