//! Hypothesis-table rendering for the `eis` binary.

use eis_pipeline::AnalysisReport;

/// Prints the hypothesis table: every fitted model with its evidence and its
/// impedance discrepancy against the selection.
///
/// The last column is the one that matters for the reader: a model marked
/// indistinguishable cannot be told apart from the selection by this
/// measurement, so the choice between them is a convention, not a finding.
/// A reference *dominated* by the selection is the complementary case: the
/// selection is a better description of the same measurement.
pub(crate) fn print_hypotheses(report: &AnalysisReport) {
    if report.decision.hypotheses.is_empty() {
        return;
    }
    println!("hypotheses:");
    for hypothesis in &report.decision.hypotheses {
        let discrepancy = hypothesis
            .max_discrepancy
            .map_or("—".to_string(), |value| format!("{value:.4}"));
        let omega = hypothesis
            .discrepancy_hz
            .map_or("—".to_string(), |value| format!("{value:.4e}"));
        let marker = if hypothesis.is_selection && hypothesis.is_reference {
            "selected+reference"
        } else if hypothesis.is_selection {
            "selected"
        } else if hypothesis.is_reference && hypothesis.dominates_reference {
            "reference (dominated by the selection)"
        } else if hypothesis.is_reference {
            "reference"
        } else if hypothesis.indistinguishable {
            "indistinguishable"
        } else {
            "distinguishable"
        };
        println!(
            "  {:<24} dAICc={:>7.2} weight={:.3} rmse={:.4} maxdZ={} w*={} {}",
            hypothesis.name,
            hypothesis.delta_aicc,
            hypothesis.weight,
            hypothesis.relative_rmse,
            discrepancy,
            omega,
            marker
        );
    }
}
