//! The element kinds of the circuit DSL: tokens, parameter counts and
//! transfer functions.

use crate::diffusion::{anomalous_argument, reflective, spherical, transmissive};
use crate::math::{complex_tanh, imaginary_powf};
use num_complex::Complex64;
use serde::{Deserialize, Serialize};

/// Supported equivalent-circuit elements.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub enum ElementKind {
    /// Ideal resistance: `Z = R`.
    R,
    /// Ideal capacitance: `Z = 1 / (j ω C)`.
    C,
    /// Ideal inductance: `Z = j ω L`.
    L,
    /// Non-ideal (constant-phase) inductance: `Z = L (j ω)^n`, `n ≤ 1`. The
    /// inductive counterpart of the CPE: cable and current-collector
    /// inductance with skin and proximity effects, whose resistance rises
    /// with frequency. `n = 1` is `L`. Token `La`; parameters `L`, `n`.
    InductorAnomalous,
    /// Constant phase element: `Z = 1 / (Q (j ω)^n)`.
    Cpe,
    /// Semi-infinite Warburg: `Z = (1 - j) σ / √ω`.
    W,
    /// Finite-length Warburg, open circuit: `Z = R coth(√(j ω τ)) / √(j ω τ)`.
    Wo,
    /// Finite-length Warburg, short circuit: `Z = R tanh(√(j ω τ)) / √(j ω τ)`.
    Ws,
    /// Gerischer element (diffusion with reaction): `Z = R / √(1 + j ω τ)`.
    Gerischer,
    /// Generalised (anomalous) finite-length Warburg, reflective boundary:
    /// `Z = R coth(x) / x` with `x = (j ω τ)^φ`. `φ = ½` is `Wo`; it is also
    /// the blocking transmission line with a CPE interface of exponent `2φ`.
    /// Token `Wog`; parameters `R`, `τ`, `φ`.
    WoGeneral,
    /// Generalised (anomalous) finite-length Warburg, transmissive boundary:
    /// `Z = R tanh(x) / x` with `x = (j ω τ)^φ`. `φ = ½` is `Ws`.
    /// Token `Wsg`; parameters `R`, `τ`, `φ`.
    WsGeneral,
    /// Fractal (Cole-Davidson-type) Gerischer: `Z = R / (1 + j ω τ)^α`.
    /// `α = ½` is `G` and `α = 1` is a parallel RC. Token `Gf`; parameters
    /// `R`, `τ`, `α`.
    GerischerFractal,
    /// Finite-length Gerischer (a transmission line with a reacting
    /// interface and a reflective end):
    /// `Z = R / (√(1 + j ω τ) · tanh(φ √(1 + j ω τ)))`. `φ → ∞` is `G`.
    /// Token `Gs`; parameters `R`, `τ`, `φ`.
    GerischerFinite,
    /// Bounded spherical diffusion (Jacobsen & West):
    /// `Z = R tanh(x) / (x − tanh(x))` with `x = √(j ω τ)`; at low frequency a
    /// capacitance `τ/(3R)` in series with `R/5`. Token `Wsph`; parameters
    /// `R`, `τ`.
    WarburgSpherical,
}

/// Element kinds with their DSL tokens, in the order the parser tries them.
const TOKENS: [(&str, ElementKind); 14] = [
    ("R", ElementKind::R),
    ("C", ElementKind::C),
    ("L", ElementKind::L),
    ("La", ElementKind::InductorAnomalous),
    ("CPE", ElementKind::Cpe),
    ("W", ElementKind::W),
    ("Wo", ElementKind::Wo),
    ("Ws", ElementKind::Ws),
    ("G", ElementKind::Gerischer),
    ("Wog", ElementKind::WoGeneral),
    ("Wsg", ElementKind::WsGeneral),
    ("Gf", ElementKind::GerischerFractal),
    ("Gs", ElementKind::GerischerFinite),
    ("Wsph", ElementKind::WarburgSpherical),
];

impl ElementKind {
    /// Number of free parameters (CPE, Wo, Ws, G and Wsph consume two; the
    /// generalised diffusion elements consume three).
    pub fn param_count(self) -> usize {
        match self {
            ElementKind::Cpe
            | ElementKind::InductorAnomalous
            | ElementKind::Wo
            | ElementKind::Ws
            | ElementKind::Gerischer
            | ElementKind::WarburgSpherical => 2,
            ElementKind::WoGeneral
            | ElementKind::WsGeneral
            | ElementKind::GerischerFractal
            | ElementKind::GerischerFinite => 3,
            ElementKind::R | ElementKind::C | ElementKind::L | ElementKind::W => 1,
        }
    }

    /// The DSL token of the kind (`CPE`, `Wo`, `Gf`, ...).
    pub fn token(self) -> &'static str {
        TOKENS
            .iter()
            .find(|(_, kind)| *kind == self)
            .map_or("?", |(token, _)| token)
    }

    /// True for the distributed (diffusion) elements: every Warburg and
    /// Gerischer variant and bounded spherical diffusion.
    pub fn is_diffusion(self) -> bool {
        !matches!(
            self,
            ElementKind::R
                | ElementKind::C
                | ElementKind::L
                | ElementKind::InductorAnomalous
                | ElementKind::Cpe
        )
    }

    /// True for the generalised distributed elements of the extended set
    /// (`Wog`, `Wsg`, `Gf`, `Gs`, `Wsph`). The default engine works with the
    /// classical set (`W`, `Wo`, `Ws`, `G`); the extended one is opt-in.
    pub fn is_extended(self) -> bool {
        matches!(
            self,
            ElementKind::WoGeneral
                | ElementKind::WsGeneral
                | ElementKind::GerischerFractal
                | ElementKind::GerischerFinite
                | ElementKind::WarburgSpherical
        )
    }

    /// The names of the element's parameters, as suffixes of the element name
    /// (`""` for a one-parameter element, `Q`/`n` for a CPE, ...).
    pub fn parameter_suffixes(self) -> &'static [&'static str] {
        match self {
            ElementKind::R | ElementKind::C | ElementKind::L | ElementKind::W => &[""],
            ElementKind::Cpe => &["Q", "n"],
            ElementKind::InductorAnomalous => &["L", "n"],
            ElementKind::Wo
            | ElementKind::Ws
            | ElementKind::Gerischer
            | ElementKind::WarburgSpherical => &["R", "tau"],
            ElementKind::WoGeneral | ElementKind::WsGeneral | ElementKind::GerischerFinite => {
                &["R", "tau", "phi"]
            }
            ElementKind::GerischerFractal => &["R", "tau", "alpha"],
        }
    }

    pub(crate) fn from_token(token: &str) -> Option<Self> {
        TOKENS
            .iter()
            .find(|(candidate, _)| *candidate == token)
            .map(|(_, kind)| *kind)
    }

    /// Impedance at angular frequency `w` (rad/s).
    ///
    /// `p` must contain at least `param_count()` consecutive values. Its
    /// length is not validated here; the caller upholds the invariant.
    pub fn impedance_at(self, w: f64, p: &[f64]) -> Complex64 {
        let j = Complex64::new(0.0, 1.0);
        match self {
            ElementKind::R => Complex64::new(p[0], 0.0),
            ElementKind::C => 1.0 / (j * w * p[0]),
            ElementKind::L => j * w * p[0],
            ElementKind::Cpe => 1.0 / (p[0] * imaginary_powf(w, p[1])),
            ElementKind::InductorAnomalous => p[0] * imaginary_powf(w, p[1]),
            ElementKind::W => Complex64::new(1.0, -1.0) * p[0] / w.sqrt(),
            ElementKind::Wo => {
                let x = (j * w * p[1]).sqrt();
                p[0] / (x * complex_tanh(x))
            }
            ElementKind::Ws => {
                let x = (j * w * p[1]).sqrt();
                p[0] * complex_tanh(x) / x
            }
            ElementKind::Gerischer => p[0] / (1.0 + j * w * p[1]).sqrt(),
            ElementKind::WoGeneral => p[0] * reflective(anomalous_argument(w, p[1], p[2]).0).0,
            ElementKind::WsGeneral => p[0] * transmissive(anomalous_argument(w, p[1], p[2]).0).0,
            ElementKind::GerischerFractal => p[0] / (1.0 + j * w * p[1]).powf(p[2]),
            ElementKind::GerischerFinite => {
                let s = (1.0 + j * w * p[1]).sqrt();
                p[0] / (s * complex_tanh(p[2] * s))
            }
            ElementKind::WarburgSpherical => p[0] * spherical((j * w * p[1]).sqrt()).0,
        }
    }
}
