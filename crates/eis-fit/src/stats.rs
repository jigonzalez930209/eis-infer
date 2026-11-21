//! Information criteria and candidate ranking.

use crate::fitting::FitResult;
use eis_core::{commutative_signature, Circuit};
use serde::{Deserialize, Serialize};
use std::collections::{HashMap, HashSet};

pub mod diffusion;

/// Serde helper for the `aicc` field: `serde_json` serializes non-finite
/// floats as `null`, which a plain `f64` cannot read back. These functions
/// keep the report round trip working (`null` maps to [`f64::INFINITY`]).
pub(crate) mod aicc_serde {
    use serde::{Deserialize, Deserializer, Serializer};

    /// Serializes finite values normally and non-finite ones as `null`.
    pub fn serialize<S>(value: &f64, serializer: S) -> Result<S::Ok, S::Error>
    where
        S: Serializer,
    {
        if value.is_finite() {
            serializer.serialize_f64(*value)
        } else {
            serializer.serialize_none()
        }
    }

    /// Deserializes a number, or `null` as `f64::INFINITY`.
    pub fn deserialize<'de, D>(deserializer: D) -> Result<f64, D::Error>
    where
        D: Deserializer<'de>,
    {
        Ok(Option::<f64>::deserialize(deserializer)?.unwrap_or(f64::INFINITY))
    }
}

/// Information criteria for a fitted model.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct ModelStatistics {
    /// Scalar observations (`2 ×` number of complex points).
    pub observations: usize,
    /// Free parameters.
    pub parameters: usize,
    /// Weighted residual sum of squares.
    pub rss: f64,
    pub aic: f64,
    /// AICc; `inf` when undefined. Non-finite values serialize as JSON `null`
    /// and deserialize back to `f64::INFINITY`.
    #[serde(with = "aicc_serde")]
    pub aicc: f64,
    pub bic: f64,
}

/// Computes AIC, AICc and BIC from the weighted RSS.
///
/// `points` is the number of complex frequencies; each contributes two scalar
/// observations. The Gaussian likelihood constants are dropped because they
/// cancel when comparing models on the same data. The AICc penalty is only
/// defined for `2·points > k + 1`; otherwise it is infinite.
pub fn statistics(points: usize, parameters: usize, rss: f64) -> ModelStatistics {
    statistics_effective(points, parameters, rss, 1.0, false)
}

/// [`statistics`] counting only `fraction` of the `2·points` scalar
/// observations as independent (`n_eff = fraction · n`).
///
/// For errors with serial correlation the Gaussian log-likelihood carries
/// about `n_eff` observations' worth of evidence, so the fit term is
/// `n_eff ln(RSS/n)` and the small-sample correction uses `n_eff`, or the
/// nominal `n` when `nominal_small_sample` is set (QAICc, Burnham and
/// Anderson 2002, §2.5). The penalty per parameter is unchanged; relative to
/// the fit term it grows by `1 / fraction`. `fraction = 1` is the classical
/// criterion, and then the two corrections coincide.
pub fn statistics_effective(
    points: usize,
    parameters: usize,
    rss: f64,
    fraction: f64,
    nominal_small_sample: bool,
) -> ModelStatistics {
    let observations = 2 * points;
    let n = observations as f64;
    let effective = n * fraction.clamp(f64::MIN_POSITIVE, 1.0);
    let correction_sample = if nominal_small_sample { n } else { effective };
    let k = parameters as f64;
    let rss = rss.max(f64::MIN_POSITIVE);
    let aic = effective * (rss / n).ln() + 2.0 * k;
    let bic = effective * (rss / n).ln() + k * effective.ln();
    let denominator = correction_sample - k - 1.0;
    let aicc = if denominator > 0.0 {
        aic + 2.0 * k * (k + 1.0) / denominator
    } else {
        f64::INFINITY
    };
    ModelStatistics {
        observations,
        parameters,
        rss,
        aic,
        aicc,
        bic,
    }
}

/// [`statistics_effective`] when the weights are the inverse standard
/// deviations of the errors (`rss` is the chi-square): the log-likelihood is
/// `-chi2 / 2` up to a constant, so `AIC = f chi2 + 2k` and
/// `BIC = f chi2 + k ln n_eff` with `f = n_eff / n`. The small-sample
/// correction is the same as for an unknown variance.
pub fn statistics_known_variance(
    points: usize,
    parameters: usize,
    chi2: f64,
    fraction: f64,
    nominal_small_sample: bool,
) -> ModelStatistics {
    let observations = 2 * points;
    let n = observations as f64;
    let fraction = fraction.clamp(f64::MIN_POSITIVE, 1.0);
    let effective = n * fraction;
    let correction_sample = if nominal_small_sample { n } else { effective };
    let k = parameters as f64;
    let aic = fraction * chi2 + 2.0 * k;
    let bic = fraction * chi2 + k * effective.ln();
    let denominator = correction_sample - k - 1.0;
    let aicc = if denominator > 0.0 {
        aic + 2.0 * k * (k + 1.0) / denominator
    } else {
        f64::INFINITY
    };
    ModelStatistics {
        observations,
        parameters,
        rss: chi2,
        aic,
        aicc,
        bic,
    }
}

/// A named fit offered to the ranking.
pub struct Candidate<'a> {
    pub name: &'a str,
    pub fit: &'a FitResult,
}

/// Ranked candidate; discarded entries have `weight = 0` and a reason.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct RankedCandidate {
    pub name: String,
    /// Circuit code of the fitted model.
    pub circuit: String,
    pub statistics: ModelStatistics,
    pub relative_rmse: f64,
    pub converged: bool,
    pub identifiable: bool,
    /// Not identifiable, and every undetermined parameter sits on its box
    /// bound: the fit is the boundary solution of the model, where the
    /// element carrying the parameter degenerates (a CPE exponent at 1, a
    /// parallel resistance at its ceiling, a series element at its floor).
    #[serde(default)]
    pub boundary_only: bool,
    /// Largest relative standard error `se / |value|` among the free
    /// parameters; `None` without a covariance.
    #[serde(default)]
    pub worst_relative_error: Option<f64>,
    /// Akaike weight from the AICc differences, normalized among valid entries.
    pub weight: f64,
    /// Reason the candidate was excluded from the ranking.
    pub discarded: Option<String>,
}

/// The Akaike-convention window used by the ranking tests and the
/// `DecisionConfig::min_delta_aicc` default. The shipped tie-break window is
/// `DecisionConfig::DEFAULT_PARSIMONY_DELTA_AICC` (8.0), not this constant;
/// the two thresholds answer different questions (evidence resolution versus
/// selection policy).
pub const PARSIMONY_DELTA_AICC: f64 = 2.0;

/// True when the tie-break may promote `simpler` over `complex`: it keeps
/// at least as many diffusion elements (dropping an inductance, resistance
/// or capacitance stays allowed — the corrosion and `frozen500` gains; a CPE
/// of exponent ½ may become a Warburg element), or the data cannot tell the
/// two fitted models apart ([`diffusion::indistinguishable`]).
///
/// The rule never promotes across an evidenced *diffusion* drop: on the
/// nrel bank the unguarded promotion lifted no-diffusion models over the
/// published 2-arc+Wo1+C3 truth (−17.7 pp top-1). Inside the window the
/// promotions are otherwise unconditional: on `frozen500` those beyond the
/// Akaike tie (ΔAICc 2–8) fix 44 decisions and break 4.
fn diffusion_preserved(simpler: &FitResult, complex: &FitResult) -> bool {
    match (
        diffusion::diffusion_count(&simpler.circuit),
        diffusion::diffusion_count(&complex.circuit),
    ) {
        (Some(simple), Some(rich)) => {
            simple >= rich || diffusion::indistinguishable(simpler, complex)
        }
        _ => false,
    }
}

/// Ranks candidates by AICc.
///
/// Discards clearly-worse non-converged fits, non-finite RSS, fits with too
/// many parameters for AICc, and (optionally) fits with non-identifiable
/// parameters. Akaike weights are computed only among the valid candidates;
/// discarded candidates keep `weight = 0`.
///
/// A non-converged fit that is *better* than every converged fit is kept
/// rankable: on the ill-conditioned real families (overlapping arcs,
/// saturated CPE exponents) the optimizer stops at a boundary optimum that
/// LM cannot certify, and hard-discarding it removed the best available
/// topology from the ranking (docs/DATA.md). Non-converged fits
/// that a converged fit already matches or beats are discarded as before.
///
/// A fit that **stalled** at a stationary point — the optimizer could not
/// reduce the cost any further, but could not certify the convergence —
/// competes like a converged one: it is a candidate optimum, not an
/// incomplete fit. A fit merely *cut* by the
/// iteration cap keeps the treatment above.
pub fn rank_candidates(
    candidates: &[Candidate<'_>],
    require_identifiability: bool,
    parsimony_delta_aicc: f64,
) -> Vec<RankedCandidate> {
    let best_converged = candidates
        .iter()
        .filter(|candidate| candidate.fit.converged && candidate.fit.rss.is_finite())
        .map(|candidate| candidate.fit.relative_rmse)
        .fold(f64::INFINITY, f64::min);
    let mut ranked = candidates
        .iter()
        .map(|candidate| {
            let fit = candidate.fit;
            let identifiable = fit
                .parameters
                .iter()
                .all(|parameter| parameter.identifiable);
            let boundary_only = !identifiable
                && fit
                    .parameters
                    .iter()
                    .all(|parameter| parameter.identifiable || parameter.at_bound);
            let worst_relative_error = fit
                .parameters
                .iter()
                .filter_map(|parameter| {
                    parameter
                        .std_error
                        .map(|se| se / parameter.value.abs().max(f64::MIN_POSITIVE))
                })
                .reduce(f64::max);
            let stats = fit.ranking_statistics();
            let better_than_converged =
                best_converged.is_finite() && fit.relative_rmse < best_converged;
            // A fit that stalled at a stationary point is a candidate optimum,
            // not an incomplete fit: it competes like a converged one.
            let usable = fit.converged || fit.stalled;
            let discarded = if !usable && !better_than_converged {
                Some("did not converge".to_string())
            } else if !fit.rss.is_finite() {
                Some("non-finite RSS".to_string())
            } else if stats.aicc.is_infinite() {
                Some("too many parameters for AICc".to_string())
            } else if require_identifiability && !identifiable {
                Some("non-identifiable parameters".to_string())
            } else {
                None
            };
            RankedCandidate {
                name: candidate.name.to_string(),
                circuit: fit.circuit.clone(),
                statistics: stats,
                relative_rmse: fit.relative_rmse,
                converged: fit.converged,
                identifiable,
                boundary_only,
                worst_relative_error,
                weight: 0.0,
                discarded,
            }
        })
        .collect::<Vec<_>>();

    // The fit of every ranked model, by circuit code.
    let fit_of: HashMap<&str, &FitResult> = candidates
        .iter()
        .map(|candidate| (candidate.fit.circuit.as_str(), candidate.fit))
        .collect();
    ranked.sort_by(|a, b| {
        a.discarded
            .is_some()
            .cmp(&b.discarded.is_some())
            .then(a.statistics.aicc.total_cmp(&b.statistics.aicc))
    });
    // Parsimony tie-break: within the window (the `DecisionConfig`
    // threshold gate D2.3 already uses to adopt simplifications) promote the
    // candidate with fewer parameters — Occam's rule keeps the simpler
    // topology — unless it drops an evidenced diffusion element.
    //
    // The promotion repeats from the promoted candidate until no simpler one
    // qualifies, with the window kept on the AICc of the position's original
    // occupant: a diffusion element the raw winner carries can otherwise
    // reach the top through a submodel whose diffusion term fits nothing
    // (`R0-p(R1,C1)-W1` with the RSS of `R0-p(R1,C1)` over a true `R0-C1`).
    for index in 0..ranked.len() {
        if ranked[index].discarded.is_some() {
            break;
        }
        let window = ranked[index].statistics.aicc + parsimony_delta_aicc;
        loop {
            let current = &ranked[index];
            let mut simplest: Option<usize> = None;
            for (other, candidate) in ranked.iter().enumerate().skip(index + 1) {
                if candidate.discarded.is_some() || candidate.statistics.aicc > window {
                    continue;
                }
                let fewer = candidate.statistics.parameters < current.statistics.parameters;
                let better = simplest.is_none_or(|best| {
                    candidate.statistics.parameters < ranked[best].statistics.parameters
                });
                if fewer
                    && better
                    && match (
                        fit_of.get(candidate.circuit.as_str()),
                        fit_of.get(current.circuit.as_str()),
                    ) {
                        (Some(simpler), Some(complex)) => diffusion_preserved(simpler, complex),
                        _ => false,
                    }
                {
                    simplest = Some(other);
                }
            }
            let Some(other) = simplest else {
                break;
            };
            let candidate = ranked.remove(other);
            ranked.insert(index, candidate);
        }
    }
    // Equivalent-circuit collapse: two candidates that differ only in the order of their series or
    // parallel elements are the same electrical network (`R0-L0-p(...)` and
    // `L0-R0-p(...)`). The candidate library can carry both spellings, so the
    // ranking keeps the best-ranked one and drops the rest. The top-3 and
    // top-5 therefore count distinct topologies, not spellings.
    let mut seen: HashSet<String> = HashSet::new();
    ranked.retain(|candidate| match candidate.circuit.parse::<Circuit>() {
        Ok(circuit) => seen.insert(commutative_signature(&circuit.root)),
        // A code that does not parse keeps its place: dropping it silently
        // would hide a candidate the caller passed in.
        Err(_) => true,
    });
    // The AICc weights are relative among the surviving models.
    let best = ranked
        .iter()
        .filter(|candidate| candidate.discarded.is_none())
        .map(|candidate| candidate.statistics.aicc)
        .fold(f64::INFINITY, f64::min);
    if best.is_finite() {
        let mut sum = 0.0;
        for candidate in &mut ranked {
            if candidate.discarded.is_none() {
                candidate.weight = (-0.5 * (candidate.statistics.aicc - best)).exp();
                sum += candidate.weight;
            }
        }
        if sum > 0.0 {
            for candidate in &mut ranked {
                candidate.weight /= sum;
            }
        }
    }
    ranked
}

#[cfg(test)]
mod nominal_small_sample_tests {
    use super::{statistics_effective, statistics_known_variance};

    #[test]
    fn known_variance_criterion_is_chi_square_plus_penalty() {
        let s = statistics_known_variance(20, 4, 37.0, 1.0, false);
        assert!((s.aic - (37.0 + 8.0)).abs() < 1e-12);
        assert!((s.aicc - (45.0 + 2.0 * 4.0 * 5.0 / 35.0)).abs() < 1e-12);
        // Half the observations independent: half the evidence.
        let h = statistics_known_variance(20, 4, 37.0, 0.5, true);
        assert!((h.aic - (18.5 + 8.0)).abs() < 1e-12);
    }

    #[test]
    fn the_nominal_correction_keeps_a_model_the_effective_one_discards() {
        // 20 points = 40 observations; fraction 0.2 gives n_eff = 8, so a
        // model with 8 parameters has n_eff - k - 1 < 0.
        let effective = statistics_effective(20, 8, 1e-3, 0.2, false);
        let nominal = statistics_effective(20, 8, 1e-3, 0.2, true);
        assert!(effective.aicc.is_infinite());
        assert!(nominal.aicc.is_finite());
        // The likelihood term and the AIC are the same in both.
        assert_eq!(effective.aic, nominal.aic);
    }

    #[test]
    fn at_unit_fraction_the_corrections_coincide() {
        let a = statistics_effective(30, 5, 2e-3, 1.0, false);
        let b = statistics_effective(30, 5, 2e-3, 1.0, true);
        assert_eq!(a.aicc, b.aicc);
    }
}
