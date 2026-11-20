//! Feature consensus across the competitive set.

use super::SeedEvidence;
use crate::report::model::RankedModel;
use eis_core::{has_leading_series_resistance, Circuit, ElementKind, Node};
use serde::{Deserialize, Serialize};
use std::collections::{BTreeMap, BTreeSet};

/// Presence of one feature across the unique competitive models and seeds.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct FeatureConsensusEntry {
    /// Stable feature label (`series_resistance`, `branches:2`, `class:...`).
    pub feature: String,
    /// Number of unique models that contain the feature.
    pub models: usize,
    /// `models / unique_models`.
    pub model_fraction: f64,
    /// Number of seeds whose raw Top-K contains at least one such model.
    pub seeds: usize,
    /// `seeds / total_seeds`.
    pub seed_fraction: f64,
}

/// Descriptive consensus over the Top-K competitive models.
///
/// The object summarizes shared and disputed **features**, never averaged
/// parameters. A shared feature is present in every unique competitive model;
/// a disputed feature is present in at least one but not all.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Top5FeatureConsensus {
    pub models: usize,
    pub seeds: usize,
    pub features: Vec<FeatureConsensusEntry>,
    pub shared_features: Vec<String>,
    pub disputed_features: Vec<String>,
    /// Number of unique models per structural class.
    pub class_counts: BTreeMap<String, usize>,
    /// Number of unique models per number of parallel branches.
    pub branch_counts: BTreeMap<usize, usize>,
}

impl Top5FeatureConsensus {
    /// Builds the consensus from seed evidence and the Top-K cutoff.
    ///
    /// Models are deduplicated by canonical signature. Seed counts use the
    /// union of features inside each seed's raw Top-K, so a feature present in
    /// two alternatives of the same seed counts once for that seed.
    pub fn from_evidence(evidence: &[SeedEvidence], k: usize) -> Self {
        let refs = evidence.iter().collect::<Vec<_>>();
        Self::from_seed_refs(&refs, k)
    }

    /// Builds the consensus from borrowed seed evidence.
    pub(crate) fn from_seed_refs(evidence: &[&SeedEvidence], k: usize) -> Self {
        let mut unique: BTreeMap<String, &RankedModel> = BTreeMap::new();
        for seed in evidence {
            for model in seed.raw_top5.models.iter().take(k) {
                unique.entry(model.canonical.clone()).or_insert(model);
            }
        }
        let model_count = unique.len();
        let mut feature_models: BTreeMap<String, usize> = BTreeMap::new();
        let mut class_counts: BTreeMap<String, usize> = BTreeMap::new();
        let mut branch_counts: BTreeMap<usize, usize> = BTreeMap::new();
        let mut model_features: BTreeMap<String, BTreeSet<String>> = BTreeMap::new();
        for (canonical, model) in &unique {
            let features = features_of(model);
            *class_counts.entry(model.class.clone()).or_default() += 1;
            if let Some(branches) = branch_count(&features) {
                *branch_counts.entry(branches).or_default() += 1;
            }
            for feature in &features {
                *feature_models.entry(feature.clone()).or_default() += 1;
            }
            model_features.insert(canonical.clone(), features);
        }
        let mut seed_features: BTreeMap<String, usize> = BTreeMap::new();
        for seed in evidence {
            let mut union = BTreeSet::new();
            for model in seed.raw_top5.models.iter().take(k) {
                if let Some(features) = model_features.get(&model.canonical) {
                    union.extend(features.iter().cloned());
                }
            }
            for feature in union {
                *seed_features.entry(feature).or_default() += 1;
            }
        }
        let total_seeds = evidence.len();
        let mut features = feature_models
            .into_iter()
            .map(|(feature, models)| {
                let seeds = seed_features.get(&feature).copied().unwrap_or(0);
                FeatureConsensusEntry {
                    feature,
                    models,
                    model_fraction: fraction(models, model_count),
                    seeds,
                    seed_fraction: fraction(seeds, total_seeds),
                }
            })
            .collect::<Vec<_>>();
        features.sort_by(|left, right| {
            right
                .models
                .cmp(&left.models)
                .then_with(|| right.seeds.cmp(&left.seeds))
                .then_with(|| left.feature.cmp(&right.feature))
        });
        let shared_features = features
            .iter()
            .filter(|entry| model_count > 0 && entry.models == model_count)
            .map(|entry| entry.feature.clone())
            .collect();
        let disputed_features = features
            .iter()
            .filter(|entry| model_count > 1 && entry.models < model_count)
            .map(|entry| entry.feature.clone())
            .collect();
        Self {
            models: model_count,
            seeds: total_seeds,
            features,
            shared_features,
            disputed_features,
            class_counts,
            branch_counts,
        }
    }
}

fn fraction(count: usize, total: usize) -> f64 {
    if total == 0 {
        0.0
    } else {
        count as f64 / total as f64
    }
}

fn branch_count(features: &BTreeSet<String>) -> Option<usize> {
    features.iter().find_map(|feature| {
        feature
            .strip_prefix("branches:")
            .and_then(|value| value.parse().ok())
    })
}

/// Features of one model. Structural counts are read from the circuit; the
/// stored element counters are the fallback when the code does not parse.
fn features_of(model: &RankedModel) -> BTreeSet<String> {
    let mut features = BTreeSet::new();
    features.insert(format!("class:{}", model.class));
    let Ok(circuit) = model.circuit.parse::<Circuit>() else {
        let branches = model.circuit.matches("p(").count();
        features.insert(format!("branches:{branches}"));
        if model.cpe_elements > 0 {
            features.insert("cpe".to_string());
        }
        if model.diffusion_elements > 0 {
            features.insert("diffusion".to_string());
        }
        if model.inductance_elements > 0 {
            features.insert("inductance".to_string());
        }
        return features;
    };
    if has_leading_series_resistance(&circuit) {
        features.insert("series_resistance".to_string());
    }
    let mut branches = 0;
    let mut cpe = false;
    let mut capacitance = false;
    let mut diffusion = false;
    let mut gerischer = false;
    let mut inductance = false;
    walk(
        &circuit.root,
        &mut branches,
        &mut cpe,
        &mut capacitance,
        &mut diffusion,
        &mut gerischer,
        &mut inductance,
    );
    features.insert(format!("branches:{branches}"));
    features.insert(format!("elements:{}", circuit.elements().len()));
    if cpe {
        features.insert("cpe".to_string());
    }
    if capacitance {
        features.insert("ideal_capacitance".to_string());
    }
    if diffusion {
        features.insert("diffusion".to_string());
    }
    if gerischer {
        features.insert("diffusion:gerischer".to_string());
    }
    if inductance {
        features.insert("inductance".to_string());
    }
    features
}

#[allow(clippy::too_many_arguments)]
fn walk(
    node: &Node,
    branches: &mut usize,
    cpe: &mut bool,
    capacitance: &mut bool,
    diffusion: &mut bool,
    gerischer: &mut bool,
    inductance: &mut bool,
) {
    match node {
        Node::Element(element) => match element.kind {
            ElementKind::Cpe => *cpe = true,
            ElementKind::C => *capacitance = true,
            ElementKind::Gerischer
            | ElementKind::GerischerFractal
            | ElementKind::GerischerFinite => {
                *diffusion = true;
                *gerischer = true;
            }
            kind if kind.is_diffusion() => *diffusion = true,
            ElementKind::L | ElementKind::InductorAnomalous => *inductance = true,
            _ => {}
        },
        Node::Series(children) => {
            for child in children {
                walk(
                    child,
                    branches,
                    cpe,
                    capacitance,
                    diffusion,
                    gerischer,
                    inductance,
                );
            }
        }
        Node::Parallel(children) => {
            *branches += 1;
            for child in children {
                walk(
                    child,
                    branches,
                    cpe,
                    capacitance,
                    diffusion,
                    gerischer,
                    inductance,
                );
            }
        }
    }
}
