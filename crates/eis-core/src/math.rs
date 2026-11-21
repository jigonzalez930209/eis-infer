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
    if w > 0.0 && w.is_finite() {
        // The phase `nπ/2` is the same at every frequency of a fit: its
        // cosine and sine come from a small per-thread cache keyed by `n`.
        // `from_polar` is `r·cos θ + j·r·sin θ`, so the result is unchanged.
        let (cos, sin) = quarter_turn_cos_sin(n);
        let modulus = w.powf(n);
        return Complex64::new(modulus * cos, modulus * sin);
    }
    let (r, theta) = imaginary_polar(w);
    Complex64::from_polar(r.powf(n), theta * n)
}

/// `(cos(nπ/2), sin(nπ/2))`, memoised for the last few exponents of the
/// thread.
fn quarter_turn_cos_sin(n: f64) -> (f64, f64) {
    use std::cell::Cell;
    const SLOTS: usize = 4;
    thread_local! {
        static CACHE: Cell<[(u64, f64, f64); SLOTS]> =
            const { Cell::new([(0, 1.0, 0.0); SLOTS]) }; // n = +0: cos 0, sin 0
        static NEXT: Cell<usize> = const { Cell::new(0) };
    }
    let key = n.to_bits();
    CACHE.with(|cache| {
        let mut slots = cache.get();
        if let Some(&(_, cos, sin)) = slots.iter().find(|slot| slot.0 == key) {
            return (cos, sin);
        }
        let theta = std::f64::consts::FRAC_PI_2 * n;
        let value = (theta.cos(), theta.sin());
        NEXT.with(|next| {
            let index = next.get();
            slots[index] = (key, value.0, value.1);
            next.set((index + 1) % SLOTS);
        });
        cache.set(slots);
        value
    })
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
