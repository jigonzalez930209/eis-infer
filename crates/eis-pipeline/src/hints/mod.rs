//! Researcher hints: what the run says about the measurement and what to
//! change in the next iteration.
//!
//! The hints are derived from the same report the decision uses. They never
//! change the answer: they explain which property of the measurement limited
//! the analysis and which concrete action (extend the band, add points,
//! average more cycles, thermostat, measure at a frequency, add a topology)
//! is most likely to improve the next run.
//!
//! Every hint carries a stable `code`, a severity, a priority, the stage that
//! produced it, the evidence and the expected effect. The list is sorted by
//! priority, so the first hint is the recommended next step.

use crate::report::AnalysisReport;
use crate::trace::TraceEvidence;
use serde::{Deserialize, Serialize};

mod coverage;
mod fit;
mod outcome;
mod quality;

use coverage::{coverage_hints, drt_hints, experiment_hints, metadata_hints};
use fit::{decision_hints, fit_hints, ranking_hints};
use outcome::{ml_hints, reference_hints, uncertainty_hints};
use quality::{kk_hints, quality_hints};

/// How urgent a hint is.
#[derive(Clone, Copy, Debug, PartialEq, Eq, PartialOrd, Ord, Serialize, Deserialize)]
pub enum HintSeverity {
    Critical,
    Warning,
    Info,
}

/// One actionable observation about the measurement or the analysis.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Hint {
    /// Stable identifier (`QC_NOISE`, `DESIGN_NEXT_MEASUREMENT`, ...).
    pub code: String,
    pub severity: HintSeverity,
    /// Pipeline stage that produced it.
    pub stage: String,
    /// 1 is the most urgent.
    pub priority: u8,
    pub title: String,
    pub detail: String,
    /// What to change in the next measurement or analysis.
    pub action: String,
    /// What the change is expected to improve.
    pub expected_effect: String,
    /// Frequencies the hint refers to, when it has a specific band.
    pub frequencies_hz: Vec<f64>,
    pub evidence: Vec<TraceEvidence>,
}

impl Hint {
    fn with_evidence(mut self, evidence: Vec<TraceEvidence>) -> Self {
        self.evidence = evidence;
        self
    }

    fn with_frequencies(mut self, frequencies: Vec<f64>) -> Self {
        self.frequencies_hz = frequencies;
        self
    }
}

/// The hint list of one analysis, with the recommended next step.
#[derive(Clone, Debug, Default, PartialEq, Serialize, Deserialize)]
pub struct HintReport {
    pub hints: Vec<Hint>,
    /// Human-readable count by severity.
    pub summary: String,
    /// The highest-priority actionable hint, phrased as the next measurement.
    pub next_measurement: Option<String>,
}

impl HintReport {
    /// Derives the hints from a completed report.
    ///
    /// The function is pure and deterministic: it reads the report and never
    /// re-runs a stage.
    pub fn derive(report: &AnalysisReport) -> Self {
        let mut hints = Vec::new();
        quality_hints(report, &mut hints);
        kk_hints(report, &mut hints);
        drt_hints(report, &mut hints);
        coverage_hints(report, &mut hints);
        fit_hints(report, &mut hints);
        ranking_hints(report, &mut hints);
        decision_hints(report, &mut hints);
        reference_hints(report, &mut hints);
        uncertainty_hints(report, &mut hints);
        ml_hints(report, &mut hints);
        metadata_hints(report, &mut hints);
        experiment_hints(report, &mut hints);
        deduplicate(&mut hints);
        hints.sort_by(|a, b| {
            a.priority
                .cmp(&b.priority)
                .then(a.severity.cmp(&b.severity))
                .then(a.code.cmp(&b.code))
        });
        let critical = hints
            .iter()
            .filter(|hint| hint.severity == HintSeverity::Critical)
            .count();
        let warning = hints
            .iter()
            .filter(|hint| hint.severity == HintSeverity::Warning)
            .count();
        let info = hints.len() - critical - warning;
        let summary =
            format!("{critical} critical, {warning} warning(s), {info} informational hint(s)");
        let next_measurement = hints.iter().find_map(|hint| {
            (!hint.action.is_empty()).then(|| format!("{}: {}", hint.title, hint.action))
        });
        Self {
            hints,
            summary,
            next_measurement,
        }
    }

    /// Hints whose code matches `code`.
    pub fn by_code<'a>(&'a self, code: &'a str) -> impl Iterator<Item = &'a Hint> {
        self.hints.iter().filter(move |hint| hint.code == code)
    }
}

/// Removes a generic experiment hint when the specific measurement hint
/// already carries the same action.
fn deduplicate(hints: &mut Vec<Hint>) {
    let has_drift = hints.iter().any(|hint| hint.code == "QC_DRIFT")
        || hints.iter().any(|hint| hint.code == "KK_DRIFT");
    if has_drift {
        hints.retain(|hint| hint.code != "EXPERIMENT_STABILIZE");
    }
}

#[allow(clippy::too_many_arguments)]
pub(super) fn hint(
    code: &str,
    severity: HintSeverity,
    stage: &str,
    priority: u8,
    title: impl Into<String>,
    detail: impl Into<String>,
    action: impl Into<String>,
    expected_effect: impl Into<String>,
) -> Hint {
    Hint {
        code: code.to_string(),
        severity,
        stage: stage.to_string(),
        priority,
        title: title.into(),
        detail: detail.into(),
        action: action.into(),
        expected_effect: expected_effect.into(),
        frequencies_hz: Vec::new(),
        evidence: Vec::new(),
    }
}

pub(super) fn ev(key: &str, value: impl ToString) -> TraceEvidence {
    TraceEvidence {
        key: key.to_string(),
        value: value.to_string(),
    }
}

/// The selected ranked entry and its fit, when both exist.
pub(super) fn selected_fit(
    report: &AnalysisReport,
) -> Option<(
    &eis_fit::stats::RankedCandidate,
    &eis_fit::fitting::FitResult,
)> {
    let code = report.decision.selected_circuit.as_deref()?;
    let ranked = report
        .ranked
        .iter()
        .find(|entry| entry.circuit == code && entry.discarded.is_none())?;
    let fit = report.fits.iter().find(|fit| fit.circuit == code)?;
    Some((ranked, fit))
}
