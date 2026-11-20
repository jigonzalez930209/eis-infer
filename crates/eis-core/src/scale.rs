//! Data-derived impedance scales used to seed and bound circuit parameters.

use crate::circuit::{Circuit, ElementKind, Node};
use crate::spectrum::Spectrum;

/// Characteristic scales of a spectrum (ohms, seconds, siemens·√s, henries).
#[derive(Clone, Copy, Debug, PartialEq)]
pub struct DataScale {
    /// High-frequency real intercept (ohms).
    pub r0: f64,
    /// Minimum high-frequency real value (ohms).
    pub r0_min: f64,
    /// Polarization resistance (ohms).
    pub r_pol: f64,
    /// Fastest time constant from `f_max` (seconds).
    pub tau_min: f64,
    /// Slowest time constant from `f_min` (seconds).
    pub tau_max: f64,
    /// Warburg coefficient scale (ohm · √(rad/s)).
    pub sigma: f64,
    /// Low-frequency imaginary magnitude `|Z''(f_min)|` (ohms): the scale of
    /// the blocking capacitor (or CPE) of a spectrum.
    pub lf_imag: f64,
    /// High-frequency inductance scale (henries).
    pub inductance: f64,
}

impl DataScale {
    /// Builds the scales from a sorted copy of the spectrum.
    ///
    /// Frequencies in Hz; impedances in ohms. Requires at least two points
    /// (the caller typically already validated a [`Spectrum`]).
    pub fn from_spectrum(spectrum: &Spectrum) -> Self {
        let mut points = spectrum.points.clone();
        points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
        let n = points.len();
        let top = (n / 10).max(1);
        let mut high_real = points[n - top..]
            .iter()
            .map(|point| point.z_re)
            .collect::<Vec<_>>();
        high_real.sort_by(f64::total_cmp);
        let r0 = high_real[high_real.len() / 2].max(1e-12);
        let r0_min = high_real[0].max(1e-12);
        let r_total = points.iter().map(|point| point.z_re).fold(0.0, f64::max);
        let r_pol = (r_total - r0).max(0.1 * r0);
        let f_min = points[0].frequency_hz;
        let f_max = points[n - 1].frequency_hz;
        let tau_min = 1.0 / (std::f64::consts::TAU * f_max);
        let tau_max = 1.0 / (std::f64::consts::TAU * f_min);
        let w_min = std::f64::consts::TAU * f_min;
        let sigma = (points[0].z().norm() * w_min.sqrt()).max(1e-12);
        // Blocking-capacitor scale: the lowest-frequency imaginary part is
        // dominated by the series capacitive element of the circuit (a `C`
        // or a `CPE`), which the DRT cannot resolve when its arc sits at or
        // below the measured band.
        let lf_imag = points[0].z_im.abs().max(1e-12);
        let inductance = {
            let last = points[n - 1];
            let prev = points[n.saturating_sub(2)];
            let w_last = std::f64::consts::TAU * last.frequency_hz;
            let w_prev = std::f64::consts::TAU * prev.frequency_hz;
            let slope = (last.z_im - prev.z_im) / (w_last - w_prev).max(f64::MIN_POSITIVE);
            let level = last.z_im.max(0.0) / w_last.max(f64::MIN_POSITIVE);
            if slope > 0.0 {
                slope.max(level).max(1e-12)
            } else {
                1e-9
            }
        };
        Self {
            r0,
            r0_min,
            r_pol,
            tau_min,
            tau_max,
            sigma,
            lf_imag,
            inductance,
        }
    }

    /// Geometric-mean seed in depth-first parameter order (no DRT peaks).
    ///
    /// Bulk resistances share `r_pol`; CPE exponents seed at `0.7`.
    pub fn seed_parameters(&self, circuit: &Circuit) -> Vec<f64> {
        self.parameter_ranges(circuit, &[])
            .into_iter()
            .map(|(lo, hi)| (lo * hi).sqrt())
            .collect()
    }

    /// Parameter ranges from the data scales and optional DRT peak triples
    /// `(tau_s, contribution_ohms)` sorted by increasing tau.
    ///
    /// A circuit can have **more blocks than the DRT resolved** — the arcs
    /// of a real cell overlap and the DRT reports nothing on a third of the
    /// corpus (see the `drt_survey` example of `eis-pipeline`). The blocks
    /// without a peak would otherwise fall back to the
    /// *blocking-capacitor* estimate, whose scale has nothing to do with a
    /// relaxation block: the fit then runs to the bounds and does not
    /// converge, and the candidate is discarded before the ranking sees it.
    /// An unresolved block therefore gets a **block seed**: the
    /// polarization resistance shared by the circuit's blocks and a time
    /// constant spread geometrically between the last resolved peak and the
    /// slowest measured one.
    pub fn parameter_ranges(&self, circuit: &Circuit, peaks: &[(f64, f64)]) -> Vec<(f64, f64)> {
        let mut ranges = Vec::new();
        let mut block = 0usize;
        let series_lead = has_leading_series_resistance(circuit);
        let spine = series_spine(circuit);
        // The relaxation blocks of the circuit: the resistors that are not
        // on the series spine and not the leading series resistance.
        let blocks = arc_blocks(circuit, &spine, series_lead);
        for (index, element) in circuit.elements().iter().enumerate() {
            let block_index = if element.kind == ElementKind::R && !(index == 0 && series_lead) {
                block
            } else {
                block.saturating_sub(1)
            };
            let resolved = peaks.get(block_index).copied();
            let peak = resolved.or_else(|| self.unresolved_block(block_index, peaks, blocks));
            let contribution = peak
                .map(|peak| peak.1)
                .unwrap_or(self.r_pol / 2.0)
                .max(1e-12);
            // Blocking-capacitor estimates from the measured low-frequency
            // imaginary part: `C = 1/(ω_min·|Z''|)` and `q = 1/(ω_min^n·|Z''|)`
            // with the seed exponent `n = 0.7`. They replace the mid-band
            // fallback when the element is capacitive but no DRT peak matches
            // its block (the DRT cannot resolve an arc at or below the band):
            // the coating `...-CPE3` (q = 1e-4) sat 6 decades outside the
            // fallback box (docs/DATA.md).
            let omega_min = 1.0 / self.tau_max.max(f64::MIN_POSITIVE);
            let lf_capacitance = 1.0 / (self.lf_imag * omega_min);
            let lf_cpe_q = 1.0 / (self.lf_imag * omega_min.powf(0.7));
            match element.kind {
                ElementKind::R if index == 0 && series_lead => {
                    ranges.push((self.r0_min * 0.01, self.r0 * 10.0));
                }
                ElementKind::R => {
                    // Spine resistors are series elements (ohms near the
                    // high-frequency intercept); resistors inside a parallel
                    // block are the arc resistors (near `r_pol`). The old
                    // arc-only range excluded small series resistors that do
                    // not lead the circuit (`p(CPE1,CPE2-R0)-R1`).
                    if spine.get(index).copied().unwrap_or(false) {
                        ranges.push((self.r0_min * 0.01, self.r0 * 10.0));
                    } else {
                        // The lower bound is the smaller of "half a percent
                        // of the DRT contribution" and the instrument's
                        // resolution: a block may be *negligible*, and the
                        // published circuits of a real cell carry blocks of
                        // a few milliohms next to one dominant arc (the
                        // AutoECM parameters of the BatteryDEV
                        // `RCPE-RCPE-RCPE` family: 0.015 Ω, 9.95 Ω, 0.013
                        // Ω) while the DRT's contribution on those spectra
                        // is a capacitive-tail artefact (223 Ω for a 10 Ω
                        // block). A box that forbids the collapse settles on
                        // a distinguishable solution instead.
                        let lower = (contribution * 0.005).min(self.r0_min * 0.01);
                        ranges.push((lower, contribution * 200.0));
                    }
                    block += 1;
                }
                ElementKind::C => {
                    // A series `C` (spine) is the blocking capacitor of the
                    // spectrum; an arc `C` uses its DRT block.
                    let capacitance = match peak {
                        Some((tau, contribution))
                            if !spine.get(index).copied().unwrap_or(false) =>
                        {
                            tau / contribution
                        }
                        _ => lf_capacitance,
                    };
                    ranges.push((capacitance / 1e4, capacitance * 1e4));
                }
                ElementKind::Cpe => {
                    let q = match peak {
                        Some((tau, contribution))
                            if !spine.get(index).copied().unwrap_or(false) =>
                        {
                            tau.powf(0.8) / contribution
                        }
                        _ => lf_cpe_q,
                    };
                    ranges.push((q / 1e6, q * 1e6));
                    ranges.push((0.4, 1.0));
                }
                ElementKind::L => {
                    ranges.push((self.inductance / 1e4, self.inductance * 1e4));
                }
                ElementKind::InductorAnomalous => {
                    // L (j ω)^n matches an ideal inductance at the top of the
                    // band when L = L_ideal ω_max^(1 - n): the box spans
                    // n down to ½.
                    let omega_max = 1.0 / self.tau_min.max(f64::MIN_POSITIVE);
                    ranges.push((
                        self.inductance / 1e4,
                        self.inductance * 1e4 * omega_max.sqrt(),
                    ));
                    ranges.push((0.5, 1.0));
                }
                ElementKind::W => {
                    ranges.push((self.sigma / 1e4, self.sigma * 1e4));
                }
                ElementKind::Wo
                | ElementKind::Ws
                | ElementKind::Gerischer
                | ElementKind::WarburgSpherical => {
                    ranges.push((self.r_pol * 0.001, self.r_pol * 100.0));
                    ranges.push((self.tau_min / 1e4, self.tau_max * 1e4));
                }
                ElementKind::WoGeneral
                | ElementKind::WsGeneral
                | ElementKind::GerischerFractal
                | ElementKind::GerischerFinite => {
                    ranges.push((self.r_pol * 0.001, self.r_pol * 100.0));
                    ranges.push((self.tau_min / 1e4, self.tau_max * 1e4));
                    ranges.push(match element.kind {
                        // Anomalous diffusion exponent: sub-diffusive
                        // (a CPE interface, φ = n/2) up to mildly
                        // super-diffusive; beyond ~0.75 the shape develops
                        // the resonances of tan(ωτ).
                        ElementKind::WoGeneral | ElementKind::WsGeneral => (0.2, 0.75),
                        // A broad Gerischer up to just below the parallel RC
                        // (α = 1 is exactly `p(R, C)`, which the library
                        // already carries; the box keeps the two apart).
                        ElementKind::GerischerFractal => (0.2, 0.95),
                        // Dimensionless length: short (RC-like) to
                        // semi-infinite (tanh ≈ 1 beyond ~3).
                        _ => (0.05, 5.0),
                    });
                }
            }
        }
        ranges
            .into_iter()
            .map(|(lo, hi)| {
                let lo = lo.max(f64::MIN_POSITIVE);
                let hi = hi.max(lo * 1.01);
                (lo, hi)
            })
            .collect()
    }

    /// The seed of a relaxation block the DRT did not resolve.
    ///
    /// `block_index` is the block's position in the circuit, `peaks` the DRT
    /// peaks (sorted by increasing time constant) and `blocks` the number of
    /// relaxation blocks of the circuit. The contribution is the
    /// polarization resistance shared by the blocks, and the time constant
    /// is spread geometrically between the last resolved peak (or the
    /// fastest measured one) and the slowest measured one.
    ///
    /// Returns `None` when the block has a peak, when the circuit has no
    /// unresolved block, or when the index does not belong to an arc block.
    fn unresolved_block(
        &self,
        block_index: usize,
        peaks: &[(f64, f64)],
        blocks: usize,
    ) -> Option<(f64, f64)> {
        let resolved = peaks.len();
        if blocks <= resolved || block_index < resolved {
            return None;
        }
        let unresolved = blocks - resolved;
        let position = block_index - resolved;
        if position >= unresolved {
            return None;
        }
        let last_tau = peaks
            .last()
            .map(|peak| peak.0)
            .unwrap_or(self.tau_min)
            .max(self.tau_min);
        let span = (self.tau_max / last_tau).max(1.0);
        let fraction = (position + 1) as f64 / (unresolved + 1) as f64;
        let tau = last_tau * span.powf(fraction);
        let contribution = self.r_pol / blocks as f64;
        Some((tau, contribution))
    }
}

/// The relaxation blocks of a circuit: the resistors that are not on the
/// series spine (they are the arc resistors, one per relaxation).
fn arc_blocks(circuit: &Circuit, spine: &[bool], series_lead: bool) -> usize {
    circuit
        .elements()
        .iter()
        .enumerate()
        .filter(|(index, element)| {
            element.kind == ElementKind::R
                && !(*index == 0 && series_lead)
                && !spine.get(*index).copied().unwrap_or(false)
        })
        .count()
}

/// True when the circuit starts with a series resistance (root `R` or series
/// whose first child is an `R` leaf).
pub fn has_leading_series_resistance(circuit: &Circuit) -> bool {
    match &circuit.root {
        Node::Element(element) => element.kind == ElementKind::R,
        Node::Series(children) => matches!(
            children.first(),
            Some(Node::Element(element)) if element.kind == ElementKind::R
        ),
        _ => false,
    }
}

/// Per-element flag in depth-first order: true when the element sits on the
/// series spine of the root (a path from the root through series nodes
/// only). Spine elements are the series resistors and inductances; elements
/// inside a parallel block are the arc elements, so the range heuristic can
/// tell a small series resistor (ohms, near the high-frequency intercept)
/// from a large arc resistor (near the polarization resistance) even when
/// the series resistor is not the first element (e.g. the passivating
/// `p(CPE1,CPE2-R0)-R1`, `docs/DATA.md`).
pub fn series_spine(circuit: &Circuit) -> Vec<bool> {
    fn walk(node: &Node, on_spine: bool, flags: &mut Vec<bool>) {
        match node {
            Node::Element(_) => flags.push(on_spine),
            Node::Series(children) => {
                for child in children {
                    walk(child, on_spine, flags);
                }
            }
            Node::Parallel(children) => {
                for child in children {
                    walk(child, false, flags);
                }
            }
        }
    }
    let mut flags = Vec::new();
    walk(&circuit.root, true, &mut flags);
    flags
}

/// Circuit obtained by dropping a leading series `R`, when the root is a
/// series with at least two children.
pub fn strip_leading_series_resistance(circuit: &Circuit) -> Option<Circuit> {
    let Node::Series(children) = &circuit.root else {
        return None;
    };
    if children.len() < 2 {
        return None;
    }
    let Node::Element(element) = &children[0] else {
        return None;
    };
    if element.kind != ElementKind::R {
        return None;
    }
    let rest = children[1..].to_vec();
    let root = if rest.len() == 1 {
        rest.into_iter().next()?
    } else {
        Node::Series(rest)
    };
    Some(Circuit {
        code: root.to_string(),
        root,
    })
}
