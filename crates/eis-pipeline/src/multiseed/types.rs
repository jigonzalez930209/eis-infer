//! Types and output documents of the deterministic multiseed panel.

use crate::report::model::analysis::DecisionState;
use anyhow::{Context, Result};
use serde::{Deserialize, Serialize};
use std::collections::BTreeMap;
use std::path::Path;

/// Frozen standard scientific panel.
pub const STANDARD_SEEDS: [u64; 11] = [42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
/// Frozen critical/audit panel.
pub const CRITICAL_SEEDS: [u64; 20] = [
    42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19,
];
/// Protocol identifier written into every consensus document.
pub const PROTOCOL: &str = "dmcf";

/// Seed panel selector.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum SeedPanel {
    Standard,
    Critical,
}

impl SeedPanel {
    /// Frozen seed list of the panel.
    pub fn seeds(self) -> &'static [u64] {
        match self {
            Self::Standard => &STANDARD_SEEDS,
            Self::Critical => &CRITICAL_SEEDS,
        }
    }

    /// Human-readable label.
    pub fn label(self) -> &'static str {
        match self {
            Self::Standard => "standard",
            Self::Critical => "critical",
        }
    }
}

/// One failed seed run.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct SeedFailure {
    pub seed: u64,
    pub error: String,
}

/// One canonical model in the consensus.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ConsensusModel {
    pub canonical: String,
    pub class: String,
    pub circuit: String,
    pub parameters: usize,
    pub top1_frequency: f64,
    pub top5_frequency: f64,
    pub median_rank: Option<f64>,
    pub median_aicc: Option<f64>,
    pub aicc_iqr: Option<f64>,
    pub certification_rate: f64,
    pub test_rmse_median: Option<f64>,
    pub parameter_interpretation: String,
}

/// Descriptive decision for the consensus.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ConsensusDecision {
    pub state: DecisionState,
    pub reason_codes: Vec<String>,
    pub primary_model: Option<String>,
    pub calibrated_probability: bool,
    pub note: String,
}

/// Consensus block of one spectrum.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct MultiseedConsensus {
    pub protocol: String,
    pub panel: String,
    pub seeds: Vec<u64>,
    pub starts_per_seed: usize,
    pub runs_requested: usize,
    pub runs_successful: usize,
    pub runs_failed: usize,
    pub failures: Vec<SeedFailure>,
    pub primary_model: Option<String>,
    pub primary_is_unique_claim: bool,
    pub modal_frequency: f64,
    pub modal_margin: f64,
    pub entropy: Option<f64>,
    pub normalized_entropy: Option<f64>,
    pub top5_jaccard_median: Option<f64>,
    pub candidate_set_stability: Option<f64>,
    pub aicc_order_stability: Option<f64>,
    pub causes: BTreeMap<String, f64>,
    pub prediction_class: Option<String>,
    pub models: Vec<ConsensusModel>,
    pub decision: ConsensusDecision,
}

/// Complete JSON/Markdown document.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct MultiseedReport {
    pub schema_version: String,
    pub protocol: String,
    pub spectrum_id: String,
    pub dataset_hash: String,
    pub consensus: MultiseedConsensus,
}

impl MultiseedReport {
    /// Writes `multiseed_consensus.json` and `multiseed_consensus.md`.
    pub fn write(&self, output: &Path) -> Result<()> {
        std::fs::create_dir_all(output)?;
        std::fs::write(
            output.join("multiseed_consensus.json"),
            serde_json::to_string_pretty(self)? + "\n",
        )
        .context("writing multiseed_consensus.json")?;
        std::fs::write(output.join("multiseed_consensus.md"), self.to_markdown())
            .context("writing multiseed_consensus.md")?;
        Ok(())
    }

    /// Human-readable consensus report.
    pub fn to_markdown(&self) -> String {
        let c = &self.consensus;
        let mut lines = vec![
            "# Deterministic multiseed consensus".to_string(),
            String::new(),
            format!("**Protocol:** `{}`", c.protocol),
            format!("**Spectrum:** `{}`", self.spectrum_id),
            format!("**Panel:** {} ({} seeds)", c.panel, c.seeds.len()),
            format!("**Starts per seed:** {}", c.starts_per_seed),
            format!(
                "**Runs:** {}/{} successful, {} failed",
                c.runs_successful, c.runs_requested, c.runs_failed
            ),
            format!(
                "**Decision:** `{:?}` — {}",
                c.decision.state, c.decision.note
            ),
            format!(
                "**Modal frequency:** {:.3}; **margin:** {:.3}; **entropy:** {}",
                c.modal_frequency,
                c.modal_margin,
                c.entropy.map_or("n/a".to_string(), |value| format!("{value:.3}"))
            ),
            format!(
                "**Top-5 Jaccard median:** {}; **candidate-set stability:** {}; **AICc-order stability:** {}",
                opt(c.top5_jaccard_median),
                opt(c.candidate_set_stability),
                opt(c.aicc_order_stability)
            ),
            String::new(),
            "| model | top-1 | top-5 | median rank | median AICc | AICc IQR | certified | test RMSE | parameters |".to_string(),
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |".to_string(),
        ];
        for model in &c.models {
            lines.push(format!(
                "| `{}` | {:.3} | {:.3} | {} | {} | {} | {:.3} | {} | {} |",
                model.canonical,
                model.top1_frequency,
                model.top5_frequency,
                opt(model.median_rank),
                opt(model.median_aicc),
                opt(model.aicc_iqr),
                model.certification_rate,
                opt(model.test_rmse_median),
                model.parameter_interpretation
            ));
        }
        lines.push(String::new());
        lines
            .push("Seed frequency is a descriptive vote, not a posterior probability.".to_string());
        lines.join("\n") + "\n"
    }
}

fn opt(value: Option<f64>) -> String {
    value.map_or("n/a".to_string(), |value| format!("{value:.4}"))
}
