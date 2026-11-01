//! The in-band identifiable form of a circuit.
//!
//! A measurement only sees its band. A finite distributed element whose
//! corner `1/(2π τ)` lies more than [`LIMIT_DECADES`] above the band acts as
//! its low-frequency limit everywhere in it, and one whose corner lies that
//! far below acts as its high-frequency asymptote:
//!
//! | element | below its corner (`ωτ ≪ 1`) | above it (`ωτ ≫ 1`) |
//! |---|---|---|
//! | `Ws`, `Wsg`, `G`, `Gf`, `Gs` | `R` (`R`, or `R/tanh φ` for `Gs`) | `W` (`σ = R/√(2τ)`), or `CPE` (`Q = τ^φ/R`, `n = φ`) for `φ ≠ ½` |
//! | `Wo`, `Wog`, `Wsph` | `C` (`τ/R`, or `τ/(3R)` for `Wsph`) | as above |
//!
//! A CPE of exponent ½ is exactly a Warburg element (`σ = 1/(Q√2)`).
//!
//! The reduced circuit is the model the band can identify: two circuits with
//! the same in-band form cannot be told apart by any fit of this
//! measurement. A series resistor produced by a reduction merges into the
//! series resistance, so the form has no redundant parameter.

use crate::circuit::{Circuit, ElementKind};
use crate::edit::{edit_leaf, fresh_element, merge_series_resistors, rebuild, values_by_name};

/// Decades between a finite element's corner and the band edge beyond which
/// the element is replaced by its limit.
pub const LIMIT_DECADES: f64 = 1.0;

/// A CPE exponent this close to ½ is a Warburg element.
pub const HALF_ORDER_TOLERANCE: f64 = 1e-6;

/// The measured band, in Hz.
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct Band {
    pub low_hz: f64,
    pub high_hz: f64,
}

/// The in-band identifiable form of `circuit` at `values` over `band`, with
/// the matching values. The form is `circuit` itself when no element is at
/// a limit. `None` when the values do not match the circuit or the band is
/// not a positive interval.
pub fn in_band_form(circuit: &Circuit, values: &[f64], band: Band) -> Option<(Circuit, Vec<f64>)> {
    if !(band.low_hz > 0.0 && band.high_hz >= band.low_hz) {
        return None;
    }
    let mut named = values_by_name(circuit, values)?;
    let mut root = circuit.root.clone();
    let mut current = circuit.clone();
    let elements = circuit.elements().into_iter().cloned().collect::<Vec<_>>();
    // A reduction replaces one leaf by one leaf, so the depth-first index of
    // every element is stable across the loop.
    for (index, element) in elements.iter().enumerate() {
        let own = named.get(&element.name)?.clone();
        let Some((kind, reduced)) = limit(element.kind, &own, band) else {
            continue;
        };
        let leaf = fresh_element(kind, &current);
        let crate::circuit::Node::Element(new_element) = &leaf else {
            unreachable!("fresh_element returns a leaf");
        };
        named.insert(new_element.name.clone(), reduced);
        root = edit_leaf(&root, index, Some(&leaf))?;
        current = rebuild(root.clone(), &named)?.0;
    }
    let root = merge_series_resistors(root, &mut named);
    rebuild(root, &named)
}

/// The limit of one element over `band`: its replacement kind and values.
fn limit(kind: ElementKind, own: &[f64], band: Band) -> Option<(ElementKind, Vec<f64>)> {
    if kind == ElementKind::Cpe {
        return ((own[1] - 0.5).abs() < HALF_ORDER_TOLERANCE).then(|| {
            (
                ElementKind::W,
                vec![1.0 / (own[0] * std::f64::consts::SQRT_2)],
            )
        });
    }
    if !kind.is_diffusion() || kind == ElementKind::W {
        return None;
    }
    let (r, tau) = (own[0], own[1]);
    let corner = 1.0 / (std::f64::consts::TAU * tau);
    let margin = 10f64.powf(LIMIT_DECADES);
    if corner > band.high_hz * margin {
        return Some(match kind {
            ElementKind::Wo | ElementKind::WoGeneral => (ElementKind::C, vec![tau / r]),
            ElementKind::WarburgSpherical => (ElementKind::C, vec![tau / (3.0 * r)]),
            ElementKind::GerischerFinite => (ElementKind::R, vec![r / own[2].tanh()]),
            _ => (ElementKind::R, vec![r]),
        });
    }
    if corner * margin < band.low_hz {
        let phi = match kind {
            ElementKind::WoGeneral | ElementKind::WsGeneral | ElementKind::GerischerFractal => {
                own[2]
            }
            _ => 0.5,
        };
        return Some(if (phi - 0.5).abs() < HALF_ORDER_TOLERANCE {
            (ElementKind::W, vec![r / (2.0 * tau).sqrt()])
        } else {
            (ElementKind::Cpe, vec![tau.powf(phi) / r, phi])
        });
    }
    None
}
