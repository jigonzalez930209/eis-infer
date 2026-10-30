//! Decomposition of the DRT's distribution into relaxation blocks.
//!
//! The engine reads the DRT's **peak count** as the number of relaxation
//! blocks of the circuit. That count is a poor evidence: the arcs of a real
//! cell overlap, the density then has no resolved maximum, and the engine
//! proposes the wrong number of blocks on a quarter to a third of the corpus
//!.
//!
//! The *distribution* carries more than its modes: the mass of the density
//! is the resistance of the relaxation processes, and a broad density is the
//! trace of several of them. This module splits the density into blocks:
//!
//! - the mass of a cell is `max(γ, 0) · Δln τ` — the negative part of the
//!   solution is non-causal and carries no relaxation process;
//! - a boundary between two cells is a **waist** when a local maximum lies
//!   on each side of it; the deepest waist inside a segment is its best
//!   separatrix;
//! - the split recurses, and a segment whose mass falls below `min_share`
//!   of the total is not split again: a block below that share is
//!   negligible for the circuit.
//!
//! The decomposition is a pure function of the report: it introduces no
//! randomness and no fitted parameter beyond the share threshold.

use super::DrtReport;
use serde::{Deserialize, Serialize};

/// Default share of the total mass below which a block is negligible.
///
/// A block carrying less than 5 % of the polarization resistance cannot be
/// told apart from the noise floor of the measurement, so it does not
/// deserve its own relaxation time constant.
pub const DEFAULT_MIN_SHARE: f64 = 0.05;

/// A relaxation block extracted from the distribution.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct DrtBlock {
    /// Resistance of the block (Ω): the mass of the density it carries.
    pub resistance_ohm: f64,
    /// Centroid of the mass in the time constant (s).
    pub tau_s: f64,
    /// Share of the total mass of the distribution (in `[0, 1]`).
    pub share: f64,
}

/// Decomposes the distribution of a DRT report into relaxation blocks.
///
/// The blocks are ordered by increasing time constant. A distribution with
/// no resolvable structure yields a single block that carries the whole
/// mass: the decomposition reports what the density shows, not what the
/// circuit might be.
///
/// # Arguments
///
/// - `report`: the DRT result; its density and its time-constant axis.
/// - `min_share`: the smallest share of the total mass a block may carry
///   (in `(0, 1]`). A segment below it is not split.
pub fn decompose(report: &DrtReport, min_share: f64) -> Vec<DrtBlock> {
    let min_share = min_share.clamp(f64::MIN_POSITIVE, 1.0);
    let n = report.gamma.len().min(report.tau_s.len());
    if n == 0 {
        return Vec::new();
    }
    // The grid is logarithmic, but the decomposition reads the axis as it
    // is: the cell width is the distance between two consecutive points.
    let x: Vec<f64> = report.tau_s.iter().take(n).map(|tau| tau.ln()).collect();
    let dx: Vec<f64> = (0..n)
        .map(|k| {
            if k + 1 < n {
                x[k + 1] - x[k]
            } else {
                x[k] - x[k - 1]
            }
        })
        .collect();
    let g: Vec<f64> = report.gamma.iter().take(n).map(|v| v.max(0.0)).collect();
    let mass: Vec<f64> = (0..n).map(|k| g[k] * dx[k]).collect();
    let total: f64 = mass.iter().sum();
    if total <= 0.0 {
        return Vec::new();
    }
    let min_mass = min_share * total;
    let mut leaves = Vec::new();
    split(&g, &mass, 0, n - 1, min_mass, &mut leaves);
    leaves
        .into_iter()
        .map(|(first, last)| {
            let area: f64 = mass[first..=last].iter().sum();
            let centroid: f64 = if area > 0.0 {
                mass[first..=last]
                    .iter()
                    .zip(&x[first..=last])
                    .map(|(m, xi)| m * xi)
                    .sum::<f64>()
                    / area
            } else {
                x[first]
            };
            DrtBlock {
                resistance_ohm: area,
                tau_s: centroid.exp(),
                share: area / total,
            }
        })
        .collect()
}

/// Splits the segment `first..=last` at its deepest waist, recursively.
///
/// A segment that carries less than `min_mass`, or that has no waist (no
/// local maximum on one of its sides), is a leaf.
fn split(
    g: &[f64],
    mass: &[f64],
    first: usize,
    last: usize,
    min_mass: f64,
    leaves: &mut Vec<(usize, usize)>,
) {
    if last <= first {
        leaves.push((first, last));
        return;
    }
    let Some(boundary) = deepest_waist(g, mass, first, last, min_mass) else {
        leaves.push((first, last));
        return;
    };
    split(g, mass, first, boundary, min_mass, leaves);
    split(g, mass, boundary + 1, last, min_mass, leaves);
}

/// The boundary with the deepest waist inside the segment, if any.
///
/// The boundary `b` lies between the cells `b` and `b + 1`. It qualifies
/// when a local maximum lies on each side of it and both sides carry at
/// least `min_mass`.
fn deepest_waist(
    g: &[f64],
    mass: &[f64],
    first: usize,
    last: usize,
    min_mass: f64,
) -> Option<usize> {
    let mut best: Option<(usize, f64)> = None;
    for b in first..last {
        let left_mass: f64 = mass[first..=b].iter().sum();
        let right_mass: f64 = mass[b + 1..=last].iter().sum();
        if left_mass < min_mass || right_mass < min_mass {
            continue;
        }
        // The boundary must be a waist: the density dips at it. Without
        // this test the deepest admissible boundary lands on the shoulder
        // of the first bump instead of in the valley between two bumps,
        // and the decomposition returns nonsense.
        if !is_waist(g, b) {
            continue;
        }
        if !has_local_maximum(g, first, b.saturating_sub(1)) {
            continue;
        }
        if !has_local_maximum(g, b.saturating_add(2), last) {
            continue;
        }
        let depth = g[b].min(g[b + 1]);
        if best.map(|(_, value)| depth < value).unwrap_or(true) {
            best = Some((b, depth));
        }
    }
    best.map(|(b, _)| b)
}

/// True when the density dips at the boundary `b`.
///
/// A waist is a boundary whose two cells are not higher than the cells
/// outside them: `g[b] <= g[b - 1]` and `g[b + 1] <= g[b + 2]`. The test
/// is one-sided, so a plateau at the bottom of a valley also qualifies.
fn is_waist(g: &[f64], b: usize) -> bool {
    let left_ok = b == 0 || g[b] <= g[b - 1];
    let right_ok = b + 2 >= g.len() || g[b + 1] <= g[b + 2];
    left_ok && right_ok
}

/// True when the segment holds a local maximum of the density.
///
/// A local maximum at the index `k` needs both of its neighbours, so the
/// search runs over `[1, len - 2]`.
fn has_local_maximum(g: &[f64], first: usize, last: usize) -> bool {
    if last < first {
        return false;
    }
    let start = first.max(1);
    let end = last.min(g.len().saturating_sub(2));
    if start > end {
        return false;
    }
    (start..=end).any(|k| g[k] > g[k - 1] && g[k] > g[k + 1])
}
