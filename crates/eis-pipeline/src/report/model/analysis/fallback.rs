//! Reconstruction of the Top-K views from a the result contract ranking.
//!
//! Reports written before the Top-5 contract was added carry the complete
//! `ranking.entries` list but an empty (or absent) `raw_top5`. This module
//! rebuilds the same views from the stored entries without refitting, so the
//! native aggregate can read historical campaign reports.

use super::super::{RankedModel, RankingEntry, RankingResult, TopKModels};
use super::fingerprint::canonical_signature;
use eis_core::{equivalence_signature, Circuit, ElementKind};

/// Rebuilds the raw and policy Top-K views from stored ranking entries.
///
/// The raw view keeps the stored order, removes canonical aliases and never
/// pads. The policy view places the selected circuit first and then preserves
/// the raw order. `selected` is matched against the circuit code first and
/// against the name second.
pub fn reconstruct_top5_from_ranking(
    ranking: &RankingResult,
    selected: Option<&str>,
    k: usize,
) -> (TopKModels, TopKModels) {
    let k = k.max(1);
    let mut raw_models = Vec::new();
    let mut seen = std::collections::BTreeSet::new();
    for entry in &ranking.entries {
        if entry.discarded.is_some() {
            continue;
        }
        let model = ranked_model(entry, raw_models.len() + 1, 0, "raw_order");
        if !seen.insert(model.canonical.clone()) {
            continue;
        }
        raw_models.push(model);
        if raw_models.len() == k {
            break;
        }
    }
    let raw_top5 = TopKModels {
        k,
        truncated: raw_models.len() < k,
        models: raw_models.clone(),
    };
    let mut policy_models = Vec::new();
    if let Some(selected) = selected {
        let selected_canonical = canonical_signature(selected);
        if let Some(mut model) = raw_models
            .iter()
            .find(|model| model.canonical == selected_canonical)
            .cloned()
            .or_else(|| {
                ranking
                    .entries
                    .iter()
                    .find(|entry| {
                        entry.discarded.is_none()
                            && (entry.circuit == selected
                                || canonical_signature(&entry.circuit) == selected_canonical)
                    })
                    .map(|entry| ranked_model(entry, 0, 0, "selected_from_outside_raw_top5"))
            })
        {
            model.rank_policy = 1;
            model.policy_reason = "selected".to_string();
            policy_models.push(model);
        }
    }
    for mut model in raw_models {
        if policy_models
            .first()
            .is_some_and(|selected| selected.canonical == model.canonical)
        {
            continue;
        }
        model.rank_policy = policy_models.len() + 1;
        model.policy_reason = "raw_order".to_string();
        policy_models.push(model);
        if policy_models.len() == k {
            break;
        }
    }
    let policy_top5 = TopKModels {
        k,
        truncated: policy_models.len() < k,
        models: policy_models,
    };
    (raw_top5, policy_top5)
}

fn ranked_model(
    entry: &RankingEntry,
    rank_raw: usize,
    rank_policy: usize,
    policy_reason: &str,
) -> RankedModel {
    let canonical = canonical_signature(&entry.circuit);
    let class = entry
        .circuit
        .parse::<Circuit>()
        .map(|circuit| equivalence_signature(&circuit.root))
        .unwrap_or_else(|_| entry.circuit.clone());
    let (diffusion, inductance, cpe) = element_counts(&entry.circuit);
    RankedModel {
        rank_raw,
        rank_policy,
        name: entry.name.clone(),
        circuit: entry.circuit.clone(),
        canonical,
        class,
        sources: Vec::new(),
        parameters: entry.parameters,
        rss: None,
        relative_rmse: entry.relative_rmse,
        aic: None,
        aicc: entry.aicc,
        bic: None,
        delta_aicc: entry.delta_aicc,
        weight: entry.weight,
        certified: entry.converged,
        identifiable: entry.identifiable,
        boundary_only: false,
        worst_relative_error: entry.worst_relative_error,
        discarded: entry.discarded.clone(),
        diffusion_elements: diffusion,
        inductance_elements: inductance,
        cpe_elements: cpe,
        policy_reason: policy_reason.to_string(),
    }
}

fn element_counts(code: &str) -> (usize, usize, usize) {
    let Ok(circuit) = code.parse::<Circuit>() else {
        return (0, 0, 0);
    };
    let mut diffusion = 0;
    let mut inductance = 0;
    let mut cpe = 0;
    for element in circuit.elements() {
        match element.kind {
            kind if kind.is_diffusion() => diffusion += 1,
            ElementKind::L | ElementKind::InductorAnomalous => inductance += 1,
            ElementKind::Cpe => cpe += 1,
            ElementKind::R | ElementKind::C => {}
            _ => {}
        }
    }
    (diffusion, inductance, cpe)
}
