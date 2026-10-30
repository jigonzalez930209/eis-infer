//! Unit tests of the private quality-control helpers.

use super::{median, slope};

#[test]
fn median_handles_odd_and_even_lengths() {
    assert_eq!(median(&[]), 0.0);
    assert_eq!(median(&[3.0]), 3.0);
    assert_eq!(median(&[3.0, 1.0, 2.0]), 2.0);
    assert_eq!(median(&[4.0, 1.0, 3.0, 2.0]), 2.5);
}

#[test]
fn slope_matches_known_lines() {
    let x = [0.0, 1.0, 2.0, 3.0];
    let y = [1.0, 3.0, 5.0, 7.0];
    assert!((slope(&x, &y) - 2.0).abs() < 1e-12);
    let flat = [5.0, 5.0, 5.0, 5.0];
    assert!(slope(&x, &flat).abs() < 1e-12);
    assert_eq!(slope(&[1.0], &[2.0]), 0.0);
}
