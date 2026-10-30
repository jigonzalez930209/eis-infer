//! Multistart summary of a the result contract report.
//!
//! The summary is a compact view of the selected candidate's diagnostics: the
//! start counts, the lineage of the fit and the basin clustering. It never
//! refits and never invents a missing diagnostic.

use super::{BasinSweepEntry, MultistartSummary, StartDiagnostic};
use crate::report::AnalysisReport;

/// Builds the the result contract multistart block from the the legacy report diagnostics.
pub(super) fn multistart_summary(report: &AnalysisReport) -> MultistartSummary {
    let selected = report.decision.selected_circuit.as_deref();
    let index = report
        .fits
        .iter()
        .position(|fit| selected.is_some_and(|circuit| fit.circuit == circuit))
        .or_else(|| (!report.fits.is_empty()).then_some(0));
    let diagnostics = index
        .and_then(|index| report.fit_diagnostics.get(index))
        .and_then(Option::as_ref);
    let root_seed = report
        .manifest
        .seed
        .or_else(|| report.manifest.seeds.first().copied());
    match diagnostics {
        Some(diagnostics) => MultistartSummary {
            available: !diagnostics.starts.is_empty(),
            root_seed,
            starts_requested: report.manifest.multistarts,
            starts_observed: Some(diagnostics.starts_observed),
            starts_valid: Some(diagnostics.starts_valid),
            starts_converged: Some(diagnostics.starts_converged),
            unique_solutions: Some(diagnostics.unique_solutions),
            approximate_basins: Some(diagnostics.approximate_basins),
            basin_count: Some(diagnostics.basin_count),
            supported_basins: Some(diagnostics.supported_basins),
            multimodal: Some(diagnostics.multimodal),
            basin_sweep: diagnostics
                .basin_sweep
                .iter()
                .map(|entry| BasinSweepEntry {
                    threshold: entry.threshold,
                    basins: entry.basins,
                    supported_basins: entry.supported_basins,
                    multimodal: entry.multimodal,
                })
                .collect(),
            starts: diagnostics
                .starts
                .iter()
                .map(|start| StartDiagnostic {
                    start_index: start.start_index,
                    root_seed: Some(start.root_seed),
                    start_seed: start.start_seed,
                    screening_cost: finite(start.screening_cost),
                    final_cost: finite(start.final_cost),
                    refined: start.refined,
                    converged: Some(start.converged),
                    stalled: Some(start.stalled),
                    iterations: Some(start.iterations),
                    initial_parameters: start.initial_parameters.clone(),
                    final_parameters: start.final_parameters.clone(),
                })
                .collect(),
            note: diagnostics.note.clone(),
        },
        None => MultistartSummary {
            available: false,
            root_seed,
            starts_requested: report.manifest.multistarts,
            starts_observed: None,
            starts_valid: None,
            starts_converged: None,
            unique_solutions: None,
            approximate_basins: None,
            basin_count: None,
            supported_basins: None,
            multimodal: None,
            basin_sweep: Vec::new(),
            starts: Vec::new(),
            note: "No multistart diagnostics were preserved for this report.".to_string(),
        },
    }
}

fn finite(value: f64) -> Option<f64> {
    value.is_finite().then_some(value)
}
