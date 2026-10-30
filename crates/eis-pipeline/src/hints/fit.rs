//! Fitting, ranking and decision hints.

use super::{ev, hint, selected_fit, Hint, HintSeverity};
use crate::report::AnalysisReport;
use eis_fit::decision::EvidenceBand;

pub(super) fn fit_hints(report: &AnalysisReport, hints: &mut Vec<Hint>) {
    let selected = match selected_fit(report) {
        Some((ranked, fit)) => (ranked, fit),
        None => return,
    };
    let (ranked, fit) = selected;
    if ranked.relative_rmse > 0.1 {
        hints.push(
            hint(
                "FIT_POOR",
                HintSeverity::Critical,
                "fitting",
                1,
                "The selected model does not describe the measurement",
                format!(
                    "The relative RMSE is {:.3}, above the acceptance threshold (0.1).",
                    ranked.relative_rmse
                ),
                "Treat the answer as a diagnostic: inspect the residual shape and the candidate coverage before trusting the topology.",
                "A model inside the noise threshold is required for a valid answer.",
            )
            .with_evidence(vec![ev("relative_rmse", format!("{:.4}", ranked.relative_rmse))]),
        );
    } else if ranked.relative_rmse > 0.05 {
        hints.push(
            hint(
                "FIT_MARGINAL",
                HintSeverity::Warning,
                "fitting",
                2,
                "Marginal fit quality",
                format!(
                    "The relative RMSE is {:.3}; the acceptance threshold is 0.1 and the alert threshold is 0.05.",
                    ranked.relative_rmse
                ),
                "Check the residual panel; a systematic shape is a missing process, not noise.",
                "A residual without structure is the sign of a correct topology.",
            )
            .with_evidence(vec![ev("relative_rmse", format!("{:.4}", ranked.relative_rmse))]),
        );
    }
    if !fit
        .parameters
        .iter()
        .all(|parameter| parameter.identifiable)
    {
        let names = fit
            .parameters
            .iter()
            .filter(|parameter| !parameter.identifiable)
            .map(|parameter| parameter.name.clone())
            .collect::<Vec<_>>();
        hints.push(
            hint(
                "FIT_NON_IDENTIFIABLE",
                HintSeverity::Warning,
                "fitting",
                2,
                "Non-identifiable parameters",
                format!(
                    "The selected model has non-identifiable parameters: {}.",
                    names.join(", ")
                ),
                "Extend the band, add points around the process, or drop the parameter the data cannot support.",
                "Identifiability is what turns a fitted curve into a defensible parameter set.",
            )
            .with_evidence(vec![ev("parameters", names.join(", "))]),
        );
    }
    let at_bound = fit
        .parameters
        .iter()
        .filter(|parameter| parameter.at_bound)
        .map(|parameter| parameter.name.clone())
        .collect::<Vec<_>>();
    if !at_bound.is_empty() {
        hints.push(
            hint(
                "FIT_AT_BOUND",
                HintSeverity::Warning,
                "fitting",
                2,
                "Parameters pinned at a bound",
                format!("{} parameter(s) sit at a box bound.", at_bound.len()),
                "Widen the data-derived range or re-measure; a bound often means the process is outside the window.",
                "A parameter inside its range is estimated, not clipped.",
            )
            .with_evidence(vec![ev("parameters", at_bound.join(", "))]),
        );
    }
    let correlated = fit
        .parameters
        .iter()
        .filter(|parameter| !parameter.correlated_with.is_empty())
        .map(|parameter| parameter.name.clone())
        .collect::<Vec<_>>();
    if !correlated.is_empty() {
        hints.push(
            hint(
                "FIT_CORRELATED",
                HintSeverity::Warning,
                "fitting",
                3,
                "Correlated parameters",
                format!("{} parameter(s) are strongly correlated.", correlated.len()),
                "Add a measurement band that separates them or fix the one the model does not need.",
                "Breaking the correlation turns a ridge into a well-determined parameter.",
            )
            .with_evidence(vec![ev("parameters", correlated.join(", "))]),
        );
    }
    if fit.covariance.is_none() {
        hints.push(
            hint(
                "FIT_COVARIANCE_MISSING",
                HintSeverity::Warning,
                "fitting",
                2,
                "The selected fit did not produce a usable parameter covariance",
                "The Gauss–Newton matrix is singular, not positive semidefinite, or the residual degrees of freedom are exhausted; the report does not export a covariance.",
                "Simplify the model, extend the band or add points; the figure rebuilds the band from the stored fit, but the parameter intervals are not trustworthy.",
                "A well-conditioned fit yields a valid covariance and honest intervals.",
            )
            .with_evidence(vec![ev(
                "condition",
                fit.condition_estimate
                    .map_or("—".to_string(), |value| format!("{value:.1e}")),
            )]),
        );
    }
    if fit.stalled {
        hints.push(
            hint(
                "FIT_STALLED",
                HintSeverity::Info,
                "fitting",
                4,
                "The optimizer stalled at a stationary point",
                "The fit could not certify convergence, but no step improved the objective.",
                "The answer is usable; repeat the run with a different seed if the parameter interval matters.",
                "A seed sweep distinguishes a flat optimum from a missed basin.",
            )
            .with_evidence(vec![ev("stalled", true)]),
        );
    }
}

pub(super) fn ranking_hints(report: &AnalysisReport, hints: &mut Vec<Hint>) {
    if let Some(band) = report.decision.evidence_band {
        match band {
            EvidenceBand::Ambiguous => hints.push(
                hint(
                    "RANKING_AMBIGUOUS",
                    HintSeverity::Warning,
                    "ranking",
                    1,
                    "The leading hypotheses are statistically ambiguous",
                    "The top-2 ΔAICc is below 2.0: the data do not separate them.",
                    "Measure at the active frequencies or extend the band before choosing between them.",
                    "A decisive frequency turns an ambiguous pair into a resolved one.",
                )
                .with_evidence(vec![ev("evidence_band", "ambiguous")]),
            ),
            EvidenceBand::Weak => hints.push(
                hint(
                    "RANKING_WEAK",
                    HintSeverity::Warning,
                    "ranking",
                    2,
                    "Weak separation between the leading hypotheses",
                    "The top-2 ΔAICc is between 2.0 and 6.0.",
                    "The answer is usable with an alert; one targeted measurement can resolve it.",
                    "A resolved pair removes the metrological warning.",
                )
                .with_evidence(vec![ev("evidence_band", "weak")]),
            ),
            EvidenceBand::Resolved => {}
        }
    }
    if let Some(directive) = &report.decision.frequency_directive {
        hints.push(
            hint(
                "DESIGN_NEXT_MEASUREMENT",
                HintSeverity::Warning,
                "design",
                if report.decision.evidence_band == Some(EvidenceBand::Ambiguous) {
                    1
                } else {
                    2
                },
                "Targeted next measurement",
                directive.message.clone(),
                format!(
                    "Re-measure around {:.4e} Hz (ΔAICc {:.2}) and repeat the analysis.",
                    directive.frequency_hz, directive.delta_aicc
                ),
                "The frequency of maximum discrepancy is where the two models differ most.",
            )
            .with_frequencies(vec![directive.frequency_hz])
            .with_evidence(vec![ev(
                "delta_aicc",
                format!("{:.2}", directive.delta_aicc),
            )]),
        );
    }
}

pub(super) fn decision_hints(report: &AnalysisReport, hints: &mut Vec<Hint>) {
    let decision = &report.decision;
    if decision.abstain {
        hints.push(
            hint(
                "DECISION_ABSTAIN",
                HintSeverity::Critical,
                "decision",
                1,
                "The engine abstained",
                decision
                    .reason
                    .clone()
                    .unwrap_or_else(|| "no candidate satisfies the decision rules".to_string()),
                "Follow the recommended actions and repeat the measurement; an abstention is a result, not a failure.",
                "An answer backed by a describable model is better than a forced topology.",
            )
            .with_evidence(vec![ev("status", format!("{:?}", decision.status))]),
        );
    } else if decision.status == eis_fit::DecisionStatus::Qualified {
        hints.push(
            hint(
                "DECISION_QUALIFIED",
                HintSeverity::Warning,
                "decision",
                2,
                "The answer is qualified",
                format!(
                    "The decision carries {} metrological warning(s).",
                    decision.warnings.len()
                ),
                "Read the warnings and the next-measurement directive before using the parameters.",
                "A qualified answer is conditional on the measurement, not on the model.",
            )
            .with_evidence(vec![ev("warnings", decision.warnings.join("; "))]),
        );
    }
    if let Some(actions) =
        (!decision.recommended_actions.is_empty()).then(|| decision.recommended_actions.join("; "))
    {
        hints.push(
            hint(
                "DECISION_ACTION",
                HintSeverity::Info,
                "decision",
                3,
                "Engine-recommended actions",
                actions.clone(),
                "Apply the actions and re-run the analysis.",
                "The actions are the engine's own reading of the limiting evidence.",
            )
            .with_evidence(vec![ev("actions", actions)]),
        );
    }
}
