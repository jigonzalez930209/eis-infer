//! Analytic derivatives of the circuit impedance.
//!
//! The optimizer builds the Jacobian of the residuals from the gradient of
//! the impedance. The forward-difference approximation costs one extra
//! circuit evaluation per parameter; the analytic gradient costs none: the
//! value and its derivatives travel together through the AST, so one
//! Levenberg-Marquardt iteration evaluates the objective twice instead of
//! `k + 2` times.
//!
//! The traversal is a forward-mode differentiation: every node carries the
//! value of its impedance and the vector of its partial derivatives with
//! respect to the parameters of its subtree. A series connection adds values
//! and derivatives; a parallel connection adds admittances and propagates
//! the chain rule.

use crate::circuit::{Circuit, ElementKind, Node};
use crate::diffusion::{anomalous_argument, reflective, spherical, transmissive};
use crate::math::complex_tanh;
use num_complex::Complex64;

/// The partial derivatives of an impedance with respect to its parameters,
/// in the depth-first order of the circuit.
pub type Gradient = Vec<Complex64>;

impl Circuit {
    /// The impedance at frequency `f` (Hz) and its partial derivatives with
    /// respect to the parameters.
    ///
    /// The derivative vector follows the depth-first parameter order of
    /// [`Circuit::elements`], the same order the values do.
    ///
    /// # Panics
    ///
    /// Panics if `p.len()` does not match [`Circuit::param_count`]; this is a
    /// programming error, not a data condition.
    pub fn impedance_with_gradient(&self, f: f64, p: &[f64]) -> (Complex64, Gradient) {
        assert_eq!(
            p.len(),
            self.param_count(),
            "wrong number of parameters for {}",
            self.code
        );
        let w = std::f64::consts::TAU * f;
        let mut cursor = 0;
        self.root.impedance_with_gradient(w, p, &mut cursor)
    }
}

impl Node {
    /// The impedance at `w` and its partial derivatives with respect to the
    /// subtree's parameters, consuming the values from `cursor`.
    pub(crate) fn impedance_with_gradient(
        &self,
        w: f64,
        p: &[f64],
        cursor: &mut usize,
    ) -> (Complex64, Gradient) {
        match self {
            Node::Element(element) => {
                let count = element.kind.param_count();
                let slice = &p[*cursor..*cursor + count];
                *cursor += count;
                element_gradient(element.kind, w, slice)
            }
            Node::Series(children) => {
                let mut value = Complex64::new(0.0, 0.0);
                let mut gradient = Vec::new();
                for child in children {
                    let (child_value, child_gradient) = child.impedance_with_gradient(w, p, cursor);
                    value += child_value;
                    gradient.extend(child_gradient);
                }
                (value, gradient)
            }
            Node::Parallel(children) => {
                // The admittance adds; the chain rule of `1/Z` turns the
                // branch derivatives into the admittance's.
                let mut admittance = Complex64::new(0.0, 0.0);
                let mut admittance_gradient = Gradient::new();
                for child in children {
                    let (child_value, child_gradient) = child.impedance_with_gradient(w, p, cursor);
                    let inverse = 1.0 / child_value;
                    admittance += inverse;
                    // d(1/Z) = -dZ / Z².
                    let factor = -inverse / child_value;
                    admittance_gradient.extend(child_gradient.iter().map(|value| value * factor));
                }
                let value = 1.0 / admittance;
                // d(1/Y) = -dY / Y².
                let factor = -value / admittance;
                let gradient = admittance_gradient
                    .iter()
                    .map(|entry| entry * factor)
                    .collect();
                (value, gradient)
            }
        }
    }
}

/// The impedance of one element and its partial derivatives with respect to
/// its own parameters.
///
/// The formulas are the closed forms of each element's transfer function;
/// the derivatives that use `p[0]` are written as `Z / p[0]` so they stay
/// exact for the elements whose impedance is proportional to their first
/// parameter.
///
/// A non-finite value yields a zero gradient: the optimizer must then treat
/// the coordinate as immobile instead of following a NaN.
fn element_gradient(kind: ElementKind, w: f64, p: &[f64]) -> (Complex64, Gradient) {
    let j = Complex64::new(0.0, 1.0);
    let value = kind.impedance_at(w, p);
    if !value.re.is_finite() || !value.im.is_finite() {
        return (value, vec![Complex64::new(0.0, 0.0); kind.param_count()]);
    }
    let gradient = match kind {
        ElementKind::R => vec![Complex64::new(1.0, 0.0)],
        ElementKind::C => vec![-value / p[0]],
        ElementKind::L => vec![j * w],
        ElementKind::Cpe => {
            // Z = 1 / (Q (j ω)^n): the exponent's logarithm enters the
            // derivative of the power.
            vec![-value / p[0], -value * (j * w).ln()]
        }
        ElementKind::W => vec![value / p[0]],
        ElementKind::Wo => {
            // Z = R / (x tanh x) with x = √(j ω τ).
            let x = (j * w * p[1]).sqrt();
            let tanh = complex_tanh(x);
            let sech2 = Complex64::new(1.0, 0.0) - tanh * tanh;
            let denominator = x * tanh;
            // f(x) = 1/(x tanh x), f'(x) = -(tanh x + x sech² x)/(x tanh x)².
            let f_prime = -(tanh + x * sech2) / (denominator * denominator);
            vec![value / p[0], p[0] * f_prime * (j * w) / (2.0 * x)]
        }
        ElementKind::Ws => {
            // Z = R tanh(x)/x with x = √(j ω τ).
            let x = (j * w * p[1]).sqrt();
            let tanh = complex_tanh(x);
            let sech2 = Complex64::new(1.0, 0.0) - tanh * tanh;
            // g(x) = tanh x / x, g'(x) = (x sech² x - tanh x)/x².
            let g_prime = (x * sech2 - tanh) / (x * x);
            vec![value / p[0], p[0] * g_prime * (j * w) / (2.0 * x)]
        }
        ElementKind::Gerischer => {
            // Z = R / √(1 + j ω τ).
            let q = 1.0 + j * w * p[1];
            vec![value / p[0], -value * (j * w) / (2.0 * q)]
        }
        ElementKind::WoGeneral | ElementKind::WsGeneral => {
            // Z = R f(x) with x = (j ω τ)^φ: the chain rule through x.
            let (x, dx_dtau, dx_dphi) = anomalous_argument(w, p[1], p[2]);
            let (_, f_prime) = if kind == ElementKind::WoGeneral {
                reflective(x)
            } else {
                transmissive(x)
            };
            vec![
                value / p[0],
                p[0] * f_prime * dx_dtau,
                p[0] * f_prime * dx_dphi,
            ]
        }
        ElementKind::GerischerFractal => {
            // Z = R q^(-α) with q = 1 + j ω τ.
            let q = 1.0 + j * w * p[1];
            vec![value / p[0], -value * p[2] * (j * w) / q, -value * q.ln()]
        }
        ElementKind::GerischerFinite => {
            // Z = R / D with D = s tanh(φ s) and s = √(1 + j ω τ).
            let s = (1.0 + j * w * p[1]).sqrt();
            let tanh = complex_tanh(p[2] * s);
            let sech2 = Complex64::new(1.0, 0.0) - tanh * tanh;
            let denominator = s * tanh;
            let d_ds = tanh + p[2] * s * sech2;
            let ds_dtau = (j * w) / (2.0 * s);
            vec![
                value / p[0],
                -value / denominator * d_ds * ds_dtau,
                -value / denominator * s * s * sech2,
            ]
        }
        ElementKind::WarburgSpherical => {
            // Z = R h(x) with x = √(j ω τ), dx/dτ = x / (2τ).
            let x = (j * w * p[1]).sqrt();
            let (_, h_prime) = spherical(x);
            vec![value / p[0], p[0] * h_prime * x / (2.0 * p[1])]
        }
    };
    (value, gradient)
}
