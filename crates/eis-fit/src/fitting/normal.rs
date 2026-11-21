//! Dense helpers of the Levenberg-Marquardt normal equations: JᵀJ, Jᵀr,
//! inversion and the condition estimate.

use super::jacobian::Jacobian;
use super::trust::norm;
use crate::linalg::lstsq_qr;

/// Normal matrix `JᵀJ`.
pub(super) fn jtj(jacobian: &Jacobian) -> Vec<Vec<f64>> {
    let k = jacobian.columns();
    // Upper triangle in a flat buffer, then mirrored: each entry receives
    // the same products in the same row order as a full accumulation, so
    // the matrix is bit-identical at half the additions.
    let mut upper = vec![0.0; k * k];
    for row in jacobian.iter() {
        for (i, &left) in row.iter().enumerate() {
            let line = &mut upper[i * k..(i + 1) * k];
            for (entry, &right) in line[i..].iter_mut().zip(&row[i..]) {
                *entry += left * right;
            }
        }
    }
    (0..k)
        .map(|i| {
            (0..k)
                .map(|j| {
                    if j >= i {
                        upper[i * k + j]
                    } else {
                        upper[j * k + i]
                    }
                })
                .collect()
        })
        .collect()
}

/// Matrix-vector product `Jᵀv`.
pub(super) fn jt_vec(jacobian: &Jacobian, vector: &[f64]) -> Vec<f64> {
    let k = jacobian.columns();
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
