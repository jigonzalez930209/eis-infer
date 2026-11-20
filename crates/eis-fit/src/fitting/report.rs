//! Covariance, identifiability flags and the public [`FitResult`].

use super::lm::{condition_estimate, invert, jtj, LmOutcome, Problem, Transform};
use super::widen::at_bound_value;
use super::{FitConfig, FitResult, ParameterEstimate, ResidualPoint};
use crate::covariance::is_positive_semidefinite;
use eis_core::Circuit;

/// Overwrites fixed parameter entries.
pub(super) fn apply_fixed(params: &mut [f64], fixed: &[Option<f64>]) {
    for (index, value) in fixed.iter().enumerate() {
        if let Some(value) = value {
            params[index] = *value;
        }
    }
}

/// Parameter names in depth-first order, with suffixes for two-parameter
/// elements (`CPE1.Q`, `Wo1.tau`, ...).
pub(super) fn parameter_names(circuit: &Circuit) -> Vec<String> {
    let mut names = Vec::new();
    for element in circuit.elements() {
        for suffix in element.kind.parameter_suffixes() {
            names.push(if suffix.is_empty() {
                element.name.clone()
            } else {
                format!("{}.{suffix}", element.name)
            });
        }
    }
    names
}

/// Inputs of the post-fit report (keeps `assemble` under the clippy arity cap).
pub(super) struct ReportInputs<'a, 'p> {
    pub circuit: &'a Circuit,
    pub frequencies: &'a [f64],
    pub impedances: &'a [num_complex::Complex64],
    pub transform: &'a Transform,
    pub problem: &'a mut Problem<'p>,
    pub best: &'a LmOutcome,
    pub params: &'a [f64],
    pub names: &'a [String],
    pub fixed_mask: &'a [bool],
    pub evaluations: usize,
    pub config: &'a FitConfig,
}

/// Builds the public fit report from the best start and the local Jacobian.
pub(super) fn assemble(input: ReportInputs<'_, '_>) -> FitResult {
    let ReportInputs {
        circuit,
        frequencies,
        impedances,
        transform,
        problem,
        best,
        params,
        names,
        fixed_mask,
        evaluations,
        config,
    } = input;
    // The residuals and the Jacobian come from one evaluation: the
    // analytic gradient costs no extra objective evaluation.
    let (raw, jacobian) = problem.residuals_and_jacobian(&best.u);
    let rss = raw.iter().map(|r| r * r).sum::<f64>();
    let n_scalar = raw.len();
    let k = circuit.param_count();
    let free_indices = (0..k)
        .filter(|&index| !fixed_mask[index])
        .collect::<Vec<_>>();
    let free_k = free_indices.len();
    let normal = jtj(&jacobian);
    let covariance = if free_k > 0 && n_scalar > free_k {
        let free_normal = free_indices
            .iter()
            .map(|&i| {
                free_indices
                    .iter()
                    .map(|&j| normal[i][j])
                    .collect::<Vec<_>>()
            })
            .collect::<Vec<_>>();
        invert(&free_normal)
            .or_else(|| {
                let scale =
                    (0..free_k).map(|i| free_normal[i][i].abs()).sum::<f64>() / free_k as f64;
                let mut damped = free_normal.clone();
                for (i, row) in damped.iter_mut().enumerate() {
                    row[i] += 1e-9 * scale.max(f64::MIN_POSITIVE);
                }
                invert(&damped)
            })
            .map(|inverse| {
                let mut full = vec![vec![0.0; k]; k];
                for (a, &i) in free_indices.iter().enumerate() {
                    for (b, &j) in free_indices.iter().enumerate() {
                        full[i][j] = inverse[a][b];
                    }
                }
                full
            })
    } else {
        None
    };
    let sigma2 = if n_scalar > free_k {
        rss / (n_scalar - free_k).max(1) as f64
    } else {
        f64::NAN
    };

    let transform_derivative = |index: usize| -> f64 {
        let (lo, hi) = transform.bounds(index);
        let value = params[index];
        let span = (hi.ln() - lo.ln()).max(f64::MIN_POSITIVE);
        let t = ((value.ln() - lo.ln()) / span).clamp(1e-12, 1.0 - 1e-12);
        value * span * t * (1.0 - t)
    };
    // The inverse above lives in the optimizer's unbounded coordinates. The
    // chain rule back to the DSL parameters is a diagonal scaling by
    // `dθ/du`, so the natural covariance is `σ² · D · (JᵀJ)⁻¹ · D`. Fixed
    // parameters keep a zero row and column, which makes the matrix safe to
    // propagate without a second mask.
    let natural_covariance = covariance.as_ref().map(|inverse| {
        let derivatives = (0..k)
            .map(|index| {
                if fixed_mask[index] {
                    0.0
                } else {
                    transform_derivative(index)
                }
            })
            .collect::<Vec<_>>();
        let mut matrix = vec![vec![0.0; k]; k];
        for row in 0..k {
            for column in 0..=row {
                // The inverse should be symmetric; averaging the two triangles
                // removes the round-off asymmetry before the Cholesky check.
                let raw = 0.5 * (inverse[row][column] + inverse[column][row]);
                let value = sigma2.max(0.0) * raw * derivatives[row] * derivatives[column];
                matrix[row][column] = value;
                matrix[column][row] = value;
            }
        }
        matrix
    });
    let mut estimates = Vec::with_capacity(k);
    for (index, name) in names.iter().enumerate() {
        let (lo, hi) = transform.bounds(index);
        let value = params[index];
        let at_bound = at_bound_value(value, lo, hi);
        let std_error = if fixed_mask[index] {
            None
        } else {
            natural_covariance
                .as_ref()
                .map(|matrix| matrix[index][index].max(0.0).sqrt())
        };
        let identifiable = !fixed_mask[index]
            && !at_bound
            && std_error.is_some_and(|se| {
                se / value.abs().max(f64::MIN_POSITIVE) <= config.identifiability_ratio
            });
        let correlated_with = if fixed_mask[index] {
            Vec::new()
        } else {
            natural_covariance
                .as_ref()
                .map(|matrix| correlated_names(matrix, index, names, config.correlation_threshold))
                .unwrap_or_default()
        };
        estimates.push(ParameterEstimate {
            name: name.clone(),
            value,
            std_error,
            ci95: std_error.map(|se| (value - 1.96 * se, value + 1.96 * se)),
            identifiable,
            at_bound,
            correlated_with,
        });
    }
    // Export the matrix only when it is a valid covariance: a near-singular
    // normal matrix can keep a positive diagonal while curving negatively in
    // another direction, and a consumer would propagate the garbage.
    let (exported_covariance, invalid_covariance) = match natural_covariance {
        Some(matrix) => {
            let valid = is_positive_semidefinite(&matrix)
                && (0..k).all(|index| fixed_mask[index] || matrix[index][index] > 0.0);
            if valid {
                (Some(matrix), false)
            } else {
                (None, true)
            }
        }
        None => (None, false),
    };

    let mut residuals = Vec::with_capacity(frequencies.len());
    let mut squared_relative = 0.0;
    for (&frequency, impedance) in frequencies.iter().zip(impedances) {
        let fit = circuit.impedance(frequency, params);
        let residual_re = impedance.re - fit.re;
        let residual_im = impedance.im - fit.im;
        let relative = residual_re.hypot(residual_im) / impedance.norm().max(1e-300);
        squared_relative += relative * relative;
        residuals.push(ResidualPoint {
            frequency_hz: frequency,
            residual_re,
            residual_im,
            relative,
        });
    }
    let relative_rmse = (squared_relative / frequencies.len() as f64).sqrt();

    let mut warnings = Vec::new();
    if best.stalled {
        warnings.push(
            "the optimizer reached a stationary point it could not certify (no step \
             improved the cost at any damping level)"
                .to_string(),
        );
    } else if !best.converged {
        warnings.push("best multistart did not converge".to_string());
    }
    if problem.budget_exhausted() {
        warnings.push("evaluation budget exhausted".to_string());
    }
    if covariance.is_none() {
        warnings
            .push("covariance could not be computed (singular or ill-posed Jacobian)".to_string());
    } else if invalid_covariance {
        warnings.push(
            "the parameter covariance is not positive semidefinite; the matrix is not exported"
                .to_string(),
        );
    }
    let at_bounds = estimates
        .iter()
        .filter(|estimate| estimate.at_bound)
        .map(|estimate| estimate.name.clone())
        .collect::<Vec<_>>();
    if !at_bounds.is_empty() {
        warnings.push(format!("parameters at a bound: {}", at_bounds.join(", ")));
    }
    if let Some(condition) = condition_estimate(&normal) {
        if condition > 1e12 {
            warnings.push(format!(
                "ill-conditioned Jacobian (condition ≈ {condition:.1e})"
            ));
        }
    }
    let correlated = estimates
        .iter()
        .filter(|estimate| !estimate.correlated_with.is_empty())
        .count();
    if correlated > 0 {
        warnings.push(format!("{correlated} parameters are strongly correlated"));
    }

    let frequencies_of_residuals = residuals
        .iter()
        .map(|point| point.frequency_hz)
        .collect::<Vec<_>>();
    FitResult {
        circuit: circuit.code.clone(),
        parameters: estimates,
        converged: best.converged,
        stalled: best.stalled,
        evaluations: evaluations + problem.evaluations(),
        iterations: best.iterations,
        rss,
        rmse: (rss / n_scalar as f64).sqrt(),
        relative_rmse,
        residuals,
        condition_estimate: condition_estimate(&normal),
        covariance: exported_covariance,
        warnings,
        ranking_floor_relative: config.ranking_floor_relative,
        effective_fraction: config.effective_fraction,
        nominal_small_sample: config.nominal_small_sample,
        known_variance: config.known_variance,
        floor_weight: floor_weight(&config.point_sigma, &frequencies_of_residuals),
    }
}

/// Mean of `1 / sigma(f)²` over `frequencies` (one without a table).
fn floor_weight(table: &[(f64, f64)], frequencies: &[f64]) -> f64 {
    if table.is_empty() || frequencies.is_empty() {
        return 1.0;
    }
    frequencies
        .iter()
        .map(|&frequency| {
            crate::kk::interpolate_log(table, frequency)
                .filter(|sigma| sigma.is_finite() && *sigma > 0.0)
                .map_or(1.0, |sigma| sigma.powi(-2))
        })
        .sum::<f64>()
        / frequencies.len() as f64
}

fn correlated_names(
    covariance: &[Vec<f64>],
    index: usize,
    names: &[String],
    threshold: f64,
) -> Vec<String> {
    let k = covariance.len();
    let diagonal = (0..k)
        .map(|j| covariance[j][j].max(0.0))
        .collect::<Vec<_>>();
    (0..k)
        .filter(|&j| j != index)
        .filter_map(|j| {
            let denominator = (diagonal[index] * diagonal[j]).sqrt();
            if denominator <= 0.0 {
                return None;
            }
            let rho = covariance[index][j] / denominator;
            (rho.abs() > threshold).then(|| names[j].clone())
        })
        .collect()
}
