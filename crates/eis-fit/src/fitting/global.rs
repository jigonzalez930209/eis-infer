//! Deterministic global start generators over the optimizer coordinates.
//!
//! The research path opens with a population search (differential evolution),
//! a perturb-and-accept walk (basin hopping) or a diagonal-covariance CMA-ES
//! in the same unbounded coordinates as the production optimizer, then hands
//! every member to the existing screening and Levenberg-Marquardt refinement.
//! The default `LogUniform` path never enters this module.

mod cmaes;

use super::config::StartStrategy;
use super::lm::{robust_cost, robust_weights, Problem};
use rand::{Rng, SeedableRng};
use rand_chacha::ChaCha8Rng;

/// Search interval of every unbounded coordinate.
///
/// `u = 0` is the geometric midpoint of the declared range; `|u| = 8` is
/// within `0.04 %` of the bounds, so the search covers the usable box without
/// spending evaluations on the saturated tails.
const U_BOUND: f64 = 8.0;

/// Generations of the population search.
const GENERATIONS: usize = 32;

/// Differential weight of the mutation.
const MUTATION: f64 = 0.5;

/// Crossover probability.
const CROSSOVER: f64 = 0.9;

/// Step standard deviation of the basin-hopping proposal.
const HOP_SIGMA: f64 = 1.0;

/// Temperature of the Metropolis acceptance as a fraction of the current
/// cost. The cost is a weighted residual sum of squares, so a relative
/// temperature keeps the acceptance scale-free.
const HOP_TEMPERATURE: f64 = 0.05;

/// Dispatches a global strategy over the shared evaluation budget.
// The argument list mirrors the optimizer context; grouping it in a struct
// would not make the call sites clearer.
#[allow(clippy::too_many_arguments)]
pub(super) fn global_starts(
    strategy: StartStrategy,
    problem: &mut Problem,
    seeds: &[Vec<f64>],
    count: usize,
    dimensions: usize,
    seed: u64,
    fixed: &[bool],
    base: &[f64],
) -> Vec<Vec<f64>> {
    match strategy {
        StartStrategy::DifferentialEvolution => {
            differential_evolution(problem, seeds, count, dimensions, seed, fixed, base)
        }
        StartStrategy::BasinHopping => {
            basin_hopping(problem, seeds, count, dimensions, seed, fixed, base)
        }
        StartStrategy::CmaEs => {
            cmaes::cmaes_starts(problem, seeds, count, dimensions, seed, fixed, base)
        }
        _ => seeds.to_vec(),
    }
}

/// Whether a strategy needs objective evaluations and the global dispatcher.
///
/// The pure sampling strategies (`LogUniform`, Latin hypercube, Halton, Sobol)
/// stay in the start-generation path; the global strategies build their own
/// proposals in optimizer coordinates.
pub(super) fn is_global(strategy: StartStrategy) -> bool {
    matches!(
        strategy,
        StartStrategy::DifferentialEvolution | StartStrategy::BasinHopping | StartStrategy::CmaEs
    )
}

/// Runs the population search and returns the final population in `u` space.
///
/// The seeds are kept as the first members of the population. Fixed
/// coordinates are copied from `base` and never mutated. The function stops
/// early when the shared evaluation budget is exhausted.
pub(super) fn differential_evolution(
    problem: &mut Problem,
    seeds: &[Vec<f64>],
    count: usize,
    dimensions: usize,
    seed: u64,
    fixed: &[bool],
    base: &[f64],
) -> Vec<Vec<f64>> {
    if dimensions == 0 || count == 0 {
        return Vec::new();
    }
    let population_size = count.max(4);
    let mut rng = ChaCha8Rng::seed_from_u64(seed ^ 0x4445_5f56_3300_0001);
    let mut population = seeds
        .iter()
        .filter(|member| member.len() == dimensions)
        .take(population_size)
        .cloned()
        .collect::<Vec<_>>();
    while population.len() < population_size {
        let mut member = (0..dimensions)
            .map(|_| rng.gen_range(-U_BOUND..U_BOUND))
            .collect::<Vec<_>>();
        copy_fixed(&mut member, base, fixed);
        population.push(member);
    }
    let mut costs = population
        .iter()
        .map(|member| cost(problem, member))
        .collect::<Vec<_>>();
    for _ in 0..GENERATIONS {
        if problem.budget_exhausted() {
            break;
        }
        for target in 0..population_size {
            let [first, second, third] = distinct_indices(&mut rng, target, population_size);
            let dimension = rng.gen_range(0..dimensions);
            let mut trial = population[target].clone();
            for (index, value) in trial.iter_mut().enumerate() {
                if fixed.get(index).copied().unwrap_or(false) {
                    *value = base.get(index).copied().unwrap_or(0.0);
                    continue;
                }
                let mutate = rng.gen::<f64>() < CROSSOVER || index == dimension;
                if mutate {
                    let delta = population[second][index] - population[third][index];
                    let mutated = population[first][index] + MUTATION * delta;
                    *value = mutated.clamp(-U_BOUND, U_BOUND);
                }
            }
            let trial_cost = cost(problem, &trial);
            if trial_cost <= costs[target] {
                population[target] = trial;
                costs[target] = trial_cost;
            }
            if problem.budget_exhausted() {
                break;
            }
        }
    }
    population
}

/// Perturb-and-accept walk around the current point.
///
/// A proposal perturbs every free coordinate with a Gaussian step and is
/// accepted with the Metropolis rule on the same robust cost the optimizer
/// minimizes. The walk returns the proposals in generation order; the caller
/// screens every one with Levenberg-Marquardt, so each proposal is a local
/// descent start rather than a final answer. The fixed coordinates are copied
/// from `base` and never mutated.
fn basin_hopping(
    problem: &mut Problem,
    seeds: &[Vec<f64>],
    count: usize,
    dimensions: usize,
    seed: u64,
    fixed: &[bool],
    base: &[f64],
) -> Vec<Vec<f64>> {
    if dimensions == 0 || count == 0 {
        return Vec::new();
    }
    let mut rng = ChaCha8Rng::seed_from_u64(seed ^ 0x4248_5f56_3300_0001);
    let mut current = seeds
        .iter()
        .find(|member| member.len() == dimensions)
        .cloned()
        .unwrap_or_else(|| {
            (0..dimensions)
                .map(|_| rng.gen_range(-U_BOUND..U_BOUND))
                .collect()
        });
    copy_fixed(&mut current, base, fixed);
    let mut current_cost = cost(problem, &current);
    let mut proposals = Vec::with_capacity(count);
    proposals.push(current.clone());
    while proposals.len() < count {
        if problem.budget_exhausted() {
            break;
        }
        let mut proposal = current.clone();
        for (index, value) in proposal.iter_mut().enumerate() {
            if fixed.get(index).copied().unwrap_or(false) {
                continue;
            }
            *value = (*value + HOP_SIGMA * normal(&mut rng)).clamp(-U_BOUND, U_BOUND);
        }
        copy_fixed(&mut proposal, base, fixed);
        let proposal_cost = cost(problem, &proposal);
        let delta = proposal_cost - current_cost;
        let temperature = HOP_TEMPERATURE * current_cost.abs().max(f64::MIN_POSITIVE);
        let accepted = delta <= 0.0 || rng.gen::<f64>() < (-delta / temperature).exp();
        if accepted {
            current = proposal.clone();
            current_cost = proposal_cost;
        }
        proposals.push(proposal);
    }
    proposals
}

/// Standard normal draw from two uniforms (Box–Muller).
fn normal(rng: &mut ChaCha8Rng) -> f64 {
    let u1 = rng.gen::<f64>().max(f64::MIN_POSITIVE);
    let u2 = rng.gen::<f64>();
    (-2.0 * u1.ln()).sqrt() * (std::f64::consts::TAU * u2).cos()
}

fn copy_fixed(member: &mut [f64], base: &[f64], fixed: &[bool]) {
    for (index, value) in member.iter_mut().enumerate() {
        if fixed.get(index).copied().unwrap_or(false) {
            *value = base.get(index).copied().unwrap_or(0.0);
        }
    }
}

fn distinct_indices(rng: &mut ChaCha8Rng, target: usize, size: usize) -> [usize; 3] {
    let mut picked = [usize::MAX; 3];
    for slot in 0..3 {
        loop {
            let candidate = rng.gen_range(0..size);
            if candidate != target && !picked.contains(&candidate) {
                picked[slot] = candidate;
                break;
            }
        }
    }
    picked
}

fn cost(problem: &mut Problem, u: &[f64]) -> f64 {
    let residuals = problem.raw_residuals(u);
    let weights = robust_weights(&residuals, problem.robust());
    robust_cost(&residuals, &weights)
}
