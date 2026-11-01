//! Transfer functions of the distributed (diffusion) elements.
//!
//! Each element is `Z = R · f(x)` for a dimensionless shape `f` of a reduced
//! frequency `x`; the shape and its derivative `f'(x)` live here so the
//! impedance ([`crate::ElementKind::impedance_at`]) and the analytic gradient
//! (`crate::derivative`) evaluate the same expression.
//!
//! | element | `f(x)` | `x` | limits |
//! |---|---|---|---|
//! | `Wo`, `Wog` | `coth(x) / x` | `(j ω τ)^φ` | `φ = ½` is `Wo`; `x → 0`: series `C = τ/R` |
//! | `Ws`, `Wsg` | `tanh(x) / x` | `(j ω τ)^φ` | `φ = ½` is `Ws`; `x → 0`: `R` |
//! | `Wsph` | `tanh(x) / (x − tanh(x))` | `(j ω τ)^½` | `x → 0`: `C = τ/(3R)` plus `R/5` |
//!
//! At `|x| ≫ 1` every shape tends to `1/x`: the semi-infinite Warburg (with
//! `φ = ½`) or its anomalous generalisation (a CPE of exponent `φ`).
//!
//! The generalised reflective element `Wog` is also the blocking
//! transmission line of de Levie with a CPE interface of exponent `2φ`
//! (Bisquert, 2000), so it covers porous electrodes without a separate
//! element.

use crate::math::complex_tanh;
use num_complex::Complex64;

const ONE: Complex64 = Complex64::new(1.0, 0.0);

/// Below this `|x|` the spherical shape switches to its Taylor expansion:
/// `x − tanh(x)` loses every significant digit to cancellation there.
const SPHERICAL_SERIES_BELOW: f64 = 1e-2;

/// `f(x) = coth(x)/x = 1/(x tanh x)` and `f'(x)` (reflective boundary).
pub fn reflective(x: Complex64) -> (Complex64, Complex64) {
    let tanh = complex_tanh(x);
    let sech2 = ONE - tanh * tanh;
    let denominator = x * tanh;
    // f'(x) = -(tanh x + x sech² x)/(x tanh x)².
    (
        1.0 / denominator,
        -(tanh + x * sech2) / (denominator * denominator),
    )
}

/// `g(x) = tanh(x)/x` and `g'(x)` (transmissive boundary).
pub fn transmissive(x: Complex64) -> (Complex64, Complex64) {
    let tanh = complex_tanh(x);
    let sech2 = ONE - tanh * tanh;
    // g'(x) = (x sech² x - tanh x)/x².
    (tanh / x, (x * sech2 - tanh) / (x * x))
}

/// `h(x) = tanh(x)/(x − tanh(x))` and `h'(x)` (bounded spherical diffusion,
/// Jacobsen & West 1995).
pub fn spherical(x: Complex64) -> (Complex64, Complex64) {
    let tanh = complex_tanh(x);
    let sech2 = ONE - tanh * tanh;
    // d = x - tanh x and d' = 1 - sech² x = tanh² x, or their Taylor series
    // (x³/3 - 2x⁵/15 + 17x⁷/315 and its derivative) near the origin.
    let (d, d_prime) = if x.norm() < SPHERICAL_SERIES_BELOW {
        let x2 = x * x;
        (
            x * x2 * (1.0 / 3.0 - x2 * (2.0 / 15.0) + x2 * x2 * (17.0 / 315.0)),
            x2 * (ONE - x2 * (2.0 / 3.0) + x2 * x2 * (17.0 / 45.0)),
        )
    } else {
        (x - tanh, tanh * tanh)
    };
    (tanh / d, (sech2 * d - tanh * d_prime) / (d * d))
}

/// The reduced frequency `x = (j ω τ)^φ` and its derivatives with respect to
/// `τ` and `φ`.
pub fn anomalous_argument(w: f64, tau: f64, phi: f64) -> (Complex64, Complex64, Complex64) {
    let base = Complex64::new(0.0, w * tau);
    let x = base.powf(phi);
    // dx/dτ = φ x / τ and dx/dφ = x ln(j ω τ).
    (x, x * (phi / tau), x * base.ln())
}
