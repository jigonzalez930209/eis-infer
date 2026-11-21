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

/// The polar form `(ω, π/2)` of `jω`, with the same values that
/// `(j * w).to_polar()` returns, without `hypot` and `atan2`:
/// for a finite `ω > 0` both are exact (`hypot(0, ω) = ω`, and `atan2(ω, 0)`
/// is π/2 rounded). Other `ω` take the general path.
#[inline]
fn imaginary_polar(w: f64) -> (f64, f64) {
    if w > 0.0 && w.is_finite() {
        (w, std::f64::consts::FRAC_PI_2)
    } else {
        (Complex64::new(0.0, 1.0) * w).to_polar()
    }
}

/// `(jω)^n`, bit-identical to `(j * w).powf(n)`: the CPE and
/// the constant-phase inductor evaluate it at every point of every fit.
#[inline]
pub fn imaginary_powf(w: f64, n: f64) -> Complex64 {
    if n == 0.0 {
        return Complex64::new(1.0, 0.0);
    }
    let (r, theta) = imaginary_polar(w);
    Complex64::from_polar(r.powf(n), theta * n)
}

/// `ln(jω)`, bit-identical to `(j * w).ln()`.
#[inline]
pub fn imaginary_ln(w: f64) -> Complex64 {
    let (r, theta) = imaginary_polar(w);
    Complex64::new(r.ln(), theta)
}

#[cfg(test)]
mod imaginary_tests {
    use super::{imaginary_ln, imaginary_powf};
    use num_complex::Complex64;

    fn same(a: Complex64, b: Complex64) -> bool {
        a.re.to_bits() == b.re.to_bits() && a.im.to_bits() == b.im.to_bits()
            || (a.re.is_nan() && b.re.is_nan())
    }

    #[test]
    fn the_shortcuts_match_the_general_complex_functions_bit_for_bit() {
        let exponents = [0.0, 0.3, 0.5, 0.618, 0.75, 0.9, 0.999, 1.0, -0.5, -1.0, 1.7];
        let mut w = 1e-7;
        while w < 1e10 {
            for n in exponents {
                let general = Complex64::new(0.0, 1.0) * w;
                assert!(
                    same(imaginary_powf(w, n), general.powf(n)),
                    "powf w={w} n={n}"
                );
            }
            let general = Complex64::new(0.0, 1.0) * w;
            assert!(same(imaginary_ln(w), general.ln()), "ln w={w}");
            w *= 1.000_37;
        }
        for w in [0.0, -1.0, f64::INFINITY, f64::NAN] {
            let general = Complex64::new(0.0, 1.0) * w;
            assert!(
                same(imaginary_powf(w, 0.8), general.powf(0.8)),
                "powf edge w={w}"
            );
            assert!(same(imaginary_ln(w), general.ln()), "ln edge w={w}");
        }
    }
}
