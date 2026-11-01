//! Candidate fitting and the neighbourhood search around the best models.
//!
//! The library pass fits every generated candidate; the neighbourhood pass
//! then ranks them, takes the best distinct models and fits their one-edit
//! neighbours ([`crate::candidates::neighbours`]) warm-started from the
//! parent's fit. A second round runs around a neighbour that took the lead.
//! Both passes share one fitting protocol, so a neighbour competes on the
//! same terms as a library entry.
//!
//! A neighbour must earn its place on its own evidence, not on the
//! production policy written for the library. Every neighbour must beat its
//! parent by Akaike evidence — an AICc at least
//! [`eis_fit::stats::PARSIMONY_DELTA_AICC`] (2) lower — and a neighbour that
//! **adds a diffusion element** by more than the parsimony window (the
//! diffusion protection of the tie-break would otherwise keep a tail fitted
//! to the noise). The search tries dozens of models around the data's own
//! best fit; a noise-level win would displace the library hypothesis it was
//! derived from (the v0.3 `zarc2_w` and `randles_wo` regressions: a CPE
//! turned into a capacitor beating the generating circuit by 0.6–1.6 AICc).
//! A reduction that costs no fit gains about 2.2 from the saved parameter
//! alone, so it still joins.
//!
//! At the end of the search a neighbour stays in the pool only when it
//! beats the best **library** model by Akaike evidence too: the
//! neighbourhood changes the answer only when it finds evidence beyond the
//! library, never inside its tie (the seed-dependent variants that cost
//! stability on real banks).
//!
//! A neighbour the library already fitted is not fitted twice, unless its
//! fit is out of contention (outside the parsimony window of the leader, or
//! failed): a nested model one edit away from a good fit should fit at least
//! about as well, so a poor fit there is a local minimum of the multistart.
//! It is then refitted from the warm start and the better of the two fits
//! is kept.

use crate::candidates::neighbours::{neighbours, MoveOptions, Neighbour};
use crate::candidates::{data_ranges, Candidate};
use crate::config::AnalysisConfig;
use eis_core::{commutative_signature, Circuit, ParameterOrder, Spectrum};
use eis_fit::drt::DrtReport;
use eis_fit::fitting::{fit_circuit_with_diagnostics, FitConfig, FitDiagnostics, FitResult};
use eis_fit::rng_policy::SeedPolicy;
use eis_fit::stats::diffusion::{noise_level, EVIDENCE_LEVEL};
use eis_fit::stats::{rank_candidates, statistics, PARSIMONY_DELTA_AICC};
use rayon::prelude::*;
use std::collections::{HashMap, HashSet};

use super::helpers::{initial_guesses, successful_pairs};

/// Distinct best-ranked models whose neighbourhood is explored. The leader
/// contributes every move; the others only their reductions. The best model
/// carrying a diffusion element is explored with every move too, wherever it
/// ranks: a ladder of RC arcs often outranks the diffusion hypothesis one
/// edit away from the generating circuit (a missing inductance, the
/// boundary of a finite element).
const PARENTS: usize = 3;
/// Neighbours fitted (or refitted) per round, at most.
const BUDGET: usize = 16;
/// Rounds of the search; a round after the first runs only when a
/// neighbour took the lead.
const ROUNDS: usize = 2;
/// Multistarts of a neighbour fit. The warm start carries the parent's
/// optimum, so the random starts are only a guard against a poor
/// conversion; the library pass keeps the production budget.
const NEIGHBOUR_STARTS: usize = 256;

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

/// The condition a fitted neighbour must meet to join the pool.
#[derive(Clone, Copy, Debug)]
pub(super) struct Admission {
    /// The parent's AICc.
    pub parent_aicc: f64,
    /// The neighbour carries more diffusion elements than its parent.
    pub adds_diffusion: bool,
}

impl Admission {
    /// True when a neighbour fitted at `aicc` joins the pool under the
    /// parsimony `window`.
    pub fn admits(&self, aicc: f64, window: f64) -> bool {
        if !aicc.is_finite() {
            return false;
        }
        if self.adds_diffusion {
            aicc < self.parent_aicc - window
        } else {
            aicc <= self.parent_aicc - PARSIMONY_DELTA_AICC
        }
    }
}

/// The number of diffusion elements of a circuit.
fn diffusion_elements(circuit: &Circuit) -> usize {
    circuit
        .elements()
        .iter()
        .filter(|element| element.kind.is_diffusion())
        .count()
}

/// The work of one neighbourhood round.
#[derive(Default)]
struct Round {
    /// New candidates, their warm starts and their admission conditions.
    new: Vec<(Candidate, ParameterOrder<f64>, Admission)>,
    /// Pool indices to refit, with their warm starts.
    repairs: Vec<(usize, ParameterOrder<f64>)>,
}

impl Round {
    fn len(&self) -> usize {
        self.new.len() + self.repairs.len()
    }
}

impl FitPool {
    /// Fits `candidates` in parallel and appends them to the pool. `warm`
    /// is index-aligned with `candidates`: an extra initial guess for each.
    pub fn fit_and_extend(
        &mut self,
        context: &FitContext<'_>,
        candidates: Vec<Candidate>,
        warm: Vec<Option<ParameterOrder<f64>>>,
    ) {
        let results = fit_batch(context, &candidates, &warm);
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

    /// Runs the neighbourhood search and keeps the neighbours with Akaike
    /// evidence over the library.
    pub fn explore_neighbourhood(&mut self, context: &FitContext<'_>) {
        let library = self.candidates.len();
        self.run_rounds(context);
        self.keep_evidenced_neighbours(library);
    }

    /// Keeps a neighbour only when its AICc beats the best library model by
    /// Akaike evidence ([`PARSIMONY_DELTA_AICC`]). A neighbour inside the
    /// tie of the library answer changes nothing but the stability: which
    /// equivalent variant the search reaches depends on the seed (the
    /// leader, the 64-start fits), and on real banks such variants displace
    /// the published circuit the library carries. The library's fits are
    /// the first `library` entries of the pool.
    pub(super) fn keep_evidenced_neighbours(&mut self, library: usize) {
        let aicc =
            |fit: &FitResult| statistics(fit.residuals.len(), fit.parameters.len(), fit.rss).aicc;
        let best_library = self.fits[..library]
            .iter()
            .flatten()
            .filter(|fit| (fit.converged || fit.stalled) && fit.rss.is_finite())
            .map(aicc)
            .fold(f64::INFINITY, f64::min);
        let threshold = best_library - PARSIMONY_DELTA_AICC;
        let pool = std::mem::take(&mut self.candidates)
            .into_iter()
            .zip(std::mem::take(&mut self.fits))
            .zip(std::mem::take(&mut self.diagnostics))
            .enumerate();
        for (index, ((candidate, fit), diagnostics)) in pool {
            let keep = index < library || fit.as_ref().is_some_and(|fit| aicc(fit) <= threshold);
            if keep {
                self.candidates.push(candidate);
                self.fits.push(fit);
                self.diagnostics.push(diagnostics);
            }
        }
    }

    /// The rounds of the search: up to [`ROUNDS`] rounds of at most
    /// [`BUDGET`] fits each.
    fn run_rounds(&mut self, context: &FitContext<'_>) {
        let mut explored: HashSet<String> = HashSet::new();
        let mut repaired: HashSet<usize> = HashSet::new();
        for _ in 0..ROUNDS {
            let round = self.plan_round(context, &mut explored, &mut repaired);
            if round.len() == 0 {
                return;
            }
            let (indices, repair_warm): (Vec<_>, Vec<_>) = round.repairs.into_iter().unzip();
            let refits = indices
                .iter()
                .map(|&index| self.candidates[index].clone())
                .collect::<Vec<_>>();
            let warm = repair_warm.into_iter().map(Some).collect::<Vec<_>>();
            for (index, result) in indices.into_iter().zip(fit_batch(context, &refits, &warm)) {
                let Ok((fit, diagnostics)) = result else {
                    continue;
                };
                let better = self.fits[index]
                    .as_ref()
                    .is_none_or(|current| fit.rss < current.rss);
                if better {
                    self.fits[index] = Some(fit);
                    self.diagnostics[index] = Some(diagnostics);
                }
            }
            let window = context.config.decision.parsimony_delta_aicc;
            let mut candidates = Vec::with_capacity(round.new.len());
            let mut warm = Vec::with_capacity(round.new.len());
            let mut admissions = Vec::with_capacity(round.new.len());
            for (candidate, start, admission) in round.new {
                candidates.push(candidate);
                warm.push(Some(start));
                admissions.push(admission);
            }
            let results = fit_batch(context, &candidates, &warm);
            for ((candidate, result), admission) in
                candidates.into_iter().zip(results).zip(admissions)
            {
                // A failed or unadmitted neighbour leaves no trace: it was
                // never part of the library.
                let Ok((fit, diagnostics)) = result else {
                    continue;
                };
                let aicc = statistics(fit.residuals.len(), fit.parameters.len(), fit.rss).aicc;
                if admission.admits(aicc, window) {
                    self.candidates.push(candidate);
                    self.fits.push(Some(fit));
                    self.diagnostics.push(Some(diagnostics));
                }
            }
        }
    }

    /// The neighbours (and the repairs) of the current best models.
    fn plan_round(
        &self,
        context: &FitContext<'_>,
        explored: &mut HashSet<String>,
        repaired: &mut HashSet<usize>,
    ) -> Round {
        let parsimony = context.config.decision.parsimony_delta_aicc;
        let ranked = rank_candidates(
            &successful_pairs(&self.candidates, &self.fits),
            false,
            parsimony,
        );
        let valid = ranked
            .iter()
            .filter(|entry| entry.discarded.is_none())
            .collect::<Vec<_>>();
        let mut round = Round::default();
        // A later round only runs around a new leader.
        let Some(leader) = valid.first() else {
            return round;
        };
        if explored.contains(&leader.circuit) {
            return round;
        }
        let leader_aicc = valid
            .iter()
            .map(|entry| entry.statistics.aicc)
            .fold(f64::INFINITY, f64::min);
        let mut index_of: HashMap<String, usize> = HashMap::new();
        for (index, candidate) in self.candidates.iter().enumerate() {
            index_of
                .entry(commutative_signature(&candidate.circuit.root))
                .or_insert(index);
        }
        let mut planned: HashSet<String> = HashSet::new();
        let frequencies = context
            .spectrum
            .points
            .iter()
            .map(|point| point.frequency_hz)
            .collect::<Vec<_>>();
        let diffusion_leader = valid
            .iter()
            .skip(PARENTS)
            .find(|entry| {
                entry
                    .circuit
                    .parse::<Circuit>()
                    .is_ok_and(|circuit| diffusion_elements(&circuit) > 0)
            })
            .filter(|_| {
                !valid.iter().take(PARENTS).any(|entry| {
                    entry
                        .circuit
                        .parse::<Circuit>()
                        .is_ok_and(|circuit| diffusion_elements(&circuit) > 0)
                })
            });
        // (parent, full moves), in budget priority: the leader, the
        // diffusion leader, then the runners-up.
        let parents = valid
            .first()
            .map(|entry| (*entry, true))
            .into_iter()
            .chain(diffusion_leader.map(|entry| (*entry, true)))
            .chain(
                valid
                    .iter()
                    .take(PARENTS)
                    .skip(1)
                    .map(|entry| (*entry, false)),
            );
        for (parent, full) in parents {
            if !explored.insert(parent.circuit.clone()) {
                continue;
            }
            let Some(fit) = self
                .fits
                .iter()
                .flatten()
                .find(|fit| fit.circuit == parent.circuit)
            else {
                continue;
            };
            let Ok(parent_circuit) = parent.circuit.parse::<Circuit>() else {
                continue;
            };
            let values = fit.parameters.iter().map(|p| p.value).collect::<Vec<_>>();
            let parent_aicc = parent.statistics.aicc;
            let parent_diffusion = diffusion_elements(&parent_circuit);
            let tolerance = EVIDENCE_LEVEL * noise_level(fit);
            let options = MoveOptions {
                tolerance,
                reductions_only: !full,
                extended: context.config.extended_diffusion,
            };
            for neighbour in neighbours(&parent_circuit, &values, &frequencies, options) {
                if round.len() >= BUDGET {
                    return round;
                }
                let Some(candidate) = candidate(context, &parent.name, &neighbour) else {
                    continue;
                };
                let signature = commutative_signature(&candidate.circuit.root);
                if !planned.insert(signature.clone()) {
                    continue;
                }
                let warm = warm_start(&neighbour, &candidate.ranges);
                match index_of.get(&signature) {
                    None => {
                        let admission = Admission {
                            parent_aicc,
                            adds_diffusion: diffusion_elements(&candidate.circuit)
                                > parent_diffusion,
                        };
                        round.new.push((candidate, warm, admission));
                    }
                    Some(&index) => {
                        let contending = self.fits[index].as_ref().is_some_and(|fit| {
                            let aicc =
                                statistics(fit.residuals.len(), fit.parameters.len(), fit.rss).aicc;
                            aicc <= leader_aicc + parsimony
                        });
                        if !contending && repaired.insert(index) {
                            round.repairs.push((index, warm));
                        }
                    }
                }
            }
        }
        round
    }
}

/// The candidate of a neighbour, with the data-derived boxes.
fn candidate(
    context: &FitContext<'_>,
    parent_name: &str,
    neighbour: &Neighbour,
) -> Option<Candidate> {
    let circuit = neighbour.code.parse::<Circuit>().ok()?;
    let ranges = data_ranges(&circuit, context.spectrum, context.drt);
    (ranges.len() == circuit.param_count()).then(|| Candidate {
        name: format!("{parent_name}[{}]", neighbour.label),
        circuit,
        ranges,
        sources: vec!["neighbour".to_string()],
    })
}

/// Fits `candidates` in parallel with the shared protocol. `warm` is
/// index-aligned with `candidates`: an extra initial guess for each. A
/// warm-started fit runs [`NEIGHBOUR_STARTS`] multistarts; the library pass
/// (no warm start) keeps the configured budget.
fn fit_batch(
    context: &FitContext<'_>,
    candidates: &[Candidate],
    warm: &[Option<ParameterOrder<f64>>],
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
            let fitting = FitConfig {
                initial_guesses: guesses,
                multistarts: if warm.is_some() {
                    config.fitting.multistarts.min(NEIGHBOUR_STARTS)
                } else {
                    config.fitting.multistarts
                },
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

/// The neighbour's warm start inside its boxes: the parent's values where
/// they carry over, the box's geometric mean elsewhere.
fn warm_start(neighbour: &Neighbour, ranges: &[(f64, f64)]) -> ParameterOrder<f64> {
    let values = neighbour
        .warm
        .iter()
        .zip(ranges)
        .map(|(value, &(lo, hi))| match value {
            Some(value) if value.is_finite() && *value > 0.0 => value.clamp(lo, hi),
            _ => (lo * hi).sqrt(),
        })
        .collect();
    ParameterOrder::from_values(values)
}
