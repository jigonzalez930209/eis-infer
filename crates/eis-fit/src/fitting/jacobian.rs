//! The analytic Jacobian of the weighted residuals.
//!
//! The forward-difference Jacobian costs one objective evaluation per
//! parameter plus one: a circuit with `k` parameters needs `k + 1`
//! evaluations to know how the residuals move. The analytic one costs none:
//! the circuit's value and its derivatives travel together through the AST,
//! so a Levenberg-Marquardt iteration evaluates the objective **twice**
//! instead of `k + 2` times — once at the current point (value and
//! gradient) and once at the candidate.
//!
//! The chain rule has two links: the circuit's own derivative with respect
//! to its parameters, and the derivative of the bounded transform
//! (`p = exp(ln lo + (ln hi − ln lo)·σ(u))`) with respect to the unbounded
//! coordinates the optimizer works in.

use super::lm::Transform;
use eis_core::Circuit;
use num_complex::Complex64;

/// A dense Jacobian stored row by row in one buffer: `rows × columns`
/// values, row `i` at `data[i * columns..(i + 1) * columns]`. One allocation
/// instead of one per residual.
#[derive(Clone, Debug, PartialEq)]
pub(crate) struct Jacobian {
    columns: usize,
    data: Vec<f64>,
}

impl Jacobian {
    /// A zero Jacobian.
    pub(crate) fn zeros(rows: usize, columns: usize) -> Self {
        Self {
            columns,
            data: vec![0.0; rows * columns],
        }
    }

    /// Number of columns (the unbounded coordinates); 0 without rows.
    pub(crate) fn columns(&self) -> usize {
        if self.data.is_empty() {
            0
        } else {
            self.columns
        }
    }

    /// The rows, in residual order.
    pub(crate) fn iter(&self) -> std::slice::ChunksExact<'_, f64> {
        self.data.chunks_exact(self.columns.max(1))
    }

    /// Mutable row `index`.
    pub(crate) fn row_mut(&mut self, index: usize) -> &mut [f64] {
        &mut self.data[index * self.columns..(index + 1) * self.columns]
    }

    /// Every row multiplied by its weight.
    pub(crate) fn scaled_rows(&self, weights: &[f64]) -> Self {
        let mut out = self.clone();
        if self.columns > 0 {
            for (row, weight) in out.data.chunks_exact_mut(self.columns).zip(weights) {
                for value in row {
                    *value *= weight;
                }
            }
        }
        out
    }
}

/// The weighted residuals and their Jacobian in the unbounded coordinates.
///
/// The rows follow the residual order of the objective: the real part and
/// the imaginary part of every frequency, in that order. The Jacobian's
/// columns follow the unbounded coordinates `u`.
pub(super) fn residuals_and_jacobian(
    circuit: &Circuit,
    frequencies: &[f64],
    impedances: &[Complex64],
    data_weights: &[f64],
    transform: &Transform,
    u: &[f64],
) -> (Vec<f64>, Jacobian) {
    let params = transform.to_params(u);
    let scales = transform.scales(u);
    let mut residuals = Vec::with_capacity(2 * frequencies.len());
    let mut jacobian = Jacobian::zeros(2 * frequencies.len(), u.len());
    // One gradient buffer for every frequency: the evaluation allocates
    // nothing per point.
    let mut gradient = vec![Complex64::new(0.0, 0.0); params.len()];
    for (index, ((&frequency, &impedance), &weight)) in frequencies
        .iter()
        .zip(impedances)
        .zip(data_weights)
        .enumerate()
    {
        let value = circuit.impedance_with_gradient_into(frequency, &params, &mut gradient);
        residuals.push(weight * (impedance.re - value.re));
        residuals.push(weight * (impedance.im - value.im));
        for (column, derivative) in gradient.iter().enumerate() {
            // The chain rule: d(residual)/du = -w · dZ/dp · dp/du.
            let scaled = derivative * scales[column];
            jacobian.row_mut(2 * index)[column] = -weight * scaled.re;
            jacobian.row_mut(2 * index + 1)[column] = -weight * scaled.im;
        }
    }
    (residuals, jacobian)
}
