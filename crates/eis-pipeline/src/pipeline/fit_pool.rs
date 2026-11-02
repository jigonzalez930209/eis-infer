//! The fitted candidate pool and the batch fitting every pass shares.
//!
//! The library pass, the nesting repair and the neighbourhood search all fit
//! through [`fit_batch`]: one protocol (the data guess, the caller's guesses,
//! the warm starts, the seed policy), so a refitted or neighbour model
//! competes on the same terms as a library entry. [`Budget`] sets the random
//! starts beside the explicit guesses.

use crate::candidates::Candidate;
use crate::config::AnalysisConfig;
use eis_core::{ParameterOrder, Spectrum};
use eis_fit::drt::DrtReport;
use eis_fit::fitting::{fit_circuit_with_diagnostics, FitConfig, FitDiagnostics, FitResult};
use eis_fit::rng_policy::SeedPolicy;
use rayon::prelude::*;

use super::helpers::initial_guesses;

/// Random multistarts of a warm-started fit. The warm start carries a good
/// optimum (a parent's, a submodel's), so the random starts are only a guard
/// against a poor conversion; the library pass keeps the production budget.
pub(super) const NEIGHBOUR_STARTS: usize = 256;

/// The fitted candidate pool, index-aligned: `fits[i]` is `None` when the
/// fit of `candidates[i]` failed.
#[derive(Default)]
pub(super) struct FitPool {
    pub candidates: Vec<Candidate>,
    pub fits: Vec<Option<FitResult>>,
    pub diagnostics: Vec<Option<FitDiagnostics>>,
    pub warnings: Vec<String>,
}

/// What every fit of one analysis shares.
pub(super) struct FitContext<'a> {
    pub spectrum: &'a Spectrum,
    pub drt: &'a DrtReport,
    pub spectrum_id: &'a str,
    pub config: &'a AnalysisConfig,
}

/// The random multistarts of a batch, besides its explicit guesses.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub(super) enum Budget {
    /// The configured production budget (the library pass).
    Library,
    /// [`NEIGHBOUR_STARTS`] random starts beside the warm starts.
    Warm,
    /// The explicit guesses only: a deterministic local refinement.
    GuessesOnly,
}

impl FitPool {
    /// Fits `candidates` in parallel and appends them to the pool. `warm`
    /// is index-aligned with `candidates`: extra initial guesses for each.
    pub fn fit_and_extend(
        &mut self,
        context: &FitContext<'_>,
        candidates: Vec<Candidate>,
        warm: Vec<Vec<ParameterOrder<f64>>>,
    ) {
        let budget = if warm.iter().all(Vec::is_empty) {
            Budget::Library
        } else {
            Budget::Warm
        };
        let results = fit_batch(context, &candidates, &warm, budget);
        for (candidate, result) in candidates.into_iter().zip(results) {
            match result {
                Ok((fit, diagnostics)) => {
                    self.fits.push(Some(fit));
                    self.diagnostics.push(Some(diagnostics));
                }
                Err(error) => {
                    self.warnings.push(format!(
                        "candidate '{}' could not be fitted: {error:#}",
                        candidate.name
                    ));
                    self.fits.push(None);
                    self.diagnostics.push(None);
                }
            }
            self.candidates.push(candidate);
        }
    }

    /// Refits the pool entries `refits` (index, warm starts) in parallel and
    /// keeps each new fit only when its weighted RSS is lower. Returns the
    /// number of fits that improved.
    pub(super) fn refit_keep_better(
        &mut self,
        context: &FitContext<'_>,
        refits: Vec<(usize, Vec<ParameterOrder<f64>>)>,
        budget: Budget,
    ) -> usize {
        let (indices, warm): (Vec<_>, Vec<_>) = refits.into_iter().unzip();
        let candidates = indices
            .iter()
            .map(|&index| self.candidates[index].clone())
            .collect::<Vec<_>>();
        let mut improved = 0;
        for (index, result) in
            indices
                .into_iter()
                .zip(fit_batch(context, &candidates, &warm, budget))
        {
            let Ok((fit, diagnostics)) = result else {
                continue;
            };
            let better = self.fits[index]
                .as_ref()
                .is_none_or(|current| fit.rss < current.rss);
            if better {
                self.fits[index] = Some(fit);
                self.diagnostics[index] = Some(diagnostics);
                improved += 1;
            }
        }
        improved
    }
}

/// Fits `candidates` in parallel with the shared protocol. `warm` is
/// index-aligned with `candidates`: extra initial guesses for each; `budget`
/// sets the random starts beside them.
pub(super) fn fit_batch(
    context: &FitContext<'_>,
    candidates: &[Candidate],
    warm: &[Vec<ParameterOrder<f64>>],
    budget: Budget,
) -> Vec<anyhow::Result<(FitResult, FitDiagnostics)>> {
    let config = context.config;
    candidates
        .par_iter()
        .zip(warm.par_iter())
        .map(|(candidate, warm)| {
            let guess = candidate
                .ranges
                .iter()
                .map(|(lo, hi)| (lo * hi).sqrt())
                .collect::<Vec<_>>();
            let mut guesses = initial_guesses(
                ParameterOrder::from_values(guess),
                &config.fitting.initial_guesses,
            );
            guesses.extend(warm.iter().cloned());
            let multistarts = match budget {
                Budget::Library => config.fitting.multistarts,
                Budget::Warm => config.fitting.multistarts.min(NEIGHBOUR_STARTS),
                Budget::GuessesOnly => guesses.len(),
            };
            let fitting = FitConfig {
                initial_guesses: guesses,
                multistarts,
                spectrum_id: context.spectrum_id.to_string(),
                candidate_id: candidate.circuit.code.clone(),
                seed_policy: if config.derived_seeds {
                    SeedPolicy::PerStart
                } else {
                    SeedPolicy::RootStream
                },
                ..config.fitting.clone()
            };
            fit_circuit_with_diagnostics(
                context.spectrum,
                &candidate.circuit,
                &candidate.ranges,
                &fitting,
            )
        })
        .collect()
}
