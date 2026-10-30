//! Coverage, DRT, metadata and experiment-design hints.

use super::{ev, hint, Hint, HintSeverity};
use crate::report::AnalysisReport;

pub(super) fn drt_hints(report: &AnalysisReport, hints: &mut Vec<Hint>) {
    let drt = &report.drt;
    if drt.peaks.is_empty() {
        hints.push(
            hint(
                "DRT_NO_PEAKS",
                HintSeverity::Info,
                "drt",
                3,
                "The DRT resolves no relaxation",
                "The distribution has no persistent peak inside the measured band; the structural search is blind.",
                "Extend the band or increase the point density around the expected process before relying on the structural candidates.",
                "A resolved peak opens the DRT-driven candidate families.",
            )
            .with_evidence(vec![ev("peaks", 0)]),
        );
    }
    if drt.peaks.len() >= 4 {
        hints.push(
            hint(
                "DRT_MANY_PEAKS",
                HintSeverity::Warning,
                "drt",
                2,
                "More relaxation processes than the enumeration covers",
                format!(
                    "The DRT resolves {} peaks; the structural enumeration stops at three arcs.",
                    drt.peaks.len()
                ),
                "Split the measurement by temperature/SoC or add a four-arc topology to the library before expecting the pool to cover it.",
                "The candidate pool cannot reach a four-arc answer it never generates.",
            )
            .with_evidence(vec![ev("peaks", drt.peaks.len())]),
        );
    }
    if let (Some(first), Some(last)) = (drt.tau_s.first(), drt.tau_s.last()) {
        let fast = drt.peaks.iter().find(|peak| peak.tau_s <= first * 1.1);
        if let Some(peak) = fast {
            hints.push(
                hint(
                    "DRT_FAST_BOUNDARY",
                    HintSeverity::Warning,
                    "drt",
                    2,
                    "A relaxation piles up at the fast boundary",
                    format!(
                        "A peak sits at τ = {:.3e} s, next to the fastest grid cell.",
                        peak.tau_s
                    ),
                    "Extend the high-frequency limit so the process has a cell of its own.",
                    "The peak stops being a boundary artefact and its time constant becomes identifiable.",
                )
                .with_evidence(vec![ev("tau_s", format!("{:.3e}", peak.tau_s))]),
            );
        }
        let slow = drt.peaks.iter().find(|peak| peak.tau_s >= last * 0.9);
        if let Some(peak) = slow {
            hints.push(
                hint(
                    "DRT_SLOW_BOUNDARY",
                    HintSeverity::Warning,
                    "drt",
                    2,
                    "A relaxation piles up at the slow boundary",
                    format!(
                        "A peak sits at τ = {:.3e} s, next to the slowest grid cell.",
                        peak.tau_s
                    ),
                    "Extend the low-frequency limit; the slowest process is at or below the sweep's edge.",
                    "The slow process gets a resolved time constant instead of a boundary pile-up.",
                )
                .with_evidence(vec![ev("tau_s", format!("{:.3e}", peak.tau_s))]),
            );
        }
    }
    if !drt.discarded_peaks.is_empty() {
        hints.push(
            hint(
                "DRT_UNSTABLE_PEAKS",
                HintSeverity::Info,
                "drt",
                3,
                "Peaks rejected by the persistence criterion",
                format!(
                    "{} candidate peak(s) did not survive the regularization grid.",
                    drt.discarded_peaks.len()
                ),
                "Increase the point density or the frequency band; an unstable peak is not a process to fit.",
                "A stable distribution is a better basis for the structural pool.",
            )
            .with_evidence(vec![ev("discarded_peaks", drt.discarded_peaks.len())]),
        );
    }
    if drt.inductive {
        hints.push(
            hint(
                "DRT_INDUCTIVE",
                HintSeverity::Info,
                "drt",
                4,
                "Inductive high-frequency behaviour",
                format!(
                    "A series inductance of {:.3e} H is fitted with the distribution.",
                    drt.inductance_h
                ),
                "Keep the high-frequency points and check the lead geometry; the inductance is part of the cell response.",
                "An explicit L0 keeps the arcs from absorbing the lead inductance.",
            )
            .with_evidence(vec![ev("inductance_h", format!("{:.3e}", drt.inductance_h))]),
        );
    }
    if drt.residual_rms > 0.02 {
        hints.push(
            hint(
                "DRT_RESIDUAL",
                HintSeverity::Warning,
                "drt",
                3,
                "The DRT does not reproduce the spectrum",
                format!(
                    "The DRT residual RMS is {:.3}; the distribution misses part of the measurement.",
                    drt.residual_rms
                ),
                "Widen the band or revisit the noise level; the DRT is a diagnostic, but a poor fit hides processes.",
                "A DRT that describes the data is a reliable evidence source for the candidate shapes.",
            )
            .with_evidence(vec![ev("residual_rms", format!("{:.4}", drt.residual_rms))]),
        );
    }
}

pub(super) fn coverage_hints(report: &AnalysisReport, hints: &mut Vec<Hint>) {
    let input = &report.input;
    if input.frequency_min_hz > 0.01 {
        hints.push(
            hint(
                "COVERAGE_LOW_FREQUENCY",
                HintSeverity::Warning,
                "coverage",
                2,
                "The sweep stops before the slowest process",
                format!(
                    "The lowest measured frequency is {:.3e} Hz (τ ≈ {:.1} s).",
                    input.frequency_min_hz,
                    1.0 / (2.0 * std::f64::consts::PI * input.frequency_min_hz)
                ),
                "Extend the sweep to 10 mHz or lower if the process is still moving.",
                "Processes slower than 1/f_min are invisible to the DRT and the fit.",
            )
            .with_evidence(vec![ev(
                "frequency_min_hz",
                format!("{:.3e}", input.frequency_min_hz),
            )]),
        );
    }
    if input.frequency_max_hz < 10_000.0 {
        hints.push(
            hint(
                "COVERAGE_HIGH_FREQUENCY",
                HintSeverity::Warning,
                "coverage",
                3,
                "The sweep stops before the ohmic region is complete",
                format!(
                    "The highest measured frequency is {:.3e} Hz.",
                    input.frequency_max_hz
                ),
                "Extend the high-frequency limit to at least 10 kHz (100 kHz when the instrument allows it).",
                "The series resistance and the lead inductance separate from the first arc.",
            )
            .with_evidence(vec![ev("frequency_max_hz", format!("{:.3e}", input.frequency_max_hz))]),
        );
    }
    if input.point_count < 30 {
        hints.push(
            hint(
                "COVERAGE_POINTS",
                HintSeverity::Info,
                "coverage",
                4,
                "Few measured points",
                format!("The spectrum has {} points.", input.point_count),
                "Aim for 40–80 points across the band, denser around the arcs.",
                "More points stabilise the covariance and the AICc comparison.",
            )
            .with_evidence(vec![ev("point_count", input.point_count)]),
        );
    }
}

pub(super) fn metadata_hints(report: &AnalysisReport, hints: &mut Vec<Hint>) {
    let metadata = &report.metadata;
    let empty = metadata.experiment_id.is_none()
        && metadata.sample_id.is_none()
        && metadata.laboratory_id.is_none()
        && metadata.instrument_id.is_none()
        && metadata.temperature_c.is_none()
        && metadata.state_of_charge.is_none();
    if empty {
        hints.push(
            hint(
                "METADATA_MISSING",
                HintSeverity::Info,
                "metadata",
                4,
                "No experimental metadata",
                "The run carries no experiment, sample, instrument, temperature or SoC metadata.",
                "Attach a `<file>.metadata.json` sidecar; the trace and the comparison across iterations depend on it.",
                "Metadata makes runs comparable and the hints specific to the condition.",
            ),
        );
    }
}

pub(super) fn experiment_hints(report: &AnalysisReport, hints: &mut Vec<Hint>) {
    let quality = &report.quality;
    let kk = &report.lin_kk;
    if quality.estimated_noise > 0.02 || kk.status != "pass" {
        hints.push(
            hint(
                "EXPERIMENT_REPLICATE",
                HintSeverity::Warning,
                "experiment",
                2,
                "Repeat the sweep",
                "The noise level or the KK verdict is not at the pass level.",
                "Measure the same condition twice and compare the parameters; quote the between-run spread.",
                "A replicate separates instrument noise from a real condition effect.",
            ),
        );
    }
    if kk.status == "fail" || kk.high_frequency_residual > 0.05 {
        hints.push(
            hint(
                "EXPERIMENT_AMPLITUDE",
                HintSeverity::Warning,
                "experiment",
                2,
                "Check the linearity with the excitation amplitude",
                "The KK residual or the high-frequency band suggests a non-linear or non-stationary response.",
                "Repeat at half the AC amplitude and compare; a linear response does not move with the amplitude.",
                "Linearity is a precondition of the equivalent-circuit model.",
            ),
        );
    }
    if quality.suspected_drift || kk.suspected_drift {
        hints.push(
            hint(
                "EXPERIMENT_STABILIZE",
                HintSeverity::Warning,
                "experiment",
                1,
                "Let the cell stabilise before the sweep",
                "The low-frequency band is not stationary.",
                "Wait for a stable open-circuit potential, thermostat the cell and repeat the low-frequency end.",
                "Stationarity is what makes the low-frequency points comparable.",
            ),
        );
    }
    if report.manifest.reference.is_none() {
        hints.push(
            hint(
                "EXPERIMENT_REFERENCE",
                HintSeverity::Info,
                "experiment",
                4,
                "No reference model supplied",
                "The run has no `--reference-expression`, so the hypothesis table has no published-model row.",
                "Pass the published circuit as `--reference-expression` to audit the answer against it.",
                "A reference turns the answer into a non-inferiority statement.",
            ),
        );
    }
}
