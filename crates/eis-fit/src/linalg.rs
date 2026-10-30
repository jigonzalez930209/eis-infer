//! Numerical linear algebra without external dependencies.

/// Least squares via Householder QR factorization.
///
/// Solves `min ||A x - b||` for a row-major `m × n` matrix `a` and a vector
/// `b` of length `m`. It is stable even when the columns have very different
/// scales, unlike the normal equations, which square the condition number.
///
/// # Returns
///
/// `None` if there are no columns, if `m < n`, if any column is zero, if any
/// input is not finite, or if the matrix is numerically singular relative to
/// its largest column norm (`1e-12 × max_norm`).
pub fn lstsq_qr(mut a: Vec<Vec<f64>>, mut b: Vec<f64>) -> Option<Vec<f64>> {
    let rows = b.len();
    let columns = a.first().map_or(0, Vec::len);
    if columns == 0 || rows < columns || a.len() != rows {
        return None;
    }
    // Non-finite data cannot produce a meaningful solve, and NaN comparisons
    // would silently defeat every singularity test below.
    if a.iter()
        .any(|row| row.len() != columns || row.iter().any(|value| !value.is_finite()))
        || b.iter().any(|value| !value.is_finite())
    {
        return None;
    }
    // Relative threshold against the largest column norm: a pivot that is
    // negligible compared with the data marks a numerically singular system.
    let max_norm = (0..columns)
        .map(|k| a.iter().map(|row| row[k] * row[k]).sum::<f64>().sqrt())
        .fold(0.0, f64::max);
    if !max_norm.is_finite() || max_norm <= 0.0 {
        return None;
    }
    for k in 0..columns {
        let norm = a[k..].iter().map(|row| row[k] * row[k]).sum::<f64>().sqrt();
        if !norm.is_finite() || norm <= 1e-12 * max_norm {
            return None;
        }
        // Householder reflector that zeroes column k below the diagonal.
        let alpha = if a[k][k] > 0.0 { -norm } else { norm };
        let mut v = a[k..].iter().map(|row| row[k]).collect::<Vec<_>>();
        v[0] -= alpha;
        let v_norm2 = v.iter().map(|value| value * value).sum::<f64>();
        if v_norm2 <= f64::MIN_POSITIVE {
            continue;
        }
        // Projection of every remaining column onto the reflector.
        let mut dots = vec![0.0f64; columns - k];
        for (vi, row) in v.iter().zip(&a[k..]) {
            for (j, dot) in dots.iter_mut().enumerate() {
                *dot += vi * row[k + j];
            }
        }
        for (vi, row) in v.iter().zip(a[k..].iter_mut()) {
            for (j, dot) in dots.iter().enumerate() {
                row[k + j] -= 2.0 * dot / v_norm2 * vi;
            }
        }
        let dot = v.iter().zip(&b[k..]).map(|(vi, bi)| vi * bi).sum::<f64>();
        let factor = 2.0 * dot / v_norm2;
        for (bi, vi) in b[k..].iter_mut().zip(&v) {
            *bi -= factor * vi;
        }
    }
    // Back substitution on the upper-triangular factor R.
    let mut x = vec![0.0f64; columns];
    for row in (0..columns).rev() {
        let mut sum = b[row];
        for j in row + 1..columns {
            sum -= a[row][j] * x[j];
        }
        if a[row][row].abs() <= 1e-12 * max_norm || !a[row][row].is_finite() {
            return None;
        }
        x[row] = sum / a[row][row];
    }
    Some(x)
}

/// Numerical rank of a row-major matrix.
///
/// Columns are scaled to unit maximum absolute value before elimination, so
/// parameters expressed in different units do not dominate the pivot test.
/// The rank is the number of pivots whose scaled magnitude exceeds
/// `relative_tolerance`; it estimates the number of independent directions in
/// the weighted Jacobian.
///
/// # Returns
///
/// `None` for a ragged matrix, a non-finite entry, or a non-positive
/// `relative_tolerance`. An empty matrix has rank zero.
pub fn matrix_rank(matrix: &[Vec<f64>], relative_tolerance: f64) -> Option<usize> {
    if !relative_tolerance.is_finite() || relative_tolerance <= 0.0 {
        return None;
    }
    let rows = matrix.len();
    if rows == 0 {
        return Some(0);
    }
    let columns = matrix[0].len();
    if matrix.iter().any(|row| row.len() != columns)
        || matrix.iter().flatten().any(|value| !value.is_finite())
    {
        return None;
    }
    if columns == 0 {
        return Some(0);
    }
    let mut values = matrix.to_vec();
    for column in 0..columns {
        let scale = values
            .iter()
            .map(|row| row[column].abs())
            .fold(0.0, f64::max);
        if scale > f64::MIN_POSITIVE {
            for row in &mut values {
                row[column] /= scale;
            }
        }
    }
    let mut rank = 0;
    for column in 0..columns {
        if rank == rows {
            break;
        }
        let pivot = (rank..rows)
            .max_by(|left, right| {
                values[*left][column]
                    .abs()
                    .total_cmp(&values[*right][column].abs())
            })
            .unwrap_or(rank);
        if values[pivot][column].abs() <= relative_tolerance {
            continue;
        }
        values.swap(rank, pivot);
        let pivot_value = values[rank][column];
        let pivot_row = values[rank].clone();
        let (_, tail) = values.split_at_mut(rank + 1);
        for line in tail {
            let factor = line[column] / pivot_value;
            if factor == 0.0 {
                continue;
            }
            for (index, value) in line.iter_mut().enumerate().skip(column) {
                *value -= factor * pivot_row[index];
            }
        }
        rank += 1;
    }
    Some(rank)
}
