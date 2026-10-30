//! Integration tests of the QR least-squares solver.

use eis_fit::linalg::{lstsq_qr, matrix_rank};

#[test]
fn solves_exact_overdetermined_system() {
    let a = vec![vec![1.0, 0.0], vec![0.0, 1.0], vec![1.0, 1.0]];
    let b = vec![1.0, 2.0, 3.0];
    let x = lstsq_qr(a, b).unwrap();
    assert!((x[0] - 1.0).abs() < 1e-12, "{x:?}");
    assert!((x[1] - 2.0).abs() < 1e-12, "{x:?}");
}

#[test]
fn solves_least_squares_and_orthogonalizes_residual() {
    // Fit y = 2x + 1 to points perturbed by a constant offset.
    let data = [0.0, 1.0, 2.0, 3.0, 4.0];
    let a = data.iter().map(|x| vec![*x, 1.0]).collect::<Vec<_>>();
    let b = data.iter().map(|x| 2.0 * x + 1.0 + 0.3).collect::<Vec<_>>();
    let x = lstsq_qr(a.clone(), b.clone()).unwrap();
    assert!((x[0] - 2.0).abs() < 1e-12, "{x:?}");
    assert!((x[1] - 1.3).abs() < 1e-12, "{x:?}");

    // The residual must be orthogonal to the columns of A.
    let residual = a
        .iter()
        .zip(&b)
        .map(|(row, y)| y - row[0] * x[0] - row[1] * x[1])
        .collect::<Vec<_>>();
    for column in 0..2 {
        let dot = a
            .iter()
            .zip(&residual)
            .map(|(row, r)| row[column] * r)
            .sum::<f64>();
        assert!(dot.abs() < 1e-12, "column {column}: {dot}");
    }
}

#[test]
fn rejects_underdetermined_and_empty_systems() {
    assert!(lstsq_qr(vec![vec![1.0, 2.0]], vec![1.0]).is_none());
    assert!(lstsq_qr(vec![], vec![1.0]).is_none());
}

#[test]
fn rejects_near_singular_collinear_system() {
    // The second column is almost exactly twice the first: the residual pivot
    // is ~1e-13, far below the relative singularity tolerance.
    let a = vec![vec![1.0, 2.0], vec![2.0, 4.0], vec![3.0, 6.0 + 1e-13]];
    let b = vec![1.0, 2.0, 3.0];
    assert!(lstsq_qr(a, b).is_none());
}

#[test]
fn rejects_non_finite_entries() {
    let a = vec![vec![1.0, 0.0], vec![0.0, f64::NAN], vec![1.0, 1.0]];
    let b = vec![1.0, 2.0, 3.0];
    assert!(lstsq_qr(a, b).is_none());
}

#[test]
fn solves_well_conditioned_scaled_system() {
    // Columns differ by eight orders of magnitude but remain independent.
    let a = vec![vec![1e-4, 0.0], vec![0.0, 1e4], vec![1e-4, 1e4]];
    let b = vec![1.0, 1.0, 2.0];
    let x = lstsq_qr(a, b).unwrap();
    assert!((x[0] - 1e4).abs() / 1e4 < 1e-9, "{x:?}");
    assert!((x[1] - 1e-4).abs() / 1e-4 < 1e-9, "{x:?}");
}

#[test]
fn matrix_rank_counts_pivots_after_column_scaling() {
    let identity = vec![
        vec![1.0, 0.0, 0.0],
        vec![0.0, 1.0, 0.0],
        vec![0.0, 0.0, 1.0],
    ];
    assert_eq!(matrix_rank(&identity, 1e-10), Some(3));
    // The same direction appears twice; the rank is one.
    let duplicated = vec![vec![1.0, 2.0], vec![2.0, 4.0], vec![3.0, 6.0]];
    assert_eq!(matrix_rank(&duplicated, 1e-10), Some(1));
    // Column scaling must not hide an independent direction.
    let scaled = vec![vec![1e-9, 0.0], vec![0.0, 1e9]];
    assert_eq!(matrix_rank(&scaled, 1e-10), Some(2));
}

#[test]
fn matrix_rank_handles_empty_zero_and_invalid_input() {
    assert_eq!(matrix_rank(&[], 1e-10), Some(0));
    assert_eq!(matrix_rank(&[vec![0.0, 0.0]], 1e-10), Some(0));
    assert_eq!(matrix_rank(&[vec![1.0], vec![2.0, 3.0]], 1e-10), None);
    assert_eq!(matrix_rank(&[vec![f64::NAN]], 1e-10), None);
    assert_eq!(matrix_rank(&[vec![1.0]], 0.0), None);
}
