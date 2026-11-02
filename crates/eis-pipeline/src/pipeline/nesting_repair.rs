//! Nesting repair: no fitted model may fit worse than a model it contains.
//!
//! When `B` contains `A` ([`crate::candidates::nesting::contains`]) the
//! global optimum of `B` fits at least as well as `A`'s: the weighted RSS of
//! the two fits, over the same points with the same weights, is directly
//! comparable, and `RSS(B) > RSS(A)` proves that the multistart missed `B`'s
//! optimum. On real banks a quarter of the nested library pairs were
//! inverted, with a median 35–59 % higher RMSE, and those misses drive the
//! seed instability of the decision (the selected model's AICc moves by
//! more than 2 between seeds in most unstable spectra).
//!
//! The repair refits every inverted `B` from the **embedding** of its best
//! inverted submodels — their fitted values on the shared elements, the
//! removed element at the value inside its box that makes `B` reproduce
//! `A` — inside `B`'s boxes widened to contain the embedding (the
//! data-derived boxes depend on the circuit's structure), and keeps the new
//! fit only when it is better. Every model is first **continued** from its
//! best submodel, inverted or not, one nesting level at a time (a model
//! continues from submodels already continued): the embedding and its
//! branches (the added element at three magnitudes of its box), refined
//! locally without random starts. Those starts depend only on the
//! submodels' fits, which are seed-stable at low parameter counts, so the
//! continuation reaches the same optimum whatever the seed. A local descent from
//! the embedding cannot end above it, so the inversion closes whenever the
//! boxes reach the removed element's negligible limit. Passes repeat until
//! no fit improves (an improved `A` may expose a new inversion above it),
//! and the inversions that survive are reported as warnings: the invariant
//! is auditable.

use super::fit_pool::{Budget, FitContext, FitPool};
use crate::candidates::nesting::{contains, continuation_starts, embeddings};
use eis_core::{Circuit, ParameterOrder};

/// Repair passes, at most (the depth of the nesting lattice in practice).
const PASSES: usize = 4;
/// Inverted submodels whose embeddings seed one refit, at most.
const EMBEDDINGS_PER_REFIT: usize = 3;
/// Relative RSS margin below which two fits count as equal (the precision
/// of a converged fit).
const RSS_TOLERANCE: f64 = 1e-6;
/// Absolute RSS margin per point (a relative residual of 1e-8): on
/// noise-free data the RSS sits at the floating-point floor, where the
/// relative margin alone flags rounding as an inversion.
const RSS_FLOOR_PER_POINT: f64 = 1e-16;

impl FitPool {
    /// Continues every model from its submodels in nesting order, repairs
    /// the inversions that remain and returns the ones that survive, as
    /// `(outer, inner)` circuit codes.
    pub(super) fn repair_nesting(&mut self, context: &FitContext<'_>) -> Vec<(String, String)> {
        let frequencies = context
            .spectrum
            .points
            .iter()
            .map(|point| point.frequency_hz)
            .collect::<Vec<_>>();
        let circuits = self
            .candidates
            .iter()
            .map(|candidate| candidate.circuit.clone())
            .collect::<Vec<Circuit>>();
        let count = circuits.len();
        let inner_of = (0..count)
            .map(|outer| {
                (0..count)
                    .filter(|&inner| inner != outer && contains(&circuits[outer], &circuits[inner]))
                    .collect::<Vec<_>>()
            })
            .collect::<Vec<_>>();
        // Continuation, one nesting level at a time: a model continues from
        // submodels that were themselves continued first.
        let levels = nesting_levels(&inner_of);
        let deepest = levels.iter().copied().max().unwrap_or(0);
        for level in 1..=deepest {
            let refits = (0..count)
                .filter(|&outer| levels[outer] == level)
                .filter_map(|outer| {
                    let mut inners = self.inverted(outer, &inner_of[outer]);
                    if let Some(best) = self.best_inner(&inner_of[outer]) {
                        if !inners.contains(&best) {
                            inners.push(best);
                        }
                    }
                    self.plan_refit(outer, &inners, &circuits, &frequencies)
                })
                .collect::<Vec<_>>();
            if !refits.is_empty() {
                self.refit_keep_better(context, refits, Budget::GuessesOnly);
            }
        }
        // Repair passes: an improved submodel may expose a new inversion.
        for _ in 0..PASSES {
            let refits = (0..count)
                .filter_map(|outer| {
                    let inners = self.inverted(outer, &inner_of[outer]);
                    self.plan_refit(outer, &inners, &circuits, &frequencies)
                })
                .collect::<Vec<_>>();
            if refits.is_empty()
                || self.refit_keep_better(context, refits, Budget::GuessesOnly) == 0
            {
                break;
            }
        }
        let mut surviving = Vec::new();
        for outer in 0..count {
            for inner in self.inverted(outer, &inner_of[outer]) {
                surviving.push((circuits[outer].code.clone(), circuits[inner].code.clone()));
            }
        }
        surviving
    }

    /// The refit of `outer` from the embeddings of `inners` (at most
    /// [`EMBEDDINGS_PER_REFIT`]) and their continuation branches; widens
    /// the outer boxes to contain them. `None` when there is no embedding.
    fn plan_refit(
        &mut self,
        outer: usize,
        inners: &[usize],
        circuits: &[Circuit],
        frequencies: &[f64],
    ) -> Option<(usize, Vec<ParameterOrder<f64>>)> {
        let found = inners
            .iter()
            .take(EMBEDDINGS_PER_REFIT)
            .flat_map(|&inner| {
                let values = self.fits[inner]
                    .as_ref()
                    .map(|fit| fit.parameters.iter().map(|p| p.value).collect::<Vec<_>>())
                    .unwrap_or_default();
                embeddings(
                    &circuits[outer],
                    &self.candidates[outer].ranges,
                    &circuits[inner],
                    &values,
                    frequencies,
                )
            })
            .collect::<Vec<_>>();
        if found.is_empty() {
            return None;
        }
        let ranges = &mut self.candidates[outer].ranges;
        for embedding in &found {
            for (range, wide) in ranges.iter_mut().zip(&embedding.ranges) {
                range.0 = range.0.min(wide.0);
                range.1 = range.1.max(wide.1);
            }
        }
        let starts = found
            .iter()
            .flat_map(continuation_starts)
            .map(ParameterOrder::from_values)
            .collect();
        Some((outer, starts))
    }

    /// The fitted submodel among `inners` with the lowest RSS.
    fn best_inner(&self, inners: &[usize]) -> Option<usize> {
        inners
            .iter()
            .filter_map(|&inner| Some((inner, self.fits[inner].as_ref()?.rss)))
            .filter(|(_, rss)| rss.is_finite())
            .min_by(|a, b| a.1.total_cmp(&b.1))
            .map(|(inner, _)| inner)
    }

    /// The submodels among `inners` that fit better than `outer`, best
    /// first. A failed `outer` fit is inverted against every fitted one.
    fn inverted(&self, outer: usize, inners: &[usize]) -> Vec<usize> {
        let outer_rss = self.fits[outer]
            .as_ref()
            .map_or(f64::INFINITY, |fit| fit.rss);
        let mut inverted = inners
            .iter()
            .filter_map(|&inner| {
                let fit = self.fits[inner].as_ref()?;
                let floor = RSS_FLOOR_PER_POINT * fit.residuals.len() as f64;
                let worse = outer_rss > fit.rss * (1.0 + RSS_TOLERANCE) + floor;
                (fit.rss.is_finite() && worse).then_some((inner, fit.rss))
            })
            .collect::<Vec<_>>();
        inverted.sort_by(|a, b| a.1.total_cmp(&b.1));
        inverted.into_iter().map(|(inner, _)| inner).collect()
    }
}

/// The nesting level of every model: 0 without a submodel, else one more
/// than its deepest submodel. Containment strictly lowers the parameter
/// count, so the relation has no cycle.
pub(super) fn nesting_levels(inner_of: &[Vec<usize>]) -> Vec<usize> {
    let mut levels = vec![0usize; inner_of.len()];
    // At most `count` relaxations: a chain cannot be longer than the pool.
    for _ in 0..inner_of.len() {
        let mut changed = false;
        for (outer, inners) in inner_of.iter().enumerate() {
            let level = inners
                .iter()
                .map(|&inner| levels[inner] + 1)
                .max()
                .unwrap_or(0);
            if level > levels[outer] {
                levels[outer] = level;
                changed = true;
            }
        }
        if !changed {
            break;
        }
    }
    levels
}
