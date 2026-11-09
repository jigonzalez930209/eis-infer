//! Levenberg-Marquardt optimizer with bounded parameter transformations.

use super::jacobian::residuals_and_jacobian;
use super::trust::{bound_step, norm, trust_radius, SATURATION_U, TRUST_RADIUS_MIN, TRUST_SHRINK};
use super::{FitConfig, RobustLoss};
use crate::linalg::lstsq_qr;
use eis_core::Circuit;
use num_complex::Complex64;

/// Bounded-to-unbounded transform `p = exp(ln lo + (ln hi - ln lo)·σ(u))`.
///
/// All circuit parameters are positive, so the transform works in log space
/// and keeps every evaluation strictly inside the declared ranges.
pub(super) struct Transform {
    logs: Vec<(f64, f64)>,
}

impl Transform {
    /// Builds the transform; every range must satisfy `0 < lo < hi`.
    pub(super) fn new(ranges: &[(f64, f64)]) -> anyhow::Result<Self> {
        for &(lo, hi) in ranges {
            anyhow::ensure!(
                lo > 0.0 && lo.is_finite() && hi > lo && hi.is_finite(),
                "invalid parameter range ({lo}, {hi}): ranges must be positive and ordered"
            );
        }
        Ok(Self {
            logs: ranges.iter().map(|&(lo, hi)| (lo.ln(), hi.ln())).collect(),
        })
    }

    /// Maps unbounded coordinates to parameter space.
    pub(super) fn to_params(&self, u: &[f64]) -> Vec<f64> {
        u.iter()
            .zip(&self.logs)
            .map(|(u, (lo, hi))| {
                let s = 1.0 / (1.0 + (-u).exp());
                (lo + (hi - lo) * s).exp()
            })
            .collect()
    }

    /// Maps parameters to unbounded coordinates, clamping into the ranges.
    pub(super) fn to_u(&self, p: &[f64]) -> Vec<f64> {
        p.iter()
            .zip(&self.logs)
            .map(|(p, (lo, hi))| {
                let t = ((p.ln() - lo) / (hi - lo)).clamp(1e-9, 1.0 - 1e-9);
                (t / (1.0 - t)).ln()
            })
            .collect()
    }

    /// Parameter-space bounds of one coordinate.
    pub(super) fn bounds(&self, index: usize) -> (f64, f64) {
        (self.logs[index].0.exp(), self.logs[index].1.exp())
    }

    /// The derivative `dp/du` of the transform at the coordinates `u`.
    ///
    /// The transform is `p = exp(ln lo + (ln hi − ln lo)·σ(u))`, so the
    /// derivative is `p·(ln hi − ln lo)·σ(u)·(1 − σ(u))`: it vanishes at
    /// both ends of the range, where the parameter cannot move.
    pub(super) fn scales(&self, u: &[f64]) -> Vec<f64> {
        u.iter()
            .zip(&self.logs)
            .map(|(u, (lo, hi))| {
                let s = 1.0 / (1.0 + (-u).exp());
                let p = (lo + (hi - lo) * s).exp();
                p * (hi - lo) * s * (1.0 - s)
            })
            .collect()
    }
}

/// Residual problem shared by every multistart.
pub(super) struct Problem<'a> {
    circuit: &'a Circuit,
    frequencies: &'a [f64],
    impedances: &'a [Complex64],
    data_weights: &'a [f64],
    transform: &'a Transform,
    robust: RobustLoss,
    evaluations: usize,
    max_evaluations: usize,
}

impl<'a> Problem<'a> {
    pub(super) fn new(
        circuit: &'a Circuit,
        frequencies: &'a [f64],
        impedances: &'a [Complex64],
        data_weights: &'a [f64],
        transform: &'a Transform,
        robust: RobustLoss,
        max_evaluations: usize,
    ) -> Self {
        Self {
            circuit,
            frequencies,
            impedances,
            data_weights,
            transform,
            robust,
            evaluations: 0,
            max_evaluations,
        }
    }

    /// Number of objective evaluations consumed so far.
    pub(super) fn evaluations(&self) -> usize {
        self.evaluations
    }

    /// True when the shared evaluation budget is exhausted.
    pub(super) fn budget_exhausted(&self) -> bool {
        self.evaluations >= self.max_evaluations
    }

    /// Robust loss selected for this problem.
    pub(super) fn robust(&self) -> RobustLoss {
        self.robust
    }

    /// Weighted scalar residuals `(Re, Im)` at `u`; counts one evaluation.
    pub(super) fn raw_residuals(&mut self, u: &[f64]) -> Vec<f64> {
        self.evaluations += 1;
        let params = self.transform.to_params(u);
        let mut out = Vec::with_capacity(2 * self.frequencies.len());
        for ((&frequency, impedance), &weight) in self
            .frequencies
            .iter()
            .zip(self.impedances)
            .zip(self.data_weights)
        {
            let fit = self.circuit.impedance(frequency, &params);
            out.push(weight * (impedance.re - fit.re));
            out.push(weight * (impedance.im - fit.im));
        }
        out
    }

    /// The weighted residuals and their Jacobian at `u`, in one pass.
    ///
    /// Counts one evaluation: the circuit's value and its derivatives come
    /// from the same traversal, so the Jacobian costs no extra objective
    /// evaluation.
    pub(super) fn residuals_and_jacobian(&mut self, u: &[f64]) -> (Vec<f64>, Vec<Vec<f64>>) {
        self.evaluations += 1;
        residuals_and_jacobian(
            self.circuit,
            self.frequencies,
            self.impedances,
            self.data_weights,
            self.transform,
            u,
        )
    }
}

/// IRLS weights for the configured robust loss.
pub(super) fn robust_weights(residuals: &[f64], robust: RobustLoss) -> Vec<f64> {
    match robust {
        RobustLoss::LeastSquares => vec![1.0; residuals.len()],
        RobustLoss::Huber(delta) => residuals
            .iter()
            .map(|r| {
                let a = r.abs();
                if a <= delta {
                    1.0
                } else {
                    (delta / a).sqrt()
                }
            })
            .collect(),
    }
}

/// Cost surrogate `Σ (w_i r_i)²` for frozen IRLS weights.
pub(super) fn robust_cost(residuals: &[f64], weights: &[f64]) -> f64 {
    residuals
        .iter()
        .zip(weights)
        .map(|(r, w)| (r * w).powi(2))
        .sum()
}

/// Outcome of one multistart.
#[derive(Clone)]
pub(super) struct LmOutcome {
    pub u: Vec<f64>,
    pub cost: f64,
    pub converged: bool,
    /// The optimizer stopped because **no step improved the cost** at any
    /// damping level: the iterate is a stationary point the Levenberg-Marquardt
    /// model cannot certify. It is not an incomplete fit.
    pub stalled: bool,
    pub iterations: usize,
    /// Norm of the last gradient used by the optimizer.
    pub gradient_norm: Option<f64>,
    /// Norm of the last accepted or rejected trial step.
    pub step_norm: Option<f64>,
    /// Absolute objective decrease of the last accepted step.
    pub objective_delta: Option<f64>,
}

/// Runs Levenberg-Marquardt from `u0` until convergence or budget exhaustion.
///
/// Coordinates marked in `fixed` receive an exactly zero step, so they stay at
/// their initial value while the rest are optimized.
pub(super) fn optimize(
    problem: &mut Problem,
    u0: &[f64],
    fixed: &[bool],
    config: &FitConfig,
) -> LmOutcome {
    let mut u = u0.to_vec();
    let mut lambda = 1e-3;
    // The value and the gradient come from the same traversal: one
    // evaluation gives both (the forward-difference Jacobian would cost
    // `k + 1`).
    let (mut residuals, mut jacobian) = problem.residuals_and_jacobian(&u);
    let mut weights = robust_weights(&residuals, problem.robust);
    let mut cost = robust_cost(&residuals, &weights);
    let mut converged = false;
    let mut stalled = false;
    let mut iterations = 0;
    let mut gradient_norm: Option<f64> = None;
    let mut step_norm: Option<f64> = None;
    let mut objective_delta: Option<f64> = None;
    for iteration in 0..config.max_iterations {
        if problem.budget_exhausted() {
            break;
        }
        iterations = iteration + 1;
        // Unit robust weights (least squares) leave every row unchanged
        // (`x * 1.0 == x`): the copy would only allocate.
        let scaled;
        let weighted: &[Vec<f64>] = if weights.iter().all(|&weight| weight == 1.0) {
            &jacobian
        } else {
            scaled = scale_rows(&jacobian, &weights);
            &scaled
        };
        let mut normal = jtj(weighted);
        let pseudo = residuals
            .iter()
            .zip(&weights)
            .map(|(r, w)| r * w)
            .collect::<Vec<_>>();
        let mut gradient = jt_vec(weighted, &pseudo);
        for (index, is_fixed) in fixed.iter().enumerate() {
            // A coordinate at the logistic saturation plateau (`|u| > 20`)
            // is numerically immobile: its Jacobian column vanishes and its
            // normal row/column are singular noise that poisons every LM
            // step, so the run gives up after one rejected iteration. Treat
            // it like a fixed parameter (zero row and column) so the
            // remaining coordinates keep optimizing; stationarity of the
            // whole system is decided by the projected step
            // (`docs/DATA.md`).
            let saturated = u[index].abs() > SATURATION_U;
            if *is_fixed || saturated {
                // Zero both the row and the column so the step in this
                // coordinate is exactly zero (otherwise the row couples it).
                for row in &mut normal {
                    row[index] = 0.0;
                }
                normal[index].fill(0.0);
                normal[index][index] = 1.0;
                gradient[index] = 0.0;
            }
        }
        gradient_norm = Some(norm(&gradient));
        // The trust region follows the iterate: it truncates the steps that
        // are large compared with where the optimizer already is.
        let mut radius = trust_radius(&u);
        let mut accepted = false;
        for _ in 0..12 {
            if problem.budget_exhausted() {
                break;
            }
            let Some(mut step) = damped_step(&normal, &gradient, lambda) else {
                // A system the solver cannot factor at this damping is a
                // rejected step, not a stationary point: more damping makes
                // it better conditioned.
                radius = (radius * TRUST_SHRINK).max(TRUST_RADIUS_MIN);
                lambda *= 5.0;
                continue;
            };
            bound_step(&u, &mut step, radius);
            let trial_step_norm = norm(&step);
            let negligible = trial_step_norm < config.tolerance * (1.0 + norm(&u));
            let candidate = u.iter().zip(&step).map(|(a, b)| a + b).collect::<Vec<_>>();
            let candidate_residuals = problem.raw_residuals(&candidate);
            let candidate_weights = robust_weights(&candidate_residuals, problem.robust);
            let candidate_cost = robust_cost(&candidate_residuals, &candidate_weights);
            if candidate_cost < cost {
                let improvement = (cost - candidate_cost) / cost.abs().max(f64::MIN_POSITIVE);
                step_norm = Some(trial_step_norm);
                objective_delta = Some((cost - candidate_cost).max(0.0));
                u = candidate;
                weights = candidate_weights;
                cost = candidate_cost;
                lambda = (lambda / 3.0).max(1e-12);
                accepted = true;
                // The gradient at the new point: one evaluation gives the
                // value and the derivatives together.
                let (moved_residuals, moved_jacobian) = problem.residuals_and_jacobian(&u);
                residuals = moved_residuals;
                jacobian = moved_jacobian;
                // An accepted step that moves the cost by less than the
                // numerical floor means no further progress is reachable:
                // reporting a fit at the objective floor as non-converged
                // made the ranking discard its best candidates
                // (`docs/DATA.md` §8.4).
                if negligible || improvement <= config.cost_tolerance {
                    converged = true;
                }
                break;
            }
            // A negligible step that does not improve the cost means the
            // iterate is already stationary: increasing lambda would only
            // shrink it further, so this is convergence, not stagnation.
            // The check applies at any damping level, not only the first
            // attempt: once the step has been squeezed to a negligible size,
            // no ordered decrease remains for LM to extract.
            if negligible {
                step_norm = Some(trial_step_norm);
                converged = true;
                break;
            }
            // The step was rejected: the region shrinks, so the next
            // attempt is shorter and stays closer to the linearization.
            radius = (radius * TRUST_SHRINK).max(TRUST_RADIUS_MIN);
            lambda *= 5.0;
        }
        if !accepted {
            // The inner loop gave up (no improving step at any damping): the
            // iterate is stationary.
            stalled = true;
            // The inner loop gave up (no improving step at any damping).
            // At a boundary optimum the saturated coordinates keep the raw
            // step from shrinking below the negligible threshold (their
            // sensitivities make the Jacobian near-singular), so test the
            // projected step instead: zero the components whose gradient
            // points *into* an active bound (moving them outward is
            // blocked; moving inward would increase the cost) and check
            // that the remaining coordinates are stationary. This is the
            // KKT condition LM cannot see through the logistic transform
            // (`docs/DATA.md`).
            let mut projected_normal = normal.clone();
            let mut projected_gradient = gradient.clone();
            for index in 0..projected_gradient.len() {
                if fixed.get(index).copied().unwrap_or(false) {
                    continue;
                }
                let saturated_upper = u[index] > SATURATION_U && gradient[index] <= 0.0;
                let saturated_lower = u[index] < -SATURATION_U && gradient[index] >= 0.0;
                if saturated_upper || saturated_lower {
                    // Treat the active bound exactly like a fixed parameter:
                    // zero row and column so the step in this coordinate is
                    // zero and only the free coordinates are tested.
                    for row in &mut projected_normal {
                        row[index] = 0.0;
                    }
                    projected_normal[index].fill(0.0);
                    projected_normal[index][index] = 1.0;
                    projected_gradient[index] = 0.0;
                }
            }
            if let Some(step) = damped_step(&projected_normal, &projected_gradient, lambda) {
                let projected_norm = norm(&step);
                step_norm = Some(projected_norm);
                if projected_norm < config.tolerance * (1.0 + norm(&u)) {
                    converged = true;
                }
            }
            break;
        }
        if converged {
            break;
        }
    }
    LmOutcome {
        u,
        cost,
        converged,
        stalled: stalled && !converged,
        iterations,
        gradient_norm,
        step_norm,
        objective_delta,
    }
}

/// The Levenberg-Marquardt step `-(N + λ D)⁻¹ g`, with `D` the diagonal of
/// the normal matrix `N` (floored at 1e-12).
///
/// The system is solved in the coordinates scaled by `√D`, where it reads
/// `(D^-½ N D^-½ + λ I) y = -D^-½ g` and `step = D^-½ y`. The step is the same
/// in exact arithmetic, but the scaled matrix has a unit diagonal, so its
/// conditioning no longer carries the spread of the parameter sensitivities.
/// Unscaled, that spread (squared by `JᵀJ`) made the factorisation report
/// a singular system at most random starts of a deep circuit, and the
/// optimizer stopped there without trying a single step.
fn damped_step(normal: &[Vec<f64>], gradient: &[f64], lambda: f64) -> Option<Vec<f64>> {
    let scale = normal
        .iter()
        .enumerate()
        .map(|(d, row)| row[d].abs().max(1e-12).sqrt())
        .collect::<Vec<_>>();
    let scaled = normal
        .iter()
        .enumerate()
        .map(|(i, row)| {
            row.iter()
                .enumerate()
                .map(|(j, value)| value / (scale[i] * scale[j]) + if i == j { lambda } else { 0.0 })
                .collect::<Vec<_>>()
        })
        .collect::<Vec<_>>();
    let rhs = gradient
        .iter()
        .zip(&scale)
        .map(|(g, s)| -g / s)
        .collect::<Vec<_>>();
    let y = lstsq_qr(scaled, rhs)?;
    Some(y.iter().zip(&scale).map(|(y, s)| y / s).collect())
}

fn scale_rows(jacobian: &[Vec<f64>], weights: &[f64]) -> Vec<Vec<f64>> {
    jacobian
        .iter()
        .zip(weights)
        .map(|(row, weight)| row.iter().map(|value| value * weight).collect())
        .collect()
}

/// Normal matrix `JᵀJ`.
pub(super) fn jtj(jacobian: &[Vec<f64>]) -> Vec<Vec<f64>> {
    let k = jacobian.first().map_or(0, Vec::len);
    let mut out = vec![vec![0.0; k]; k];
    for row in jacobian {
        for i in 0..k {
            for j in i..k {
                let value = row[i] * row[j];
                out[i][j] += value;
                if i != j {
                    out[j][i] += value;
                }
            }
        }
    }
    out
}

/// Matrix-vector product `Jᵀv`.
pub(super) fn jt_vec(jacobian: &[Vec<f64>], vector: &[f64]) -> Vec<f64> {
    let k = jacobian.first().map_or(0, Vec::len);
    let mut out = vec![0.0; k];
    for (row, &value) in jacobian.iter().zip(vector) {
        for (j, &entry) in row.iter().enumerate() {
            out[j] += entry * value;
        }
    }
    out
}

fn mat_vec(matrix: &[Vec<f64>], vector: &[f64]) -> Vec<f64> {
    matrix
        .iter()
        .map(|row| row.iter().zip(vector).map(|(a, b)| a * b).sum())
        .collect()
}

/// Inverse of a small symmetric matrix, column by column.
pub(super) fn invert(matrix: &[Vec<f64>]) -> Option<Vec<Vec<f64>>> {
    let k = matrix.len();
    let mut inverse = vec![vec![0.0; k]; k];
    for column in 0..k {
        let mut unit = vec![0.0; k];
        unit[column] = 1.0;
        let solution = lstsq_qr(matrix.to_vec(), unit)?;
        for row in 0..k {
            inverse[row][column] = solution[row];
        }
    }
    Some(inverse)
}

/// Approximate condition number of `JᵀJ` by power and inverse iteration.
pub(super) fn condition_estimate(matrix: &[Vec<f64>]) -> Option<f64> {
    let k = matrix.len();
    if k == 0 {
        return None;
    }
    let mut vector = vec![1.0 / (k as f64).sqrt(); k];
    let mut lambda_max = 0.0;
    for _ in 0..60 {
        let moved = mat_vec(matrix, &vector);
        lambda_max = norm(&moved);
        if lambda_max <= f64::MIN_POSITIVE {
            return None;
        }
        vector = moved.iter().map(|v| v / lambda_max).collect();
    }
    let mut vector = vec![1.0 / (k as f64).sqrt(); k];
    let mut inverse_norm = 0.0;
    for _ in 0..60 {
        let moved = lstsq_qr(matrix.to_vec(), vector.clone())?;
        inverse_norm = norm(&moved);
        if inverse_norm <= f64::MIN_POSITIVE {
            return None;
        }
        vector = moved.iter().map(|v| v / inverse_norm).collect();
    }
    Some(lambda_max * inverse_norm)
}
