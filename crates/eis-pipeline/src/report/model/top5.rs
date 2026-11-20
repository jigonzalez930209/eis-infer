//! Top-K reconstruction from the legacy report ranking.
//!
//! The raw list is the AICc order before policy; the policy list moves the
//! selected model first and keeps the remaining raw order. Exact duplicates
//! and canonical aliases are removed, and fewer than five survivors are
//! returned without padding.

use super::{canonical_candidate, RankedModel, TopKModels};
use crate::report::AnalysisReport;
use eis_core::{commutative_signature, equivalence_signature, Circuit, ElementKind};
use eis_fit::stats::RankedCandidate;
use std::collections::HashSet;

fn finite(value: f64) -> Option<f64> {
    value.is_finite().then_some(value)
}

fn candidate_features(code: &str) -> (String, String, usize, usize, usize) {
    let Ok(circuit) = code.parse::<Circuit>() else {
        return (code.to_string(), "unknown".to_string(), 0, 0, 0);
    };
    let canonical = commutative_signature(&circuit.root);
    let class = equivalence_signature(&circuit.root);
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
    (canonical, class, diffusion, inductance, cpe)
}

fn candidate_model(
    entry: &RankedCandidate,
    rank_raw: usize,
    rank_policy: usize,
    delta_aicc: Option<f64>,
    policy_reason: &str,
) -> RankedModel {
    let (canonical, class, diffusion, inductance, cpe) = candidate_features(&entry.circuit);
    RankedModel {
        rank_raw,
        rank_policy,
        name: entry.name.clone(),
        circuit: entry.circuit.clone(),
        canonical,
        class,
        sources: Vec::new(),
        parameters: entry.statistics.parameters,
        rss: finite(entry.statistics.rss),
        relative_rmse: finite(entry.relative_rmse),
        aic: finite(entry.statistics.aic),
        aicc: finite(entry.statistics.aicc),
        bic: finite(entry.statistics.bic),
        delta_aicc,
        weight: finite(entry.weight),
        certified: entry.converged && entry.discarded.is_none(),
        identifiable: entry.identifiable,
        boundary_only: entry.boundary_only,
        worst_relative_error: entry.worst_relative_error,
        discarded: entry.discarded.clone(),
        diffusion_elements: diffusion,
        inductance_elements: inductance,
        cpe_elements: cpe,
        policy_reason: policy_reason.to_string(),
    }
}

pub(super) fn top_five(report: &AnalysisReport) -> (TopKModels, TopKModels) {
    // The raw view is the AICc order *before* the parsimony/decision policy:
    // `report.ranked` is already in policy order, so sort a copy by AICc.
    let mut raw_entries = report
        .ranked
        .iter()
        .filter(|entry| entry.converged && entry.discarded.is_none())
        .collect::<Vec<_>>();
    raw_entries.sort_by(|left, right| {
        left.statistics
            .aicc
            .total_cmp(&right.statistics.aicc)
            .then_with(|| left.name.cmp(&right.name))
    });
    let leader = raw_entries
        .first()
        .map(|entry| entry.statistics.aicc)
        .unwrap_or(f64::INFINITY);
    let mut raw_models = Vec::new();
    let mut seen = HashSet::new();
    for entry in raw_entries {
        let canonical = canonical_candidate(&entry.circuit);
        if !seen.insert(canonical) {
            continue;
        }
        let delta = if entry.statistics.aicc.is_finite() && leader.is_finite() {
            Some(entry.statistics.aicc - leader)
        } else {
            None
        };
        raw_models.push(candidate_model(
            entry,
            raw_models.len() + 1,
            0,
            delta,
            "raw_aicc_order",
        ));
        if raw_models.len() == 5 {
            break;
        }
    }
    let raw_top5 = TopKModels {
        k: 5,
        truncated: raw_models.len() < 5,
        models: raw_models.clone(),
    };
    let selected = report
        .decision
        .selected_circuit
        .clone()
        .or_else(|| report.decision.selected.clone());
    let mut policy_models = Vec::new();
    if let Some(selected) = selected.as_deref() {
        let selected_canonical = canonical_candidate(selected);
        let existing = raw_models
            .iter()
            .find(|model| model.canonical == selected_canonical)
            .cloned();
        let model = existing.or_else(|| {
            report
                .ranked
                .iter()
                .find(|entry| entry.circuit == selected)
                .map(|entry| candidate_model(entry, 0, 0, None, "selected_from_outside_raw_top5"))
        });
        if let Some(mut model) = model {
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
        if policy_models.len() == 5 {
            break;
        }
    }
    let policy_top5 = TopKModels {
        k: 5,
        truncated: policy_models.len() < 5,
        models: policy_models,
    };
    (raw_top5, policy_top5)
}
