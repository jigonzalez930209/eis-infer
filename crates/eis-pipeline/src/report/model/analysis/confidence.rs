//! Descriptive confidence set over the stored raw Top-K.
//!
//! The set is deliberately **not calibrated**. It applies an explicit,
//! auditable window and, when a seed aggregate is supplied, a minimum seed
//! frequency. The risk–coverage campaign found no operating point that
//! calibrates topology and prediction simultaneously, so `calibrated` is
//! always false.

use super::AggregatedTop5;
use crate::report::model::{RankingResult, ResultSchema};
use serde::{Deserialize, Serialize};
use std::collections::BTreeSet;

/// Explicit criteria of one descriptive confidence set.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ConfidenceCriteria {
    /// Maximum ΔAICc against the best raw model.
    pub delta_aicc_window: f64,
    /// Optional minimum seed frequency when an aggregate is supplied.
    pub min_seed_frequency: Option<f64>,
    /// Keep only certified models.
    pub require_certified: bool,
    /// Keep only locally identifiable models. Off by default because the local
    /// flag has low specificity against the bootstrap.
    pub require_identifiable: bool,
    /// Consider only the raw Top-K.
    pub require_top5: bool,
}

impl Default for ConfidenceCriteria {
    fn default() -> Self {
        Self {
            delta_aicc_window: 8.0,
            min_seed_frequency: None,
            require_certified: true,
            require_identifiable: false,
            require_top5: true,
        }
    }
}

/// One model inside or outside the confidence set, with its reason codes.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ConfidenceMember {
    pub circuit: String,
    pub canonical: String,
    pub class: String,
    pub delta_aicc: Option<f64>,
    pub weight: Option<f64>,
    /// Seed frequency when an aggregate was supplied.
    pub seed_frequency: Option<f64>,
    pub certified: bool,
    pub identifiable: bool,
    /// The stored decision marked the model as response-equivalent.
    pub response_equivalent: bool,
    pub reasons: Vec<String>,
    pub warnings: Vec<String>,
}

/// Descriptive confidence set of one spectrum.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ConfidenceSet {
    pub spectrum_id: String,
    pub criteria: ConfidenceCriteria,
    pub members: Vec<ConfidenceMember>,
    pub excluded: Vec<ConfidenceMember>,
    /// Always false: no calibrated operating point is frozen.
    pub calibrated: bool,
    pub note: String,
}

impl ConfidenceSet {
    /// Builds the set from a stored the result contract report and an optional seed aggregate.
    ///
    /// A model is a member when it is in the raw Top-K, its ΔAICc is within the
    /// window, it is certified when required, it is identifiable when
    /// required, and its seed frequency meets the minimum when an aggregate is
    /// supplied. The function never refits.
    pub fn from_report(
        report: &ResultSchema,
        aggregate: Option<&AggregatedTop5>,
        criteria: ConfidenceCriteria,
    ) -> Self {
        let equivalents = report
            .decision
            .equivalent_variants
            .iter()
            .cloned()
            .collect::<BTreeSet<_>>();
        Self::from_ranking_with_equivalents(
            &report.spectrum_id,
            &report.ranking,
            aggregate,
            criteria,
            &equivalents,
        )
    }

    /// Builds the set from a stored ranking.
    ///
    /// This is the report-independent core used by [`Self::from_report`]; it
    /// is public so an offline analysis can apply the same criteria to a
    /// ranking it reconstructed itself. Response equivalence is empty here;
    /// use [`Self::from_ranking_with_equivalents`] when the decision block is
    /// available.
    pub fn from_ranking(
        spectrum_id: &str,
        ranking: &RankingResult,
        aggregate: Option<&AggregatedTop5>,
        criteria: ConfidenceCriteria,
    ) -> Self {
        Self::from_ranking_with_equivalents(
            spectrum_id,
            ranking,
            aggregate,
            criteria,
            &BTreeSet::new(),
        )
    }

    /// Builds the set and marks the decision's response-equivalent variants.
    ///
    /// `equivalents` accepts circuit codes, candidate names or canonical
    /// signatures; a model is marked when any of the three matches.
    pub fn from_ranking_with_equivalents(
        spectrum_id: &str,
        ranking: &RankingResult,
        aggregate: Option<&AggregatedTop5>,
        criteria: ConfidenceCriteria,
        equivalents: &BTreeSet<String>,
    ) -> Self {
        let frequencies = aggregate.map(|aggregate| {
            aggregate
                .models
                .iter()
                .map(|model| (model.canonical.clone(), model.frequency))
                .collect::<std::collections::BTreeMap<_, _>>()
        });
        let raw = if ranking.raw_top5.models.is_empty() {
            ranking
                .entries
                .iter()
                .filter(|entry| entry.discarded.is_none())
                .take(5)
                .map(|entry| {
                    let canonical = entry
                        .circuit
                        .parse::<eis_core::Circuit>()
                        .map(|circuit| eis_core::commutative_signature(&circuit.root))
                        .unwrap_or_else(|_| entry.circuit.clone());
                    (
                        entry.circuit.clone(),
                        entry.name.clone(),
                        canonical,
                        entry.aicc,
                        entry.weight,
                        entry.converged,
                        entry.identifiable,
                    )
                })
                .collect::<Vec<_>>()
        } else {
            ranking
                .raw_top5
                .models
                .iter()
                .map(|model| {
                    (
                        model.circuit.clone(),
                        model.name.clone(),
                        model.canonical.clone(),
                        model.aicc,
                        model.weight,
                        model.certified,
                        model.identifiable,
                    )
                })
                .collect::<Vec<_>>()
        };
        let leader = raw
            .iter()
            .filter_map(|(_, _, _, aicc, _, _, _)| *aicc)
            .filter(|value| value.is_finite())
            .fold(f64::INFINITY, f64::min);
        let mut members = Vec::new();
        let mut excluded = Vec::new();
        for (circuit, name, canonical, aicc, weight, certified, identifiable) in raw {
            let response_equivalent = equivalents.contains(&circuit)
                || equivalents.contains(&name)
                || equivalents.contains(&canonical);
            let delta = aicc
                .filter(|value| value.is_finite())
                .map(|value| value - leader);
            let frequency = frequencies
                .as_ref()
                .and_then(|frequencies| frequencies.get(&canonical).copied());
            let mut reasons = Vec::new();
            let mut warnings = Vec::new();
            let mut accepted = true;
            if criteria.require_top5 {
                reasons.push("raw_top5".to_string());
            }
            match delta {
                Some(delta) if delta <= criteria.delta_aicc_window + 1e-12 => {
                    reasons.push("within_delta_aicc_window".to_string())
                }
                Some(_) => {
                    accepted = false;
                    reasons.push("outside_delta_aicc_window".to_string());
                }
                None => {
                    accepted = false;
                    reasons.push("missing_aicc".to_string());
                }
            }
            if criteria.require_certified {
                if certified {
                    reasons.push("certified".to_string());
                } else {
                    accepted = false;
                    reasons.push("uncertified".to_string());
                }
            }
            if criteria.require_identifiable {
                if identifiable {
                    reasons.push("identifiable".to_string());
                } else {
                    accepted = false;
                    reasons.push("not_identifiable".to_string());
                }
            } else if !identifiable {
                warnings.push("identifiability_warning".to_string());
            }
            if let Some(minimum) = criteria.min_seed_frequency {
                match frequency {
                    Some(value) if value >= minimum => {
                        reasons.push("seed_frequency".to_string());
                    }
                    Some(_) => {
                        accepted = false;
                        reasons.push("below_seed_frequency".to_string());
                    }
                    None => {
                        accepted = false;
                        reasons.push("missing_seed_frequency".to_string());
                    }
                }
            }
            if response_equivalent {
                reasons.push("response_equivalent".to_string());
            }
            let class = class_of(ranking, &circuit);
            let member = ConfidenceMember {
                circuit,
                canonical,
                class,
                delta_aicc: delta,
                weight,
                seed_frequency: frequency,
                certified,
                identifiable,
                response_equivalent,
                reasons,
                warnings,
            };
            if accepted {
                members.push(member);
            } else {
                excluded.push(member);
            }
        }
        members.sort_by(|left, right| {
            left.delta_aicc
                .unwrap_or(f64::INFINITY)
                .total_cmp(&right.delta_aicc.unwrap_or(f64::INFINITY))
                .then_with(|| left.canonical.cmp(&right.canonical))
        });
        Self {
            spectrum_id: spectrum_id.to_string(),
            criteria,
            members,
            excluded,
            calibrated: false,
            note: "Descriptive set; no calibrated operating point is frozen. The risk–coverage campaign found no score that calibrates topology and prediction simultaneously.".to_string(),
        }
    }
}

fn class_of(ranking: &RankingResult, circuit: &str) -> String {
    ranking
        .raw_top5
        .models
        .iter()
        .find(|model| model.circuit == circuit)
        .map(|model| model.class.clone())
        .or_else(|| {
            circuit
                .parse::<eis_core::Circuit>()
                .ok()
                .map(|parsed| eis_core::equivalence_signature(&parsed.root))
        })
        .unwrap_or_else(|| circuit.to_string())
}
