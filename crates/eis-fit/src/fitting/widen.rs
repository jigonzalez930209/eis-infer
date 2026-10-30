//! One-shot local bound expansion when a free parameter sits on a box edge.

use eis_core::Circuit;
use num_complex::Complex64;

/// Relative RMSE above which a bound hit is treated as a truncated search.
pub(super) const REL_RMSE_GATE: f64 = 1e-3;
/// Decades applied to a scale parameter on the active edge.
const DECADES: f64 = 3.0;

/// True when `value` sits on either edge of `(lo, hi)` (0.1 % tolerance).
pub(super) fn at_bound_value(value: f64, lo: f64, hi: f64) -> bool {
    value <= lo * (1.0 + 1e-3) || value >= hi * (1.0 - 1e-3)
}

/// Relative RMSE of `params` against the measured spectrum.
pub(super) fn relative_rmse(
    circuit: &Circuit,
    frequencies: &[f64],
    impedances: &[Complex64],
    params: &[f64],
) -> f64 {
    if frequencies.is_empty() {
        return f64::INFINITY;
    }
    let mut squared = 0.0;
    for (&frequency, impedance) in frequencies.iter().zip(impedances) {
        let fit = circuit.impedance(frequency, params);
        let residual = (impedance.re - fit.re).hypot(impedance.im - fit.im);
        let relative = residual / impedance.norm().max(1e-300);
        squared += relative * relative;
    }
    (squared / frequencies.len() as f64).sqrt()
}

/// Expands only the active edges of free parameters that sit on a bound.
///
/// Scale parameters move by three decades; CPE exponents open to `[0.05, 1]`.
/// Returns `None` when nothing is stuck.
pub(super) fn widen_ranges(
    ranges: &[(f64, f64)],
    params: &[f64],
    names: &[String],
    fixed_mask: &[bool],
) -> Option<Vec<(f64, f64)>> {
    let mut widened = ranges.to_vec();
    let mut any = false;
    for (index, (&(lo, hi), &value)) in ranges.iter().zip(params).enumerate() {
        if fixed_mask.get(index).copied().unwrap_or(false) {
            continue;
        }
        if !at_bound_value(value, lo, hi) {
            continue;
        }
        any = true;
        if names.get(index).is_some_and(|name| name.ends_with(".n")) {
            widened[index] = (0.05, 1.0);
        } else if value <= lo * 1.001 {
            widened[index] = ((lo / 10f64.powf(DECADES)).max(f64::MIN_POSITIVE), hi);
        } else {
            widened[index] = (lo, hi * 10f64.powf(DECADES));
        }
    }
    any.then_some(widened)
}
