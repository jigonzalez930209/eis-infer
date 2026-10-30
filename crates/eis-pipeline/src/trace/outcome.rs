//! The outcome stages of the trace: ranking, decision, experimental design,
//! reference comparison, uncertainty and the ML proposal.

use super::{decision, evidence, stage, TraceCandidate, TraceStage};
use crate::report::AnalysisReport;

pub(super) fn ranking_stage(
    report: &AnalysisReport,
    table: &[TraceCandidate],
) -> Option<TraceStage> {
    let valid = report
        .ranked
        .iter()
        .filter(|entry| entry.discarded.is_none())
        .collect::<Vec<_>>();
    if valid.is_empty() {
        return Some(stage(
            "ranking",
            "rejected",
            "no valid candidate entered the ranking",
            vec![decision(
                "empty ranking",
                "every candidate was discarded by convergence, finiteness, AICc or identifiability",
                Vec::new(),
                Vec::new(),
            )],
        ));
    }
    let best = valid[0];
    let mut decisions = vec![decision(
        format!("AICc order over {} valid candidate(s)", valid.len()),
        "AICc = n·ln(RSS/n) + 2k + 2k(k+1)/(n−k−1); the parsimony window then promotes a simpler model inside 8.0 ΔAICc",
        Vec::new(),
        vec![
            evidence("best", &best.name),
            evidence("best_circuit", &best.circuit),
            evidence("aicc", format!("{:.2}", best.statistics.aicc)),
            evidence("weight", format!("{:.3}", best.weight)),
            evidence("relative_rmse", format!("{:.4}", best.relative_rmse)),
            evidence("parameters", best.statistics.parameters),
            evidence("identifiable", best.identifiable),
        ],
    )];
    // Parsimony promotions: the final order differs from the AICc order.
    let mut aicc_order = valid.clone();
    aicc_order.sort_by(|a, b| a.statistics.aicc.total_cmp(&b.statistics.aicc));
    for (position, entry) in valid.iter().enumerate() {
        let displaced = aicc_order[position];
        if displaced.circuit == entry.circuit {
            continue;
        }
        let window = entry.statistics.aicc - displaced.statistics.aicc;
        if entry.statistics.parameters < displaced.statistics.parameters && window <= 8.0 {
            decisions.push(decision(
                format!("parsimony promoted `{}`", entry.name),
                format!(
                    "`{}` ({} parameters) precedes `{}` ({} parameters) although its AICc is {:.2} higher: inside the 8.0 window the simpler model is preferred",
                    entry.name,
                    entry.statistics.parameters,
                    displaced.name,
                    displaced.statistics.parameters,
                    window
                ),
                vec![displaced.name.clone()],
                vec![
                    evidence("delta_aicc", format!("{:.2}", window)),
                    evidence("window", "8.0"),
                ],
            ));
        }
    }
    let collapsed = table
        .iter()
        .filter(|candidate| candidate.collapsed_into.is_some())
        .count();
    if collapsed > 0 {
        let names = table
            .iter()
            .filter_map(|candidate| {
                candidate
                    .collapsed_into
                    .as_ref()
                    .map(|survivor| format!("{} → {}", candidate.name, survivor))
            })
            .collect::<Vec<_>>();
        decisions.push(decision(
            "equivalence collapse",
            "candidates that share the commutative structural signature are the same network; only the best-ranked spelling remains",
            names.clone(),
            vec![
                evidence("collapsed", collapsed),
                evidence("survivors", valid.len()),
            ],
        ));
    }
    let discarded = report
        .ranked
        .iter()
        .filter(|entry| entry.discarded.is_some())
        .count();
    if discarded > 0 {
        decisions.push(decision(
            "discarded candidates",
            "a non-converged fit with a worse residual, a non-finite RSS, an undefined AICc or a non-identifiable model does not compete; the reason travels with the row",
            Vec::new(),
            vec![evidence("discarded", discarded)],
        ));
    }
    Some(stage(
        "ranking",
        "ok",
        format!(
            "{} valid candidate(s); leader `{}` at AICc {:.2}",
            valid.len(),
            best.name,
            best.statistics.aicc
        ),
        decisions,
    ))
}

pub(super) fn decision_stage(report: &AnalysisReport) -> Option<TraceStage> {
    let verdict = &report.decision;
    let status = match verdict.status {
        eis_fit::DecisionStatus::Valid => "ok",
        eis_fit::DecisionStatus::Qualified => "warning",
        eis_fit::DecisionStatus::Rejected => "rejected",
    };
    let mut decisions = vec![decision(
        format!("decision {:?}", verdict.status),
        verdict.reason.clone().unwrap_or_else(|| {
            "the leading identifiable candidate is inside the acceptance threshold".to_string()
        }),
        vec!["abstain".to_string(), "answer with the leader".to_string()],
        vec![
            evidence("status", format!("{:?}", verdict.status)),
            evidence("abstain", verdict.abstain),
            evidence("selected", verdict.selected.as_deref().unwrap_or("—")),
            evidence(
                "selected_circuit",
                verdict.selected_circuit.as_deref().unwrap_or("—"),
            ),
            evidence("evidence_band", format!("{:?}", verdict.evidence_band)),
        ],
    )];
    for warning in &verdict.warnings {
        decisions.push(decision(
            "metrological warning",
            warning,
            Vec::new(),
            Vec::new(),
        ));
    }
    for action in &verdict.recommended_actions {
        decisions.push(decision(
            "recommended action",
            action,
            Vec::new(),
            Vec::new(),
        ));
    }
    Some(stage(
        "decision",
        status,
        format!(
            "{:?}{}",
            verdict.status,
            verdict
                .selected
                .as_ref()
                .map(|selected| format!("; selected `{selected}`"))
                .unwrap_or_default()
        ),
        decisions,
    ))
}

pub(super) fn design_stage(report: &AnalysisReport) -> Option<TraceStage> {
    let verdict = &report.decision;
    if verdict.evidence_band.is_none()
        && verdict.frequency_directive.is_none()
        && verdict.active_frequencies.is_empty()
    {
        return None;
    }
    let mut decisions = Vec::new();
    if let Some(band) = verdict.evidence_band {
        decisions.push(decision(
            format!("evidence band {:?}", band),
            "the top-2 ΔAICc is compared against the resolved (6.0) and ambiguous (2.0) thresholds",
            Vec::new(),
            vec![evidence("band", format!("{:?}", band))],
        ));
    }
    if !verdict.active_frequencies.is_empty() {
        decisions.push(decision(
            "active frequencies",
            "the measured frequencies where the two leading fitted responses differ most",
            Vec::new(),
            verdict
                .active_frequencies
                .iter()
                .take(5)
                .map(|frequency| evidence("frequency_hz", format!("{frequency:.4}")))
                .collect(),
        ));
    }
    if let Some(directive) = &verdict.frequency_directive {
        decisions.push(decision(
            "next measurement",
            directive.message.clone(),
            Vec::new(),
            vec![
                evidence("delta_aicc", format!("{:.2}", directive.delta_aicc)),
                evidence("frequency_hz", format!("{:.4}", directive.frequency_hz)),
                evidence("location", format!("{:?}", directive.location)),
            ],
        ));
    }
    Some(stage(
        "design",
        "warning",
        "the data do not fully separate the leading hypotheses; the trace records what to measure next",
        decisions,
    ))
}

pub(super) fn reference_stage(report: &AnalysisReport) -> Option<TraceStage> {
    let reference = report
        .decision
        .hypotheses
        .iter()
        .find(|hypothesis| hypothesis.is_reference)?;
    let status =
        if reference.is_selection || reference.indistinguishable || reference.dominates_reference {
            "ok"
        } else {
            "warning"
        };
    Some(stage(
        "reference",
        status,
        format!(
            "reference `{}`; ΔAICc {:.2}; indistinguishable {}; dominated {}",
            reference.circuit,
            reference.delta_aicc,
            reference.indistinguishable,
            reference.dominates_reference
        ),
        vec![decision(
            if reference.is_selection {
                "reference is the selection"
            } else if reference.indistinguishable {
                "reference indistinguishable"
            } else if reference.dominates_reference {
                "reference dominated by the selection"
            } else {
                "reference separated from the selection"
            },
            if reference.is_selection {
                "the engine's answer and the reference are the same circuit".to_string()
            } else if reference.indistinguishable {
                "the impedance discrepancy never exceeds the selection's own residual".to_string()
            } else if reference.dominates_reference {
                "the selection fits inside the noise, fits better and earns the parsimony window"
                    .to_string()
            } else {
                "the reference is outside the selection's residual band and does not earn the parsimony window".to_string()
            },
            Vec::new(),
            vec![
                evidence("delta_aicc", format!("{:.2}", reference.delta_aicc)),
                evidence(
                    "max_discrepancy",
                    reference
                        .max_discrepancy
                        .map_or("—".to_string(), |value| format!("{value:.4}")),
                ),
                evidence(
                    "discrepancy_hz",
                    reference
                        .discrepancy_hz
                        .map_or("—".to_string(), |value| format!("{value:.4e}")),
                ),
                evidence("converged", reference.converged),
            ],
        )],
    ))
}

pub(super) fn uncertainty_stage(report: &AnalysisReport) -> Option<TraceStage> {
    let uncertainty = match &report.uncertainty {
        Some(uncertainty) => uncertainty,
        None => {
            return Some(stage(
                "uncertainty",
                "skipped",
                "no uncertainty analysis in this mode (quick/diagnose or --no-uncertainty)",
                Vec::new(),
            ))
        }
    };
    let mut decisions = Vec::new();
    if let Some(bootstrap) = &uncertainty.bootstrap {
        decisions.push(decision(
            "residual bootstrap",
            format!(
                "{} of {} resamples converged; the interval is the 2.5/97.5 percentile",
                bootstrap.successful, bootstrap.requested
            ),
            Vec::new(),
            vec![evidence("successful", bootstrap.successful)],
        ));
    }
    if !uncertainty.profiles.is_empty() {
        let unbounded = uncertainty
            .profiles
            .iter()
            .filter(|profile| profile.ci95.is_none())
            .count();
        decisions.push(decision(
            "profile likelihood",
            format!(
                "{} parameter profile(s); {} unbounded at the 95 % threshold",
                uncertainty.profiles.len(),
                unbounded
            ),
            Vec::new(),
            vec![evidence("unbounded", unbounded)],
        ));
    }
    if let Some(sensitivity) = &uncertainty.sensitivity {
        let worst = sensitivity
            .variants
            .iter()
            .max_by(|a, b| a.max_relative_change.total_cmp(&b.max_relative_change));
        if let Some(worst) = worst {
            decisions.push(decision(
                "sensitivity",
                format!(
                    "the largest parameter change comes from `{}`: {:.3}",
                    worst.name, worst.max_relative_change
                ),
                Vec::new(),
                vec![evidence(
                    "max_relative_change",
                    format!("{:.3}", worst.max_relative_change),
                )],
            ));
        }
    }
    if let Some(stability) = &uncertainty.stability {
        decisions.push(decision(
            "stability",
            format!(
                "{} of {} independent runs reach within 1 % of the best RSS",
                (stability.near_best_fraction * stability.runs as f64).round() as usize,
                stability.runs
            ),
            Vec::new(),
            vec![evidence(
                "near_best_fraction",
                format!("{:.2}", stability.near_best_fraction),
            )],
        ));
    }
    Some(stage(
        "uncertainty",
        "ok",
        "the selected candidate was re-analysed under bootstrap, profile, sensitivity and stability",
        decisions,
    ))
}

pub(super) fn ml_stage(report: &AnalysisReport) -> Option<TraceStage> {
    let ml = report.ml.as_ref()?;
    let top = ml
        .predictions
        .iter()
        .take(3)
        .map(|prediction| format!("{} ({:.2})", prediction.class, prediction.probability))
        .collect::<Vec<_>>()
        .join(", ");
    let mut decisions = vec![decision(
        "ML proposals added",
        "the classifier's top-K enters the pool as candidate hypotheses; it never decides",
        Vec::new(),
        vec![
            evidence("top", top.clone()),
            evidence("entropy", format!("{:.3}", ml.entropy)),
        ],
    )];
    if let Some(agreement) = report.ml_agreement {
        decisions.push(decision(
            if agreement {
                "physics agrees with ML"
            } else {
                "physics disagrees with ML"
            },
            if agreement {
                "the selected circuit is in the ML top-K".to_string()
            } else {
                "the selected circuit is absent from the ML top-K; the veto fires only when the top-1 probability exceeds 0.5".to_string()
            },
            Vec::new(),
            Vec::new(),
        ));
    }
    Some(stage(
        "ml",
        if report.ml_agreement == Some(false) {
            "warning"
        } else {
            "ok"
        },
        format!("ML top-1: {}", top),
        decisions,
    ))
}
