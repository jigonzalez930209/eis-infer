//! Private tests for the Sobol generator: direction numbers, stratification
//! and the large-dimension fallback.

use super::sobol::{sobol, sobol_reference_block, sobol_sequence};

const TOLERANCE: f64 = 1e-12;

fn assert_close(actual: f64, expected: f64) {
    assert!(
        (actual - expected).abs() < TOLERANCE,
        "expected {expected}, got {actual}"
    );
}

#[test]
fn golden_first_points_match_the_reference_sequence() {
    let points = sobol_sequence(4, 3, None);
    let expected = [
        [0.5, 0.5, 0.5],
        [0.75, 0.25, 0.25],
        [0.25, 0.75, 0.75],
        [0.375, 0.375, 0.625],
    ];
    for (point, expected) in points.iter().zip(expected) {
        for (actual, expected) in point.iter().zip(expected) {
            assert_close(*actual, expected);
        }
    }
}

#[test]
fn the_first_sixteen_points_stratify_each_dimension() {
    let points = sobol_reference_block(16, 3);
    for dimension in 0..3 {
        let mut bins = [0usize; 16];
        for point in &points {
            let bin = (point[dimension] * 16.0).floor() as usize;
            bins[bin.min(15)] += 1;
        }
        assert!(
            bins.iter().all(|count| *count == 1),
            "dimension {dimension} is not stratified: {bins:?}"
        );
    }
}

#[test]
fn the_sequence_is_deterministic_and_seed_sensitive() {
    let first = sobol(8, 4, 42);
    let second = sobol(8, 4, 42);
    assert_eq!(first, second);
    assert_ne!(first, sobol(8, 4, 43));

    for point in &first {
        for value in point {
            assert!((0.0..1.0).contains(value), "out of range: {value}");
        }
    }
}

#[test]
fn dimensions_above_the_table_fall_back_without_panicking() {
    let points = sobol(4, 40, 7);
    assert_eq!(points.len(), 4);
    assert!(points.iter().all(|point| point.len() == 40));
    assert!(points
        .iter()
        .flatten()
        .all(|value| (0.0..1.0).contains(value)));
}

#[test]
fn empty_requests_return_empty_vectors() {
    assert!(sobol(0, 3, 1).is_empty());
    assert!(sobol(4, 0, 1).is_empty());
}
