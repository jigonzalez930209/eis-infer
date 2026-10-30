//! Numerical utilities shared by the impedance models.

use num_complex::Complex64;

/// Numerically stable complex `tanh`.
///
/// `Complex64::tanh` computes `sinh/cosh` and overflows to `inf/inf = NaN`
/// when the real part is large (typical of the finite Warburg element at high
/// frequency). For `|Re z| > 300` the result is indistinguishable from
/// `sign(Re z)` in f64.
pub fn complex_tanh(z: Complex64) -> Complex64 {
    let x = z.re;
    let y = z.im;
    if x.abs() > 300.0 {
        return Complex64::new(x.signum(), 0.0);
    }
    let denom = (2.0 * x).cosh() + (2.0 * y).cos();
    Complex64::new((2.0 * x).sinh(), (2.0 * y).sin()) / denom
}
