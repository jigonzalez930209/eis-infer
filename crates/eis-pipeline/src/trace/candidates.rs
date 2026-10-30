//! The candidate table of the trace: generation order, source tiers, fit
//! outcome, rank and the equivalence-collapse survivor.

use super::TraceCandidate;
use crate::candidates::Candidate;
use crate::report::AnalysisReport;
use eis_core::canonical::commutative_signature;
use eis_fit::fitting::FitResult;
use eis_fit::stats::RankedCandidate;
use std::collections::HashMap;

pub(super) fn candidate_table(
    report: &AnalysisReport,
    candidates: &[Candidate],
    fits: &[Option<FitResult>],
) -> Vec<TraceCandidate> {
    let ranked_by_circuit: HashMap<&str, (usize, &RankedCandidate)> = report
        .ranked
        .iter()
        .enumerate()
        .map(|(index, entry)| (entry.circuit.as_str(), (index + 1, entry)))
        .collect();
    let mut survivor_by_signature: HashMap<String, String> = HashMap::new();
    for entry in &report.ranked {
        if let Ok(circuit) = entry.circuit.parse::<eis_core::Circuit>() {
            survivor_by_signature
                .entry(commutative_signature(&circuit.root))
                .or_insert_with(|| entry.name.clone());
        }
    }
    candidates
        .iter()
        .enumerate()
        .map(|(index, candidate)| {
            let fit = fits.get(index).and_then(|fit| fit.as_ref());
            let ranked = ranked_by_circuit.get(candidate.circuit.code.as_str());
            let collapsed_into = if ranked.is_none() && fit.is_some() {
                survivor_by_signature
                    .get(&commutative_signature(&candidate.circuit.root))
                    .cloned()
            } else {
                None
            };
            let at_bound = fit
                .map(|fit| {
                    fit.parameters
                        .iter()
                        .filter(|parameter| parameter.at_bound)
                        .map(|parameter| parameter.name.clone())
                        .collect()
                })
                .unwrap_or_default();
            let correlated = fit
                .map(|fit| {
                    fit.parameters
                        .iter()
                        .flat_map(|parameter| parameter.correlated_with.iter().cloned())
                        .collect()
                })
                .unwrap_or_default();
            let leader = report
                .ranked
                .iter()
                .find(|entry| entry.discarded.is_none())
                .map(|entry| entry.statistics.aicc)
                .unwrap_or(f64::INFINITY);
            TraceCandidate {
                name: candidate.name.clone(),
                circuit: candidate.circuit.code.clone(),
                sources: candidate.sources.clone(),
                rank: ranked.map(|(position, _)| *position),
                aicc: ranked.map(|(_, entry)| entry.statistics.aicc),
                delta_aicc: ranked.map(|(_, entry)| entry.statistics.aicc - leader),
                weight: ranked.map(|(_, entry)| entry.weight),
                relative_rmse: ranked.map(|(_, entry)| entry.relative_rmse),
                parameters: fit
                    .map(|fit| fit.parameters.len())
                    .or_else(|| ranked.map(|(_, entry)| entry.statistics.parameters)),
                converged: fit.map(|fit| fit.converged),
                stalled: fit.map(|fit| fit.stalled),
                identifiable: ranked
                    .map(|(_, entry)| entry.identifiable)
                    .or_else(|| fit.map(|fit| fit.parameters.iter().all(|p| p.identifiable))),
                discarded: ranked
                    .and_then(|(_, entry)| entry.discarded.clone())
                    .or_else(|| fit.is_none().then(|| "fit failed".to_string())),
                collapsed_into,
                at_bound,
                correlated,
            }
        })
        .collect()
}
