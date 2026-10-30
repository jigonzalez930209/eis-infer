//! Offline topology-switching bootstrap from a stored analysis report.
//!
//! The report already carries the DRT evidence, the ranked Top-K and the
//! fitted parameters of every candidate. The parameter ranges are recomputed
//! with the same deterministic [`crate::candidates::data_ranges`] used during
//! generation, and the measured spectrum is re-imported only to supply the
//! frequency grid. Nothing is refitted except the bootstrap replicas.

use crate::candidates::data_ranges;
use crate::config::AnalysisConfig;
use crate::report::AnalysisReport;
use eis_core::Circuit;
use eis_fit::uncertainty::{
    topology_bootstrap, TopologyBootstrapReport, TopologyCandidate, UncertaintyConfig,
};

/// Options of the offline topology bootstrap.
#[derive(Clone, Copy, Debug)]
pub struct TopologyBootstrapOptions {
    /// Number of stored Top-K candidates to include.
    pub top_k: usize,
    /// Bootstrap replicas; zero returns an empty report.
    pub samples: usize,
    /// Index of the reference candidate whose residuals are resampled.
    pub reference: usize,
    /// Root seed of the residual bootstrap.
    pub seed: u64,
}

/// Runs a topology-switching bootstrap from a stored the legacy report report.
///
/// The report must have been produced from `spectrum_path`; the input hash is
/// checked before any fit. Candidates are the first `top_k` non-discarded
/// entries of the stored ranking, and their nominal parameters come from the
/// stored fits. The result is descriptive, not a calibrated probability.
///
/// # Errors
///
/// Fails when the report or spectrum cannot be read, the input hash differs,
/// fewer than two candidates are available, a candidate has no stored fit, or
/// the ranges/nominal vectors do not match the circuit.
pub fn topology_bootstrap_from_report(
    report_path: impl AsRef<std::path::Path>,
    spectrum_path: impl AsRef<std::path::Path>,
    options: TopologyBootstrapOptions,
) -> anyhow::Result<TopologyBootstrapReport> {
    anyhow::ensure!(options.top_k >= 2, "top_k must be at least two");
    let report = AnalysisReport::load_json(report_path)?;
    let imported = crate::pipeline::load_imported(spectrum_path, &AnalysisConfig::default())?;
    anyhow::ensure!(
        imported.provenance.source_hash == report.input.source_hash,
        "the spectrum does not match the report source hash"
    );
    let spectrum = imported.spectrum;
    let mut candidates = Vec::new();
    for ranked in report
        .ranked
        .iter()
        .filter(|entry| entry.discarded.is_none())
        .take(options.top_k)
    {
        let circuit: Circuit = ranked
            .circuit
            .parse()
            .map_err(|error| anyhow::anyhow!("invalid circuit {}: {error}", ranked.circuit))?;
        let fit = report
            .fits
            .iter()
            .find(|fit| fit.circuit == ranked.circuit)
            .ok_or_else(|| anyhow::anyhow!("no stored fit for {}", ranked.circuit))?;
        let nominal = fit
            .parameters
            .iter()
            .map(|parameter| parameter.value)
            .collect::<Vec<_>>();
        anyhow::ensure!(
            nominal.len() == circuit.param_count(),
            "candidate {} has {} parameters for {} values",
            ranked.name,
            circuit.param_count(),
            nominal.len()
        );
        let ranges = data_ranges(&circuit, &spectrum, &report.drt);
        candidates.push(TopologyCandidate {
            name: ranked.name.clone(),
            circuit,
            ranges,
            nominal,
        });
    }
    anyhow::ensure!(
        candidates.len() >= 2,
        "the report has fewer than two non-discarded candidates"
    );
    let config = UncertaintyConfig {
        bootstrap_samples: options.samples,
        seed: options.seed,
        ..UncertaintyConfig::default()
    };
    topology_bootstrap(&spectrum, &candidates, options.reference, &config)
}
