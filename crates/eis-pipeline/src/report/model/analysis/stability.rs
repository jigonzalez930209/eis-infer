//! Stability summary of the aggregated Top-K.

use super::aggregate::{AggregatedModel, SeedTransition};
use super::transition::TransitionCause;
use super::SeedEvidence;
use serde::{Deserialize, Serialize};
use std::collections::{BTreeMap, BTreeSet};

/// Stability summary over the seed runs of one spectrum.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Top5StabilitySummary {
    /// Number of stored runs aggregated.
    pub runs: usize,
    /// Number of distinct seed values (a missing seed counts as one value).
    pub unique_seeds: usize,
    pub unique_canonical_models: usize,
    pub unique_classes: usize,
    /// Number of distinct raw top-1 canonical signatures.
    pub unique_top1: usize,
    /// Fraction of seed pairs with the same raw top-1.
    pub pairwise_exact_top1_frequency: Option<f64>,
    /// Fraction of seed pairs with an identical canonical raw Top-K set.
    pub pairwise_exact_set_frequency: Option<f64>,
    /// Most frequent raw top-1; ties break lexicographically.
    pub modal_top1: Option<String>,
    /// `modal top-1 count / runs`.
    pub modal_top1_frequency: Option<f64>,
    /// Most frequent top-1 structural class.
    pub modal_class: Option<String>,
    /// `modal class count / runs`.
    pub modal_class_frequency: Option<f64>,
    /// Number of runs whose top-1 differs from the modal top-1.
    pub top1_changes: usize,
    /// Shannon entropy of the top-1 distribution (nats).
    pub top1_entropy: Option<f64>,
    /// Entropy divided by `ln(unique_top1)`; zero for a single top-1.
    pub top1_normalized_entropy: Option<f64>,
    /// Number of distinct raw candidate-set fingerprints.
    pub unique_fingerprints: usize,
    /// Frequency of the most common candidate-set fingerprint.
    pub modal_fingerprint_frequency: Option<f64>,
    /// Mean pairwise Jaccard of the canonical raw Top-K sets.
    pub mean_jaccard: Option<f64>,
    /// Median pairwise Jaccard of the canonical raw Top-K sets.
    pub median_jaccard: Option<f64>,
    /// Mean pairwise Kendall tau of the common models' raw order.
    pub mean_kendall_tau: Option<f64>,
    /// Median pairwise Kendall tau of the common models' raw order.
    pub median_kendall_tau: Option<f64>,
    /// `unique_classes / unique_canonical_models`.
    pub class_diversity: Option<f64>,
    /// Mean fraction of the raw Top-K that is certified in each run.
    pub certified_top5_coverage: Option<f64>,
    /// Models present in every run's raw Top-K.
    pub top5_members_at_full_frequency: usize,
    /// Counts of the consecutive-seed transition causes.
    pub transition_causes: BTreeMap<String, usize>,
    /// Transitions where at least one stored field changed.
    pub changed_transitions: usize,
    /// Consecutive pairs with no observable outcome change.
    pub no_change_transitions: usize,
    /// `unresolved / changed_transitions`; `None` when nothing changed.
    pub unresolved_rate: Option<f64>,
    /// Number of runs whose winner chain contains an alias-only stage change.
    pub winner_alias_runs: usize,
    /// Counts of the within-run winner-stage transition causes.
    pub winner_transition_causes: BTreeMap<String, usize>,
}

pub(super) fn stability_summary(
    evidence: &[&SeedEvidence],
    models: &[AggregatedModel],
    transitions: &[SeedTransition],
) -> Top5StabilitySummary {
    let runs = evidence.len();
    let unique_seeds = evidence
        .iter()
        .map(|seed| seed.seed)
        .collect::<BTreeSet<_>>()
        .len();
    let top1 = evidence
        .iter()
        .filter_map(|seed| {
            seed.raw_top5
                .models
                .first()
                .map(|model| model.canonical.clone())
        })
        .collect::<Vec<_>>();
    let classes = evidence
        .iter()
        .filter_map(|seed| {
            seed.raw_top5
                .models
                .first()
                .map(|model| model.class.clone())
        })
        .collect::<Vec<_>>();
    let top1_counts = counts(&top1);
    let class_counts = counts(&classes);
    let (modal_top1, modal_top1_count) = modal(&top1_counts);
    let (modal_class, modal_class_count) = modal(&class_counts);
    let top1_entropy = entropy(&top1_counts, top1.len());
    let unique_top1 = top1_counts.len();
    let top1_normalized_entropy = normalize(top1_entropy, unique_top1);
    let fingerprints = evidence
        .iter()
        .map(|seed| seed.fingerprint.raw_hash.clone())
        .collect::<Vec<_>>();
    let fingerprint_counts = counts(&fingerprints);
    let (_, modal_fingerprint_count) = modal(&fingerprint_counts);
    let (jaccards, exact_sets) = pairwise_jaccard(evidence);
    let kendall = pairwise_kendall(evidence);
    let unique_classes = models
        .iter()
        .map(|model| model.class.clone())
        .collect::<BTreeSet<_>>()
        .len();
    let certified_top5_coverage = mean(
        &evidence
            .iter()
            .filter_map(|seed| {
                let models = &seed.raw_top5.models;
                if models.is_empty() {
                    None
                } else {
                    Some(
                        models.iter().filter(|model| model.certified).count() as f64
                            / models.len() as f64,
                    )
                }
            })
            .collect::<Vec<_>>(),
    );
    let mut transition_causes: BTreeMap<String, usize> = BTreeMap::new();
    for transition in transitions {
        *transition_causes
            .entry(transition.cause.as_str().to_string())
            .or_default() += 1;
    }
    let no_change_transitions = transition_causes.get("no_change").copied().unwrap_or(0);
    let unresolved = transition_causes.get("unresolved").copied().unwrap_or(0);
    let changed_transitions = transitions.len().saturating_sub(no_change_transitions);
    let unresolved_rate =
        (changed_transitions > 0).then_some(unresolved as f64 / changed_transitions as f64);
    let mut winner_transition_causes: BTreeMap<String, usize> = BTreeMap::new();
    let mut winner_alias_runs = 0;
    for seed in evidence {
        let mut alias = false;
        for transition in seed.winner_chain.transitions() {
            *winner_transition_causes
                .entry(transition.cause.as_str().to_string())
                .or_default() += 1;
            alias |= transition.cause == TransitionCause::AliasOnly;
        }
        winner_alias_runs += usize::from(alias);
    }
    Top5StabilitySummary {
        runs,
        unique_seeds,
        unique_canonical_models: models.len(),
        unique_classes,
        unique_top1,
        pairwise_exact_top1_frequency: exact_pair_frequency(&top1_counts, runs),
        pairwise_exact_set_frequency: exact_pair_frequency_from_pairs(exact_sets, jaccards.len()),
        modal_top1,
        modal_top1_frequency: modal_top1_count.map(|count| fraction(count, runs)),
        modal_class,
        modal_class_frequency: modal_class_count.map(|count| fraction(count, runs)),
        top1_changes: runs.saturating_sub(modal_top1_count.unwrap_or(0)),
        top1_entropy,
        top1_normalized_entropy,
        unique_fingerprints: fingerprint_counts.len(),
        modal_fingerprint_frequency: modal_fingerprint_count.map(|count| fraction(count, runs)),
        mean_jaccard: mean(&jaccards),
        median_jaccard: median(&jaccards),
        mean_kendall_tau: mean(&kendall),
        median_kendall_tau: median(&kendall),
        class_diversity: (!models.is_empty())
            .then_some(unique_classes as f64 / models.len() as f64),
        certified_top5_coverage,
        top5_members_at_full_frequency: models
            .iter()
            .filter(|model| model.seed_count == runs && runs > 0)
            .count(),
        transition_causes,
        changed_transitions,
        no_change_transitions,
        unresolved_rate,
        winner_alias_runs,
        winner_transition_causes,
    }
}

fn pairwise_kendall(evidence: &[&SeedEvidence]) -> Vec<f64> {
    let rankings = evidence
        .iter()
        .map(|seed| {
            seed.raw_top5
                .models
                .iter()
                .enumerate()
                .map(|(index, model)| (model.canonical.clone(), index as f64))
                .collect::<BTreeMap<_, _>>()
        })
        .collect::<Vec<_>>();
    let mut values = Vec::new();
    for left in 0..rankings.len() {
        for right in (left + 1)..rankings.len() {
            let common = rankings[left]
                .keys()
                .filter(|key| rankings[right].contains_key(*key))
                .cloned()
                .collect::<Vec<_>>();
            if common.len() < 2 {
                continue;
            }
            let mut concordant = 0;
            let mut discordant = 0;
            for first in 0..common.len() {
                for second in (first + 1)..common.len() {
                    let left_delta =
                        rankings[left][&common[first]] - rankings[left][&common[second]];
                    let right_delta =
                        rankings[right][&common[first]] - rankings[right][&common[second]];
                    let sign = left_delta.signum() * right_delta.signum();
                    if sign > 0.0 {
                        concordant += 1;
                    } else if sign < 0.0 {
                        discordant += 1;
                    }
                }
            }
            let total = concordant + discordant;
            if total > 0 {
                values.push((concordant as f64 - discordant as f64) / total as f64);
            }
        }
    }
    values
}

fn pairwise_jaccard(evidence: &[&SeedEvidence]) -> (Vec<f64>, usize) {
    let sets = evidence
        .iter()
        .map(|seed| {
            seed.raw_top5
                .models
                .iter()
                .map(|model| model.canonical.clone())
                .collect::<BTreeSet<_>>()
        })
        .collect::<Vec<_>>();
    let mut values = Vec::new();
    let mut exact = 0;
    for left in 0..sets.len() {
        for right in (left + 1)..sets.len() {
            let union = sets[left].union(&sets[right]).count();
            if union == 0 {
                continue;
            }
            let intersection = sets[left].intersection(&sets[right]).count();
            if intersection == union {
                exact += 1;
            }
            values.push(intersection as f64 / union as f64);
        }
    }
    (values, exact)
}

fn exact_pair_frequency(counts: &BTreeMap<String, usize>, runs: usize) -> Option<f64> {
    if runs < 2 {
        return None;
    }
    let pairs = runs * (runs - 1) / 2;
    let same = counts
        .values()
        .map(|count| count * count.saturating_sub(1) / 2)
        .sum::<usize>();
    Some(same as f64 / pairs as f64)
}

fn exact_pair_frequency_from_pairs(exact: usize, pairs: usize) -> Option<f64> {
    if pairs == 0 {
        None
    } else {
        Some(exact as f64 / pairs as f64)
    }
}

fn counts(values: &[String]) -> BTreeMap<String, usize> {
    let mut counts = BTreeMap::new();
    for value in values {
        *counts.entry(value.clone()).or_default() += 1;
    }
    counts
}

fn modal(counts: &BTreeMap<String, usize>) -> (Option<String>, Option<usize>) {
    counts
        .iter()
        .max_by(|left, right| left.1.cmp(right.1).then_with(|| right.0.cmp(left.0)))
        .map_or((None, None), |(value, count)| {
            (Some(value.clone()), Some(*count))
        })
}

fn entropy(counts: &BTreeMap<String, usize>, total: usize) -> Option<f64> {
    if total == 0 {
        return None;
    }
    let total = total as f64;
    Some(
        counts
            .values()
            .filter(|count| **count > 0)
            .map(|count| {
                let probability = *count as f64 / total;
                -probability * probability.ln()
            })
            .sum(),
    )
}

fn normalize(entropy: Option<f64>, unique: usize) -> Option<f64> {
    let entropy = entropy?;
    if unique <= 1 {
        Some(0.0)
    } else {
        Some(entropy / (unique as f64).ln())
    }
}

pub(super) fn fraction(count: usize, total: usize) -> f64 {
    if total == 0 {
        0.0
    } else {
        count as f64 / total as f64
    }
}

pub(super) fn mean(values: &[f64]) -> Option<f64> {
    if values.is_empty() {
        None
    } else {
        Some(values.iter().sum::<f64>() / values.len() as f64)
    }
}

pub(super) fn median(values: &[f64]) -> Option<f64> {
    if values.is_empty() {
        return None;
    }
    let mut sorted = values.to_vec();
    sorted.sort_by(f64::total_cmp);
    let middle = sorted.len() / 2;
    if sorted.len().is_multiple_of(2) {
        Some((sorted[middle - 1] + sorted[middle]) / 2.0)
    } else {
        Some(sorted[middle])
    }
}
