//! Deterministic clustering of the multistart screening outcomes.
//!
//! The screening phase of the optimizer returns one solution per start. Two
//! starts that converge to the same solution differ only by numerical noise;
//! two starts that converge to different local minima are different basins.
//! This module groups the screening solutions by normalized distance in the
//! log-range coordinates, without refitting and without touching the frozen
//! optimizer path.

use serde::{Deserialize, Serialize};

/// Normalized-distance threshold of the basin clustering.
///
/// Coordinates are the position of each parameter inside its declared log
/// range, mapped to `[0, 1]`. The distance is the root-mean-square difference
/// over the parameters, so the threshold is comparable across circuits with
/// different parameter counts. A start is assigned to the first cluster whose
/// representative lies within this distance.
pub(crate) const BASIN_THRESHOLD: f64 = 1e-3;

/// Minimum fraction of the starts for a basin to count as supported.
pub(crate) const SUPPORTED_MASS: f64 = 0.10;

/// Thresholds of the diagnostic sensitivity sweep.
pub(crate) const SWEEP_THRESHOLDS: [f64; 5] = [1e-3, 5e-3, 1e-2, 5e-2, 1e-1];

/// One screening solution used by the clustering.
#[derive(Clone, Debug, PartialEq)]
pub(crate) struct BasinPoint {
    /// Zero-based position in the deterministic start sequence.
    pub start_index: usize,
    /// Unbounded optimizer coordinates of the screening solution.
    pub u: Vec<f64>,
    /// Parameter vector in DSL units.
    pub params: Vec<f64>,
    /// Screening cost.
    pub cost: f64,
}

/// One cluster of screening solutions.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct BasinSummary {
    /// Stable zero-based identifier; basin `0` contains the cheapest start.
    pub id: usize,
    /// Screening starts assigned to the basin.
    pub starts: usize,
    /// `starts / valid starts`.
    pub mass: f64,
    /// Lowest screening cost in the basin.
    pub best_cost: f64,
    /// Mean screening cost of the basin.
    pub mean_cost: f64,
    /// Parameters of the cheapest member, in DSL units.
    pub representative: Vec<f64>,
}

/// Result of one basin clustering.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct BasinClustering {
    /// Normalized-distance threshold used by the clustering.
    pub threshold: f64,
    /// Basins sorted by their cheapest cost.
    pub basins: Vec<BasinSummary>,
    /// Basins whose mass reaches [`SUPPORTED_MASS`].
    pub supported_basins: usize,
    /// More than one basin; the candidate is multimodal.
    pub multimodal: bool,
}

/// One row of the diagnostic threshold sweep.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct BasinThresholdCount {
    pub threshold: f64,
    pub basins: usize,
    pub supported_basins: usize,
    pub multimodal: bool,
}

/// Clusters the screening solutions of one candidate.
///
/// The input is sorted by `(cost, start_index)` before clustering, so the
/// output is independent of the order in which the starts were evaluated.
/// Returns `None` when there is no finite solution.
pub(crate) fn cluster(points: &[BasinPoint]) -> Option<BasinClustering> {
    cluster_with_threshold(points, BASIN_THRESHOLD)
}

/// Clusters with an explicit normalized-distance threshold.
///
/// This backs threshold-sensitivity experiments; the production diagnostics
/// use [`BASIN_THRESHOLD`].
pub(crate) fn cluster_with_threshold(
    points: &[BasinPoint],
    threshold: f64,
) -> Option<BasinClustering> {
    let mut ordered = points
        .iter()
        .filter(|point| point.cost.is_finite() && !point.u.is_empty())
        .collect::<Vec<_>>();
    if ordered.is_empty() {
        return None;
    }
    ordered.sort_by(|left, right| {
        left.cost
            .total_cmp(&right.cost)
            .then_with(|| left.start_index.cmp(&right.start_index))
    });
    let coordinates = ordered
        .iter()
        .map(|point| point.u.iter().map(|value| unit(*value)).collect::<Vec<_>>())
        .collect::<Vec<_>>();
    let mut members: Vec<Vec<usize>> = Vec::new();
    let mut representatives: Vec<Vec<f64>> = Vec::new();
    for (index, coordinate) in coordinates.iter().enumerate() {
        let target = representatives
            .iter()
            .position(|representative| distance(coordinate, representative) <= threshold);
        match target {
            Some(target) => members[target].push(index),
            None => {
                members.push(vec![index]);
                representatives.push(coordinate.clone());
            }
        }
    }
    let valid = ordered.len();
    let basins = members
        .into_iter()
        .enumerate()
        .map(|(id, members)| {
            let costs = members
                .iter()
                .filter_map(|index| {
                    let cost = ordered[*index].cost;
                    cost.is_finite().then_some(cost)
                })
                .collect::<Vec<_>>();
            let best = members[0];
            BasinSummary {
                id,
                starts: members.len(),
                mass: members.len() as f64 / valid as f64,
                best_cost: costs.iter().copied().reduce(f64::min).unwrap_or(f64::NAN),
                mean_cost: costs.iter().sum::<f64>() / costs.len().max(1) as f64,
                representative: ordered[best].params.clone(),
            }
        })
        .collect::<Vec<_>>();
    let supported_basins = basins
        .iter()
        .filter(|basin| basin.mass >= SUPPORTED_MASS)
        .count();
    Some(BasinClustering {
        threshold,
        multimodal: basins.len() > 1,
        basins,
        supported_basins,
    })
}

/// Clusters the screening solutions at every diagnostic threshold.
pub(crate) fn sweep(points: &[BasinPoint]) -> Vec<BasinThresholdCount> {
    SWEEP_THRESHOLDS
        .iter()
        .filter_map(|threshold| {
            cluster_with_threshold(points, *threshold).map(|clustering| BasinThresholdCount {
                threshold: clustering.threshold,
                basins: clustering.basins.len(),
                supported_basins: clustering.supported_basins,
                multimodal: clustering.multimodal,
            })
        })
        .collect()
}

/// Position of an unbounded coordinate inside its log range, in `(0, 1)`.
fn unit(u: f64) -> f64 {
    1.0 / (1.0 + (-u).exp())
}

fn distance(left: &[f64], right: &[f64]) -> f64 {
    let sum = left
        .iter()
        .zip(right)
        .map(|(left, right)| (left - right).powi(2))
        .sum::<f64>();
    (sum / left.len().max(1) as f64).sqrt()
}
