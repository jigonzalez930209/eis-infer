//! Impedance-space discrepancy between two fitted circuits.
//!
//! Two models whose responses differ by less than the fit's own residual over
//! the measured window are *indistinguishable* for that measurement: the data
//! cannot separate them, and reporting one of them as "the" answer carries no
//! more information than reporting the other. This module measures that
//! difference in the space where the physics lives (the complex impedance),
//! not in the space where the labels live (the circuit string).
//!
//! The measure is modulus-relative, like the fit's `relative_rmse`, so the
//! two numbers are directly comparable: a discrepancy below the reference's
//! relative RMSE means the two models fit the data equally well.

use crate::circuit::Circuit;
use num_complex::Complex64;
use serde::{Deserialize, Serialize};

/// Discrepancy between two circuits over a frequency window.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct ImpedanceDiscrepancy {
    /// Largest relative discrepancy over the window: `max |Z_a - Z_b| / |Z_b|`.
    pub max_relative: f64,
    /// Root-mean-square of the relative discrepancy over the window.
    pub rms_relative: f64,
    /// Frequency (Hz) where the relative discrepancy peaks (the `ω*` of gate
    /// D3.2, computed for this pair).
    pub frequency_hz: f64,
}

/// Relative floor of the discrepancy denominator.
///
/// Where the reference impedance crosses zero the ratio would diverge; the
/// floor is relative to the window's own impedance scale, so the measure
/// stays invariant under a global impedance scaling.
const DENOMINATOR_FLOOR: f64 = 1e-9;

/// Discrepancy between two circuits evaluated at their fitted parameters.
///
/// Returns `None` when the frequency list is empty, when a parameter vector
/// does not match its circuit's parameter count, or when the reference
/// response is not finite and non-zero over the window (a degenerate model
/// cannot be a reference).
pub fn impedance_discrepancy(
    a: &Circuit,
    a_parameters: &[f64],
    b: &Circuit,
    b_parameters: &[f64],
    frequencies: &[f64],
) -> Option<ImpedanceDiscrepancy> {
    if a_parameters.len() != a.param_count() || b_parameters.len() != b.param_count() {
        return None;
    }
    let response_a = a.simulate(frequencies, a_parameters);
    let response_b = b.simulate(frequencies, b_parameters);
    response_discrepancy(&response_a, &response_b, frequencies)
}

/// Discrepancy between two precomputed impedance responses.
///
/// `a` is the candidate and `b` the reference: the ratio divides by the
/// reference's modulus. Returns `None` when the responses and the frequency
/// list do not align or the reference response is degenerate.
pub fn response_discrepancy(
    response_a: &[Complex64],
    response_b: &[Complex64],
    frequencies: &[f64],
) -> Option<ImpedanceDiscrepancy> {
    if frequencies.is_empty() || response_a.len() != frequencies.len() {
        return None;
    }
    if response_b.len() != frequencies.len() {
        return None;
    }
    let scale = response_b
        .iter()
        .map(|value| value.norm())
        .fold(0.0f64, f64::max);
    if !scale.is_finite() || scale <= 0.0 {
        return None;
    }
    let floor = scale * DENOMINATOR_FLOOR;
    let mut max_relative = 0.0f64;
    let mut sum_of_squares = 0.0f64;
    let mut peak_frequency = frequencies[0];
    for (index, frequency) in frequencies.iter().enumerate() {
        let denominator = response_b[index].norm().max(floor);
        let relative = (response_a[index] - response_b[index]).norm() / denominator;
        sum_of_squares += relative * relative;
        if relative > max_relative {
            max_relative = relative;
            peak_frequency = *frequency;
        }
    }
    Some(ImpedanceDiscrepancy {
        max_relative,
        rms_relative: (sum_of_squares / frequencies.len() as f64).sqrt(),
        frequency_hz: peak_frequency,
    })
}

/// Whether a discrepancy stays below the given tolerance.
///
/// The tolerance is the reference model's own modulus-relative RMSE: a
/// candidate that never departs from the reference by more than the
/// reference's residual cannot be distinguished from it by the data.
pub fn is_indistinguishable(discrepancy: &ImpedanceDiscrepancy, tolerance: f64) -> bool {
    discrepancy.max_relative <= tolerance
}
