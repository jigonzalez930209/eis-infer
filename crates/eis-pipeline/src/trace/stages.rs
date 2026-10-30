//! The early stages of the trace: ingestion, quality, Lin-KK, DRT,
//! candidate generation and fitting.

use super::{decision, evidence, stage, TraceStage};
use crate::report::AnalysisReport;
use eis_core::ingest::ImportedSpectrum;
use std::collections::BTreeMap;

pub(super) fn ingest_stage(
    report: &AnalysisReport,
    imported: &ImportedSpectrum,
) -> Option<TraceStage> {
    let mut operations: BTreeMap<String, usize> = BTreeMap::new();
    for transformation in &imported.provenance.transformations {
        *operations
            .entry(transformation.operation.clone())
            .or_default() += 1;
    }
    let transformations = operations
        .iter()
        .map(|(operation, count)| evidence(operation, count))
        .collect::<Vec<_>>();
    let mut decisions = Vec::new();
    if operations.is_empty() {
        decisions.push(decision(
            "kept as parsed",
            "the scanner recognised the table and applied no transformation",
            Vec::new(),
            vec![evidence("parser", &imported.provenance.parser)],
        ));
    } else {
        decisions.push(decision(
            "normalized",
            format!(
                "the scanner applied {} transformation(s); the input columns, units and sign were resolved before the physics",
                imported.provenance.transformations.len()
            ),
            vec!["reject the file".to_string()],
            transformations,
        ));
    }
    if let Some(sign) = imported
        .provenance
        .transformations
        .iter()
        .find(|transformation| transformation.operation.contains("sign"))
    {
        decisions.push(decision(
            "imaginary sign",
            format!("sign convention resolved: {}", sign.reason),
            vec![
                "capacitive-negative".to_string(),
                "capacitive-positive".to_string(),
            ],
            vec![evidence("operation", &sign.operation)],
        ));
    }
    Some(stage(
        "ingest",
        "ok",
        format!(
            "{} points from {:.4} Hz to {:.4} Hz; {} transformation(s)",
            report.input.point_count,
            report.input.frequency_min_hz,
            report.input.frequency_max_hz,
            imported.provenance.transformations.len()
        ),
        decisions,
    ))
}

pub(super) fn quality_stage(report: &AnalysisReport) -> Option<TraceStage> {
    let quality = &report.quality;
    let status = if quality.usable_for_fitting {
        "ok"
    } else {
        "rejected"
    };
    let mut decisions = vec![decision(
        if quality.usable_for_fitting {
            "usable for fitting"
        } else {
            "not usable for fitting"
        },
        if quality.warnings.is_empty() {
            "the density, gaps, outliers, noise and continuity checks passed".to_string()
        } else {
            quality.warnings.join("; ")
        },
        vec!["continue with warnings".to_string(), "abstain".to_string()],
        vec![
            evidence("quality_score", format!("{:.3}", quality.quality_score)),
            evidence("points", quality.point_count),
            evidence(
                "frequency_decades",
                format!("{:.2}", quality.frequency_decades),
            ),
            evidence(
                "points_per_decade",
                format!("{:.2}", quality.points_per_decade),
            ),
            evidence("noise", format!("{:.4}", quality.estimated_noise)),
            evidence("outliers", quality.outlier_indices.len()),
            evidence("gaps", quality.missing_frequency_count),
            evidence("duplicates", quality.duplicate_count),
            evidence("drift", quality.suspected_drift),
            evidence("saturation", quality.saturation),
        ],
    )];
    if quality.suspected_drift {
        decisions.push(decision(
            "drift suspected",
            "the low-frequency tail is not stationary across the sweep",
            Vec::new(),
            vec![evidence(
                "continuity_phase",
                format!("{:.3}", quality.phase_continuity),
            )],
        ));
    }
    Some(stage(
        "quality",
        status,
        format!(
            "score {:.3}; {} point(s); {:.2} points/decade",
            quality.quality_score, quality.point_count, quality.points_per_decade
        ),
        decisions,
    ))
}

pub(super) fn kk_stage(report: &AnalysisReport) -> Option<TraceStage> {
    let kk = &report.lin_kk;
    let status = match kk.status.as_str() {
        "pass" => "ok",
        "conditional_pass" => "warning",
        _ => "rejected",
    };
    let reason = match kk.status.as_str() {
        "pass" => "the residual is inside the pass threshold (0.02)".to_string(),
        "conditional_pass" if kk.approximation_limited => {
            "the residual is above the pass threshold (0.02) but still decreases with the ladder size: the finite RC approximation limits it, not a physical inconsistency; the measurement is usable with an alert".to_string()
        }
        "conditional_pass" => {
            "the residual is above 0.02 but inside the conditional threshold (0.05); the measurement is usable with an alert".to_string()
        }
        _ => "the residual is above 0.05: the spectrum is not consistent with a linear, causal system".to_string(),
    };
    Some(stage(
        "lin_kk",
        status,
        format!(
            "status {}; global RMS {:.4}; low band {:.4}; high band {:.4}",
            kk.status, kk.relative_rms, kk.low_frequency_residual, kk.high_frequency_residual
        ),
        vec![decision(
            format!("Lin-KK {}", kk.status),
            reason,
            vec!["continue".to_string(), "abstain".to_string()],
            vec![
                evidence("relative_rms", format!("{:.4}", kk.relative_rms)),
                evidence("low_band", format!("{:.4}", kk.low_frequency_residual)),
                evidence("mid_band", format!("{:.4}", kk.mid_frequency_residual)),
                evidence("high_band", format!("{:.4}", kk.high_frequency_residual)),
                evidence("terms", kk.terms),
                evidence("suspected_drift", kk.suspected_drift),
            ],
        )],
    ))
}

pub(super) fn drt_stage(report: &AnalysisReport) -> Option<TraceStage> {
    let drt = &report.drt;
    let tau_min = 1.0 / (2.0 * std::f64::consts::PI * report.input.frequency_max_hz);
    let tau_max = 1.0 / (2.0 * std::f64::consts::PI * report.input.frequency_min_hz);
    let in_band = drt.in_band_peaks(tau_min, tau_max);
    let mut decisions = vec![decision(
        format!("{} in-band peak(s)", in_band.len()),
        "the DRT distribution is inverted with second-order regularization; only peaks inside the measured band drive the candidate shapes",
        vec!["no structural proposal".to_string()],
        vec![
            evidence("peaks", drt.peaks.len()),
            evidence("in_band_peaks", in_band.len()),
            evidence("discarded_peaks", drt.discarded_peaks.len()),
            evidence("residual_rms", format!("{:.4}", drt.residual_rms)),
            evidence("regularization", format!("{:.3e}", drt.regularization)),
            evidence("polarization_resistance_ohm", format!("{:.3}", drt.polarization_resistance_ohm)),
            evidence("inductive", drt.inductive),
        ],
    )];
    if drt.peaks.len() > 3 {
        decisions.push(decision(
            "many relaxation processes",
            format!(
                "the DRT resolves {} peaks; the structural enumeration stops at three arcs",
                drt.peaks.len()
            ),
            vec!["keep the published shapes".to_string()],
            vec![evidence("peaks", drt.peaks.len())],
        ));
    }
    if drt.inductive {
        decisions.push(decision(
            "inductance proposed",
            "the spectrum has inductive points at high frequency; the L0 series variants enter the pool",
            Vec::new(),
            vec![evidence("fitted_inductance_h", format!("{:.3e}", drt.inductance_h))],
        ));
    }
    Some(stage(
        "drt",
        if drt.warnings.is_empty() {
            "ok"
        } else {
            "warning"
        },
        format!(
            "{} peak(s), {} in band; R_pol {:.3} Ω; inductive {}",
            drt.peaks.len(),
            in_band.len(),
            drt.polarization_resistance_ohm,
            drt.inductive
        ),
        decisions,
    ))
}

pub(super) fn candidates_stage(report: &AnalysisReport) -> Option<TraceStage> {
    let manifest = &report.manifest.candidates;
    if report.ranked.is_empty() && manifest.count == 0 {
        return Some(stage(
            "candidates",
            "skipped",
            "diagnostic mode: no candidate was generated",
            Vec::new(),
        ));
    }
    let sources = manifest
        .sources
        .iter()
        .map(|(source, count)| evidence(source, count))
        .collect::<Vec<_>>();
    Some(stage(
        "candidates",
        "ok",
        format!(
            "{} candidate(s) fitted from {} source tier(s)",
            manifest.count,
            manifest.sources.len()
        ),
        vec![decision(
            "candidate pool built",
            "the heuristics, the literature library, the DRT evidence, the structural enumeration and the ML proposals were merged by circuit code",
            vec!["a narrower pool".to_string()],
            sources,
        )],
    ))
}

pub(super) fn fitting_stage(
    report: &AnalysisReport,
    candidates: usize,
    successful: usize,
) -> Option<TraceStage> {
    if candidates == 0 {
        return Some(stage(
            "fitting",
            "skipped",
            "no candidate to fit",
            Vec::new(),
        ));
    }
    let failed = candidates.saturating_sub(successful);
    Some(stage(
        "fitting",
        if failed == 0 { "ok" } else { "warning" },
        format!("{successful} of {candidates} candidate(s) produced a fit; {failed} failed"),
        vec![decision(
            if failed == 0 {
                "all candidates fitted"
            } else {
                "some candidates failed"
            },
            if failed == 0 {
                "every candidate converged or reached a stationary point inside the evaluation budget".to_string()
            } else {
                "a failed fit is recorded as a warning and the candidate is excluded; the rest of the ranking is unaffected".to_string()
            },
            vec!["abort the run".to_string()],
            vec![
                evidence("candidates", candidates),
                evidence("successful", successful),
                evidence("failed", failed),
                evidence("multistarts", report.manifest.seeds.len()),
            ],
        )],
    ))
}
