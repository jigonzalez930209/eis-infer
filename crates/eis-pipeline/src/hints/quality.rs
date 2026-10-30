//! Measurement-quality and Lin-KK hints.

use super::{ev, hint, Hint, HintSeverity};
use crate::report::AnalysisReport;

pub(super) fn quality_hints(report: &AnalysisReport, hints: &mut Vec<Hint>) {
    let quality = &report.quality;
    if !quality.usable_for_fitting {
        hints.push(
            hint(
                "QC_NOT_USABLE",
                HintSeverity::Critical,
                "quality",
                1,
                "The measurement is not usable for fitting",
                format!(
                    "The quality score is {:.3} and the screen rejected the spectrum: {}",
                    quality.quality_score,
                    quality.warnings.join("; ")
                ),
                "Check the cell connection, cable shielding and the open-circuit potential, then repeat the sweep.",
                "A usable spectrum is the precondition for any circuit answer.",
            )
            .with_evidence(vec![
                ev("quality_score", format!("{:.3}", quality.quality_score)),
                ev("warnings", quality.warnings.join("; ")),
            ]),
        );
    }
    if quality.quality_score < 0.6 {
        hints.push(
            hint(
                "QC_LOW_SCORE",
                HintSeverity::Warning,
                "quality",
                2,
                "Low quality score",
                format!(
                    "The quality screen scores the spectrum {:.3}/1.",
                    quality.quality_score
                ),
                "Review the density, gaps and noise flags before trusting the topology.",
                "A higher-quality spectrum narrows the intervals and the candidate pool.",
            )
            .with_evidence(vec![ev(
                "quality_score",
                format!("{:.3}", quality.quality_score),
            )]),
        );
    }
    if quality.points_per_decade < 5.0 {
        hints.push(
            hint(
                "QC_SPARSE",
                HintSeverity::Warning,
                "quality",
                2,
                "Sparse frequency sampling",
                format!(
                    "{:.2} points per decade; the production screen asks for at least 5.",
                    quality.points_per_decade
                ),
                "Measure 5–10 points per decade, especially around the DRT peaks.",
                "A denser sweep resolves the peaks and stabilises the fit.",
            )
            .with_evidence(vec![ev(
                "points_per_decade",
                format!("{:.2}", quality.points_per_decade),
            )]),
        );
    }
    if quality.frequency_decades < 2.0 {
        hints.push(
            hint(
                "QC_NARROW_BAND",
                HintSeverity::Warning,
                "quality",
                2,
                "Narrow frequency band",
                format!("The sweep covers {:.2} decades.", quality.frequency_decades),
                "Extend the sweep to at least three decades, from the ohmic region to the slowest process.",
                "A wider band separates the series resistance, the arcs and the diffusion tail.",
            )
            .with_evidence(vec![ev("frequency_decades", format!("{:.2}", quality.frequency_decades))]),
        );
    }
    if quality.missing_frequency_count > 0 {
        hints.push(
            hint(
                "QC_GAPS",
                HintSeverity::Warning,
                "quality",
                2,
                "Gaps in the frequency sweep",
                format!(
                    "{} frequency point(s) are missing from the logarithmic grid.",
                    quality.missing_frequency_count
                ),
                "Fill the gaps or re-measure the affected band; the DRT cannot resolve a peak across a gap.",
                "A continuous grid removes a false multi-peak structure.",
            )
            .with_evidence(vec![ev("missing_frequency_count", quality.missing_frequency_count)]),
        );
    }
    if !quality.outlier_indices.is_empty() {
        hints.push(
            hint(
                "QC_OUTLIERS",
                HintSeverity::Warning,
                "quality",
                2,
                "Outlying points",
                format!(
                    "{} point(s) are robust outliers.",
                    quality.outlier_indices.len()
                ),
                "Repeat the sweep; if the outliers persist, inspect the contact at those frequencies.",
                "Removing the outliers reduces the residual floor and the risk of a spurious inductance.",
            )
            .with_evidence(vec![ev("outliers", quality.outlier_indices.len())]),
        );
    }
    if quality.estimated_noise > 0.02 {
        hints.push(
            hint(
                "QC_NOISE",
                HintSeverity::Warning,
                "quality",
                2,
                "High relative noise",
                format!(
                    "The estimated relative noise of log10|Z| is {:.3}.",
                    quality.estimated_noise
                ),
                "Average more cycles or increase the integration time; repeat the sweep at the same conditions.",
                "Lower noise tightens the confidence intervals and separates close hypotheses.",
            )
            .with_evidence(vec![ev("estimated_noise", format!("{:.4}", quality.estimated_noise))]),
        );
    }
    if quality.suspected_drift {
        hints.push(
            hint(
                "QC_DRIFT",
                HintSeverity::Warning,
                "quality",
                1,
                "Low-frequency drift",
                "The low-frequency end is not stationary across the sweep.",
                "Thermostat the cell, wait for the open-circuit potential to stabilise and shorten the low-frequency acquisition.",
                "A stationary spectrum is consistent with the causal model the fit assumes.",
            )
            .with_evidence(vec![ev("suspected_drift", true)]),
        );
    }
    if quality.saturation {
        hints.push(
            hint(
                "QC_SATURATION",
                HintSeverity::Warning,
                "quality",
                2,
                "Possible saturation",
                "Several consecutive points repeat identical values, a signature of an instrument limit.",
                "Reduce the excitation amplitude or change the current range and repeat.",
                "An unsaturated measurement preserves the shape of the arc.",
            )
            .with_evidence(vec![ev("saturation", true)]),
        );
    }
    if quality.inductive_fraction > 0.2 {
        hints.push(
            hint(
                "QC_INDUCTIVE",
                HintSeverity::Info,
                "quality",
                4,
                "Inductive high-frequency region",
                format!(
                    "{:.0} % of the points have Z'' > 0.",
                    100.0 * quality.inductive_fraction
                ),
                "Check the lead inductance and the reference electrode; keep the high-frequency range if it is real.",
                "A clean high-frequency tail separates the ohmic resistance from the lead inductance.",
            )
            .with_evidence(vec![ev("inductive_fraction", format!("{:.3}", quality.inductive_fraction))]),
        );
    }
    if !quality.abrupt_change_indices.is_empty() {
        hints.push(
            hint(
                "QC_ABRUPT_CHANGE",
                HintSeverity::Warning,
                "quality",
                2,
                "Abrupt change between consecutive points",
                format!(
                    "{} point(s) show an abrupt phase or magnitude change.",
                    quality.abrupt_change_indices.len()
                ),
                "Inspect the range switch or the contact at those frequencies; repeat the sweep if it persists.",
                "Removing the artefact prevents a spurious extra process in the DRT.",
            )
            .with_evidence(vec![ev("abrupt_changes", quality.abrupt_change_indices.len())]),
        );
    }
}

pub(super) fn kk_hints(report: &AnalysisReport, hints: &mut Vec<Hint>) {
    let kk = &report.lin_kk;
    match kk.status.as_str() {
        "fail" => hints.push(
            hint(
                "KK_FAIL",
                HintSeverity::Critical,
                "lin_kk",
                1,
                "The spectrum is not Kramers-Kronig consistent",
                format!(
                    "Lin-KK fails with a global relative RMS of {:.3} (threshold 0.05).",
                    kk.relative_rms
                ),
                "Check the cables, the stray capacitance and the stationarity; repeat the measurement before fitting any circuit.",
                "A causal, linear measurement is the premise of every equivalent circuit.",
            )
            .with_evidence(vec![
                ev("relative_rms", format!("{:.4}", kk.relative_rms)),
                ev("low_band", format!("{:.4}", kk.low_frequency_residual)),
                ev("high_band", format!("{:.4}", kk.high_frequency_residual)),
            ]),
        ),
        "conditional_pass" => {
            let (detail, action, effect) = if kk.approximation_limited {
                (
                    format!(
                        "The global relative RMS is {:.3}; it keeps decreasing with the ladder size, so the finite RC approximation limits it rather than a physical inconsistency.",
                        kk.relative_rms
                    ),
                    "Increase the ladder terms (or extend the band) to separate the approximation floor from a real inconsistency.",
                    "More terms lower the approximation floor; a residual that stops moving with the terms is physical.",
                )
            } else {
                (
                    format!(
                        "The global relative RMS is {:.3}; the measurement is usable with an alert.",
                        kk.relative_rms
                    ),
                    "Repeat the sweep once; if the residual persists, identify which band carries it.",
                    "A cleaner measurement upgrades the verdict from conditional to pass.",
                )
            };
            hints.push(
                hint(
                    "KK_CONDITIONAL",
                    HintSeverity::Warning,
                    "lin_kk",
                    2,
                    "Conditional Lin-KK pass",
                    detail,
                    action,
                    effect,
                )
                .with_evidence(vec![
                    ev("relative_rms", format!("{:.4}", kk.relative_rms)),
                    ev("approximation_limited", kk.approximation_limited),
                ]),
            );
        }
        _ => {}
    }
    if kk.low_frequency_residual > 0.03 {
        hints.push(
            hint(
                "KK_LOW_BAND",
                HintSeverity::Warning,
                "lin_kk",
                2,
                "The low-frequency band dominates the KK residual",
                format!(
                    "The low-band residual is {:.3} against a global {:.3}.",
                    kk.low_frequency_residual, kk.relative_rms
                ),
                "Extend the low-frequency limit or wait longer at each low-frequency point; the tail is not settled.",
                "A settled low-frequency tail removes the main KK inconsistency.",
            )
            .with_evidence(vec![ev("low_band", format!("{:.4}", kk.low_frequency_residual))]),
        );
    }
    if kk.high_frequency_residual > 0.05 {
        hints.push(
            hint(
                "KK_HIGH_BAND",
                HintSeverity::Warning,
                "lin_kk",
                2,
                "The high-frequency band dominates the KK residual",
                format!(
                    "The high-band residual is {:.3}.",
                    kk.high_frequency_residual
                ),
                "Check the lead inductance, the reference electrode and the instrument's high-frequency limit.",
                "A clean high-frequency region stabilises the ohmic resistance and the inductance.",
            )
            .with_evidence(vec![ev("high_band", format!("{:.4}", kk.high_frequency_residual))]),
        );
    }
    if kk.suspected_drift && report.quality.suspected_drift {
        // Already covered by QC_DRIFT; keep one hint, not two copies.
    } else if kk.suspected_drift {
        hints.push(
            hint(
                "KK_DRIFT",
                HintSeverity::Warning,
                "lin_kk",
                1,
                "Lin-KK suspects drift",
                "The low band is much worse than the mid band, the signature of a non-stationary measurement.",
                "Thermostat the cell and repeat after the open-circuit potential stabilises.",
                "Stationarity is required for the Kramers-Kronig transform.",
            )
            .with_evidence(vec![ev("suspected_drift", true)]),
        );
    }
    if !kk.problematic_frequencies_hz.is_empty() {
        hints.push(
            hint(
                "KK_PROBLEMATIC_FREQUENCIES",
                HintSeverity::Info,
                "lin_kk",
                3,
                "Frequencies with a residual above the noise floor",
                format!(
                    "{} frequency point(s) carry most of the KK residual.",
                    kk.problematic_frequencies_hz.len()
                ),
                "Re-measure around the listed frequencies with a longer integration time.",
                "A targeted re-measurement is cheaper than repeating the whole sweep.",
            )
            .with_frequencies(
                kk.problematic_frequencies_hz
                    .iter()
                    .take(6)
                    .copied()
                    .collect(),
            )
            .with_evidence(vec![ev("problematic", kk.problematic_frequencies_hz.len())]),
        );
    }
}
