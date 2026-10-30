//! Markdown rendering of the analysis report.

use super::AnalysisReport;
use crate::hints::HintSeverity;
use eis_fit::decision::{DecisionStatus, Hypothesis};

fn short(hash: &str) -> &str {
    hash.get(..12).unwrap_or(hash)
}

/// The reference row of the hypothesis table, when the run carried one.
///
/// The reference is the row whose circuit the caller asked to compare the
/// measurement against, whether it was fitted as its own candidate or
/// already proposed by the generator.
fn reference_row(hypotheses: &[Hypothesis]) -> Option<&Hypothesis> {
    hypotheses.iter().find(|hypothesis| hypothesis.is_reference)
}

pub(super) fn render(report: &AnalysisReport) -> String {
    let mut out = String::new();
    out.push_str("# EIS analysis report\n\n");
    out.push_str(&format!("- **run_id**: `{}`\n", report.run_id));
    out.push_str(&format!(
        "- **input**: `{}` ({} points, {:.3}–{:.1} Hz)\n",
        report.input.file_name,
        report.input.point_count,
        report.input.frequency_min_hz,
        report.input.frequency_max_hz
    ));
    let metadata = &report.metadata;
    if metadata.experiment_id.is_some()
        || metadata.sample_id.is_some()
        || metadata.laboratory_id.is_some()
    {
        out.push_str(&format!(
            "- **metadata**: experiment {}, sample {}, laboratory {}, instrument {}\n",
            metadata.experiment_id.as_deref().unwrap_or("—"),
            metadata.sample_id.as_deref().unwrap_or("—"),
            metadata.laboratory_id.as_deref().unwrap_or("—"),
            metadata.instrument_id.as_deref().unwrap_or("—")
        ));
    }
    out.push_str(&format!(
        "- **quality**: score {:.3}; usable for fitting: {}; for training: {}\n",
        report.quality.quality_score,
        report.quality.usable_for_fitting,
        report.quality.usable_for_training
    ));
    let schon = match (report.lin_kk.schoenleber_m, report.lin_kk.schoenleber_mu) {
        (Some(m), Some(mu)) => format!("; Schönleber M {m}, mu {mu:.3}"),
        _ => String::new(),
    };
    out.push_str(&format!(
        "- **Lin-KK**: {} (relative RMS {:.4}; low band {:.4}{schon})\n",
        report.lin_kk.status, report.lin_kk.relative_rms, report.lin_kk.low_frequency_residual
    ));
    out.push_str(&format!(
        "- **DRT**: {} peak(s); R_pol {:.3} Ω; R0 {:.3} Ω; L {:.3e} H; inductive: {}\n",
        report.drt.peaks.len(),
        report.drt.polarization_resistance_ohm,
        report.drt.series_resistance_ohm,
        report.drt.inductance_h,
        report.drt.inductive
    ));
    if let Some(ml) = &report.ml {
        out.push_str(&format!(
            "- **ML**: entropy {:.3}; top: {}\n",
            ml.entropy,
            ml.predictions
                .iter()
                .map(|prediction| format!("{} ({:.2})", prediction.class, prediction.probability))
                .collect::<Vec<_>>()
                .join(", ")
        ));
    }
    if let Some(agreement) = report.ml_agreement {
        out.push_str(&format!(
            "- **ML agreement**: {}\n",
            if agreement {
                "the selected circuit is in the ML top-K"
            } else {
                "the selected circuit is NOT in the ML top-K"
            }
        ));
    }
    if report.decision.abstain {
        out.push_str(&format!(
            "- **decision**: rejected — {}\n",
            report.decision.reason.as_deref().unwrap_or("unspecified")
        ));
    } else if let Some(selected) = report.selected_entry() {
        let status = if report.decision.status == DecisionStatus::Qualified {
            "qualified (metrological alert)"
        } else {
            "valid"
        };
        out.push_str(&format!(
                "- **decision**: {status} — selected `{}` (AICc {:.2}, weight {:.3}, relative RMSE {:.4})\n",
                report.decision.selected.as_deref().unwrap_or(&selected.name),
                selected.statistics.aicc,
                selected.weight,
                selected.relative_rmse
            ));
    }
    for warning in &report.decision.warnings {
        out.push_str(&format!("  - warning: {warning}\n"));
    }
    if let Some(reference) = reference_row(&report.decision.hypotheses) {
        out.push_str(&format!(
            "  - reference model `{}`: ΔAICc {:.2}{}\n",
            reference.circuit,
            reference.delta_aicc,
            if reference.is_selection {
                "; the reference IS the selected model"
            } else if reference.delta_aicc < 0.0 {
                "; the reference fits BETTER than the selection"
            } else if reference.indistinguishable {
                "; indistinguishable from the selection (the data cannot separate them)"
            } else if reference.dominates_reference {
                "; dominated by the selection (the selection is a better description \
                     of the same measurement: lower RMSE and the parsimony window in AICc)"
            } else {
                "; distinguishable from the selection (the selection fits better)"
            }
        ));
    }
    if !report.decision.active_frequencies.is_empty() {
        let frequencies = report
            .decision
            .active_frequencies
            .iter()
            .map(|frequency| format!("{frequency:.4} Hz"))
            .collect::<Vec<_>>()
            .join(", ");
        out.push_str(&format!(
                "  - suggested active frequencies (largest separation between the tied hypotheses): {frequencies}\n"
            ));
    }
    if let Some(band) = report.decision.evidence_band {
        let label = match band {
            eis_fit::decision::EvidenceBand::Resolved => "resolved",
            eis_fit::decision::EvidenceBand::Weak => "weak",
            eis_fit::decision::EvidenceBand::Ambiguous => "ambiguous",
        };
        out.push_str(&format!("  - evidence band (ΔAICc): {label}\n"));
    }
    if let Some(directive) = &report.decision.frequency_directive {
        out.push_str(&format!(
            "  - next measurement (ΔAICc {:.2}, ω* {:.3e} Hz): {}\n",
            directive.delta_aicc, directive.frequency_hz, directive.message
        ));
    }
    if !report.decision.recommended_actions.is_empty() {
        out.push_str("- **recommended actions**:\n");
        for action in &report.decision.recommended_actions {
            out.push_str(&format!("  - {action}\n"));
        }
    }

    out.push_str("\n## Researcher hints\n\n");
    out.push_str(&format!("{}\n", report.hints.summary));
    if let Some(next) = &report.hints.next_measurement {
        out.push_str(&format!("\n**Recommended next measurement:** {next}\n"));
    }
    if report.hints.hints.is_empty() {
        out.push_str(
            "\nNo hint: the run found no measurement or modelling limitation to report.\n",
        );
    } else {
        out.push_str(
                "\n| priority | severity | stage | hint | action | expected effect |\n| --- | --- | --- | --- | --- | --- |\n",
            );
        for hint in &report.hints.hints {
            out.push_str(&format!(
                "| {} | {} | {} | **{}** — {} | {} | {} |\n",
                hint.priority,
                match hint.severity {
                    HintSeverity::Critical => "critical",
                    HintSeverity::Warning => "warning",
                    HintSeverity::Info => "info",
                },
                hint.stage,
                hint.title,
                hint.detail.replace('|', "\\|"),
                hint.action.replace('|', "\\|"),
                hint.expected_effect.replace('|', "\\|")
            ));
        }
    }

    if let Some(trace) = &report.trace {
        out.push_str("\n## Decision trace\n\n");
        out.push_str(
                "Every stage, the choice it made and the evidence behind it. The candidate table at the end includes the failed fits and the spellings removed by the equivalence collapse.\n",
            );
        for stage in &trace.stages {
            out.push_str(&format!(
                "\n### {} — {}\n\n{}\n",
                stage.stage, stage.status, stage.summary
            ));
            for decision in &stage.decisions {
                out.push_str(&format!("- **{}**: {}", decision.choice, decision.reason));
                if !decision.alternatives.is_empty() {
                    out.push_str(&format!(
                        " _(alternatives: {})_",
                        decision.alternatives.join(", ")
                    ));
                }
                out.push('\n');
                for evidence in &decision.evidence {
                    out.push_str(&format!("  - {}: {}\n", evidence.key, evidence.value));
                }
            }
        }
        out.push_str(
                "\n| candidate | circuit | sources | rank | AICc | weight | rel. RMSE | status |\n| --- | --- | --- | --- | --- | --- | --- | --- |\n",
            );
        for candidate in &trace.candidates {
            let status = if let Some(survivor) = &candidate.collapsed_into {
                format!("collapsed into {survivor}")
            } else {
                candidate
                    .discarded
                    .clone()
                    .unwrap_or_else(|| "valid".to_string())
            };
            out.push_str(&format!(
                "| {} | `{}` | {} | {} | {} | {} | {} | {} |\n",
                candidate.name,
                candidate.circuit,
                candidate.sources.join("+"),
                candidate
                    .rank
                    .map_or("—".to_string(), |rank| rank.to_string()),
                candidate
                    .aicc
                    .map_or("—".to_string(), |value| format!("{value:.2}")),
                candidate
                    .weight
                    .map_or("—".to_string(), |value| format!("{value:.3}")),
                candidate
                    .relative_rmse
                    .map_or("—".to_string(), |value| format!("{value:.4}")),
                status
            ));
        }
    }

    out.push_str("\n## Ranked candidates\n\n");
    out.push_str("| # | name | circuit | AICc | weight | rel. RMSE | identifiable | status |\n");
    out.push_str("| --- | --- | --- | --- | --- | --- | --- | --- |\n");
    for (index, candidate) in report.ranked.iter().enumerate() {
        out.push_str(&format!(
            "| {} | {} | `{}` | {:.2} | {:.3} | {:.4} | {} | {} |\n",
            index + 1,
            candidate.name,
            candidate.circuit,
            candidate.statistics.aicc,
            candidate.weight,
            candidate.relative_rmse,
            candidate.identifiable,
            candidate.discarded.as_deref().unwrap_or("valid")
        ));
    }

    if !report.decision.hypotheses.is_empty() {
        out.push_str("\n## Hypotheses\n\n");
        out.push_str(
            "`max ΔZ` is the largest impedance discrepancy against the selection, \
                 relative to its modulus; `ω*` is the frequency where that discrepancy \
                 peaks. A model whose `max ΔZ` stays below the selection's own residual \
                 is *indistinguishable*: the measurement cannot tell them apart. A \
                 reference *dominated* by the selection is a better description of the \
                 same measurement, not a different one.\n\n",
        );
        out.push_str(
                "| # | name | circuit | class | ΔAICc | weight | rel. RMSE | params | ident. | max ΔZ | ω* (Hz) | indistinguishable | status |\n",
            );
        out.push_str(
            "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |\n",
        );
        for (index, hypothesis) in report.decision.hypotheses.iter().enumerate() {
            let mut status = hypothesis
                .discarded
                .clone()
                .unwrap_or_else(|| "valid".to_string());
            if hypothesis.is_selection {
                status.push_str(" · selected");
            }
            if hypothesis.is_reference {
                status.push_str(" · reference");
            }
            if hypothesis.dominates_reference {
                status.push_str(" · dominated by the selection");
            }
            out.push_str(&format!(
                "| {} | {} | `{}` | {} | {:.2} | {:.3} | {:.4} | {} | {} | {} | {} | {} | {} |\n",
                index + 1,
                hypothesis.name,
                hypothesis.circuit,
                hypothesis.class,
                hypothesis.delta_aicc,
                hypothesis.weight,
                hypothesis.relative_rmse,
                hypothesis.parameters,
                hypothesis.identifiable,
                hypothesis
                    .max_discrepancy
                    .map_or("—".to_string(), |value| format!("{value:.4}")),
                hypothesis
                    .discrepancy_hz
                    .map_or("—".to_string(), |value| format!("{value:.4e}")),
                hypothesis.indistinguishable,
                status
            ));
        }
    }

    if let Some(selected) = report.selected_entry() {
        if let Some(fit) = report
            .fits
            .iter()
            .find(|fit| fit.circuit == selected.circuit)
        {
            out.push_str("\n## Selected-candidate parameters\n\n");
            out.push_str("| parameter | value | std. error | identifiable | at bound |\n");
            out.push_str("| --- | --- | --- | --- | --- |\n");
            for parameter in &fit.parameters {
                out.push_str(&format!(
                    "| {} | {:.6e} | {} | {} | {} |\n",
                    parameter.name,
                    parameter.value,
                    parameter
                        .std_error
                        .map_or("—".to_string(), |se| format!("{se:.3e}")),
                    parameter.identifiable,
                    parameter.at_bound
                ));
            }
        }
    }

    if let Some(uncertainty) = &report.uncertainty {
        out.push_str("\n## Uncertainty\n\n");
        if let Some(bootstrap) = &uncertainty.bootstrap {
            out.push_str(&format!(
                "Bootstrap ({} of {} samples):\n\n",
                bootstrap.successful, bootstrap.requested
            ));
            out.push_str(
                    "| parameter | nominal | bootstrap mean | std | 95% CI |\n| --- | --- | --- | --- | --- |\n",
                );
            for distribution in &bootstrap.parameters {
                let ci = distribution.ci95.map_or("—".to_string(), |(lo, hi)| {
                    format!("[{lo:.4e}, {hi:.4e}]")
                });
                out.push_str(&format!(
                    "| {} | {:.4e} | {:.4e} | {:.3e} | {} |\n",
                    distribution.name,
                    distribution.nominal,
                    distribution.mean,
                    distribution.std_error,
                    ci
                ));
            }
        }
        if !uncertainty.profiles.is_empty() {
            out.push_str(
                    "\nProfile likelihood (95 %):\n\n| parameter | nominal | CI95 |\n| --- | --- | --- |\n",
                );
            for profile in &uncertainty.profiles {
                let ci = profile.ci95.map_or("unbounded".to_string(), |(lo, hi)| {
                    format!("[{lo:.4e}, {hi:.4e}]")
                });
                out.push_str(&format!(
                    "| {} | {:.4e} | {} |\n",
                    profile.name, profile.nominal, ci
                ));
            }
        }
        if let Some(sensitivity) = &uncertainty.sensitivity {
            out.push_str("\nSensitivity (maximum relative parameter change):\n\n");
            for variant in &sensitivity.variants {
                out.push_str(&format!(
                    "- {}: {:.3}\n",
                    variant.name, variant.max_relative_change
                ));
            }
        }
        if let Some(stability) = &uncertainty.stability {
            let max_spread = stability
                .parameter_spread
                .iter()
                .copied()
                .fold(0.0, f64::max);
            out.push_str(&format!(
                "\nStability: {} runs, near-best fraction {:.2}, maximum relative spread {:.3}\n",
                stability.runs, stability.near_best_fraction, max_spread
            ));
        }
    }

    if !report.warnings.is_empty() {
        out.push_str("\n## Warnings\n\n");
        for warning in &report.warnings {
            out.push_str(&format!("- {warning}\n"));
        }
    }

    out.push_str("\n## Manifest\n\n");
    out.push_str(&format!(
        "- library {} · parser {} · backend {}\n",
        report.manifest.library_version, report.manifest.parser, report.manifest.backend
    ));
    out.push_str(&format!(
        "- source `{}` · taxonomy `{}` · config `{}` · model `{}`\n",
        short(&report.manifest.source_hash),
        short(&report.manifest.taxonomy_hash),
        short(&report.manifest.config_hash),
        report
            .manifest
            .model_hash
            .as_deref()
            .map(short)
            .unwrap_or("none")
    ));
    out.push_str(&format!(
        "- started {} · duration {} ms · seeds {:?}\n",
        report.manifest.started_at, report.manifest.duration_ms, report.manifest.seeds
    ));
    out
}
