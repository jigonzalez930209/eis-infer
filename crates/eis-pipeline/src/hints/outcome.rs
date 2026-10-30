//! Reference, uncertainty and ML hints.

use super::{ev, hint, Hint, HintSeverity};
use crate::report::AnalysisReport;

pub(super) fn reference_hints(report: &AnalysisReport, hints: &mut Vec<Hint>) {
    let reference = match report
        .decision
        .hypotheses
        .iter()
        .find(|hypothesis| hypothesis.is_reference)
    {
        Some(reference) => reference,
        None => return,
    };
    if reference.indistinguishable {
        hints.push(
            hint(
                "REFERENCE_INDISTINGUISHABLE",
                HintSeverity::Warning,
                "reference",
                2,
                "The data cannot separate the reference from the selection",
                "The reference's impedance discrepancy never exceeds the selection's own residual.",
                "Measure at the discrepancy frequency or extend the band if the two topologies matter for the application.",
                "A measured separation turns a convention into a finding.",
            )
            .with_frequencies(reference.discrepancy_hz.into_iter().collect())
            .with_evidence(vec![ev(
                "max_discrepancy",
                reference
                    .max_discrepancy
                    .map_or("—".to_string(), |value| format!("{value:.4}")),
            )]),
        );
    } else if reference.dominates_reference {
        hints.push(
            hint(
                "REFERENCE_DOMINATED",
                HintSeverity::Info,
                "reference",
                4,
                "The selection dominates the published reference",
                "The selection fits inside the noise, fits better and earns the parsimony window over the reference.",
                "No measurement change is needed: the data support the answer better than the reference.",
                "The comparison is informational; it does not change the selection.",
            )
            .with_evidence(vec![ev("delta_aicc", format!("{:.2}", reference.delta_aicc))]),
        );
    } else if reference.delta_aicc < 0.0 {
        hints.push(
            hint(
                "REFERENCE_FITS_BETTER",
                HintSeverity::Warning,
                "reference",
                2,
                "The reference fits better than the selection",
                format!(
                    "The reference has ΔAICc {:.2} against the selection and is not indistinguishable.",
                    reference.delta_aicc
                ),
                "Inspect the hypothesis table: the selection policy may have preferred a simpler model the data do not support.",
                "A reference that truly fits better is evidence for a missing candidate.",
            )
            .with_evidence(vec![ev("delta_aicc", format!("{:.2}", reference.delta_aicc))]),
        );
    }
    if !reference.converged {
        hints.push(
            hint(
                "REFERENCE_NOT_CONVERGED",
                HintSeverity::Info,
                "reference",
                3,
                "The reference fit did not certify convergence",
                "The comparison row is stored from a fit that did not converge; its evidence is weaker than a converged row.",
                "Treat the reference comparison as indicative; refit it with more starts if it matters.",
                "A converged reference makes the non-inferiority verdict stronger.",
            )
            .with_evidence(vec![ev("converged", false)]),
        );
    }
}

pub(super) fn uncertainty_hints(report: &AnalysisReport, hints: &mut Vec<Hint>) {
    let uncertainty = match &report.uncertainty {
        Some(uncertainty) => uncertainty,
        None => {
            hints.push(
                hint(
                    "UNCERTAINTY_SKIPPED",
                    HintSeverity::Info,
                    "uncertainty",
                    4,
                    "No uncertainty analysis",
                    "The run skipped the bootstrap, profile, sensitivity and stability analyses (quick/diagnose or --no-uncertainty).",
                    "Run the analysis in full mode when the parameter intervals matter.",
                    "The intervals are the difference between a fit and a measurement result.",
                ),
            );
            return;
        }
    };
    if let Some(bootstrap) = &uncertainty.bootstrap {
        if bootstrap.successful * 2 < bootstrap.requested {
            hints.push(
                hint(
                    "UNC_BOOTSTRAP_LOW",
                    HintSeverity::Warning,
                    "uncertainty",
                    2,
                    "Few bootstrap resamples converged",
                    format!(
                        "{} of {} resamples converged.",
                        bootstrap.successful, bootstrap.requested
                    ),
                    "Increase the multistart budget or improve the signal-to-noise ratio before quoting the interval.",
                    "A bootstrap interval needs enough converged resamples to be meaningful.",
                )
                .with_evidence(vec![ev("successful", bootstrap.successful)]),
            );
        }
    }
    let unbounded = uncertainty
        .profiles
        .iter()
        .filter(|profile| profile.ci95.is_none())
        .map(|profile| profile.name.clone())
        .collect::<Vec<_>>();
    if !unbounded.is_empty() {
        hints.push(
            hint(
                "UNC_PROFILE_UNBOUNDED",
                HintSeverity::Warning,
                "uncertainty",
                2,
                "Unbounded profile-likelihood intervals",
                format!("{} parameter(s) have no 95 % profile interval.", unbounded.len()),
                "Extend the band or add points; the parameter is only bounded by its declared range.",
                "A bounded profile interval is evidence that the parameter is identified by the data.",
            )
            .with_evidence(vec![ev("parameters", unbounded.join(", "))]),
        );
    }
    if let Some(bootstrap) = &uncertainty.bootstrap {
        for profile in &uncertainty.profiles {
            let Some(distribution) = bootstrap
                .parameters
                .iter()
                .find(|distribution| distribution.name == profile.name)
            else {
                continue;
            };
            let (Some(bootstrap_ci), Some(profile_ci)) = (distribution.ci95, profile.ci95) else {
                continue;
            };
            let bootstrap_width = bootstrap_ci.1 - bootstrap_ci.0;
            let profile_width = profile_ci.1 - profile_ci.0;
            if bootstrap_width > 0.0 && profile_width > 2.0 * bootstrap_width {
                hints.push(
                    hint(
                        "UNC_INTERVAL_DISAGREEMENT",
                        HintSeverity::Warning,
                        "uncertainty",
                        3,
                        "Bootstrap and profile intervals disagree",
                        format!(
                            "{}: the profile interval is more than twice the bootstrap interval.",
                            profile.name
                        ),
                        "Check the residual exchangeability and the model specification; a systematic residual inflates the profile.",
                        "Agreeing intervals are a stronger statement about the parameter.",
                    )
                    .with_evidence(vec![ev("parameter", &profile.name)]),
                );
            }
        }
    }
    if let Some(sensitivity) = &uncertainty.sensitivity {
        if let Some(worst) = sensitivity
            .variants
            .iter()
            .max_by(|a, b| a.max_relative_change.total_cmp(&b.max_relative_change))
        {
            if worst.max_relative_change > 0.1 {
                hints.push(
                    hint(
                        "UNC_SENSITIVITY",
                        HintSeverity::Warning,
                        "uncertainty",
                        2,
                        "The parameters depend on the analysis choices",
                        format!(
                            "The `{}` variant changes a parameter by {:.3}.",
                            worst.name, worst.max_relative_change
                        ),
                        "Report the variant or re-measure; a parameter that moves with the weighting is not robust.",
                        "A robust parameter stays inside a small band across the variants.",
                    )
                    .with_evidence(vec![ev("variant", &worst.name)]),
                );
            }
        }
    }
    if let Some(stability) = &uncertainty.stability {
        if stability.near_best_fraction < 0.5 {
            hints.push(
                hint(
                    "UNC_STABILITY",
                    HintSeverity::Warning,
                    "uncertainty",
                    2,
                    "The optimizer reaches several distinct minima",
                    format!(
                        "Only {:.0} % of the independent runs reach within 1 % of the best RSS.",
                        100.0 * stability.near_best_fraction
                    ),
                    "Inspect the alternative fits; do not quote a single parameter vector without the alternatives.",
                    "A multimodal landscape makes the parameter interval conditional on the basin.",
                )
                .with_evidence(vec![ev(
                    "near_best_fraction",
                    format!("{:.2}", stability.near_best_fraction),
                )]),
            );
        }
        if let Some(spread) = stability
            .parameter_spread
            .iter()
            .copied()
            .fold(None, |max: Option<f64>, value| {
                Some(max.map_or(value, |max| max.max(value)))
            })
        {
            if spread > 0.5 {
                hints.push(
                    hint(
                        "UNC_STABILITY_SPREAD",
                        HintSeverity::Warning,
                        "uncertainty",
                        3,
                        "Large parameter spread among near-best runs",
                        format!("The maximum relative spread is {spread:.3}."),
                        "Quote the spread or fix the parameter that is not determined by the data.",
                        "The spread is the honest range of the fitted parameters.",
                    )
                    .with_evidence(vec![ev("spread", format!("{spread:.3}"))]),
                );
            }
        }
    }
}

pub(super) fn ml_hints(report: &AnalysisReport, hints: &mut Vec<Hint>) {
    if report.ml_agreement == Some(false) {
        hints.push(
            hint(
                "ML_DISAGREEMENT",
                HintSeverity::Warning,
                "ml",
                2,
                "The physics selection is outside the ML top-K",
                "The classifier's proposal set does not contain the circuit the physical ranking selected.",
                "Review both lists; if the selected circuit is a better fit, keep it, otherwise the ML taxonomy may need the missing class.",
                "The classifier is a proposal source, not the decision; the disagreement is evidence about coverage.",
            ),
        );
    }
}
