//! Synthetic-truth benchmark: runs the engine on a bank with a known
//! generating circuit per spectrum and scores the decisions.
//!
//! A bank is a directory with `spectra/<id>.csv` and a `truth.csv` with the
//! columns `id`, `family`, `expression` and `parameters` (a JSON array in
//! depth-first order) — the `frozen500` and `eisbench-d` layout.
//!
//! [`run_bank`] analyses every spectrum without a stored `report.json`
//! (an interrupted run resumes) and [`score_bank`] scores the stored
//! reports, so runs of different engine versions are scored by one
//! definition:
//!
//! - `top1`: the decision is the generating topology
//!   ([`commutative_signature`]);
//! - `top1_identifiable`: the decision is the generating topology or its
//!   in-band identifiable form ([`eis_core::limits::in_band_form`]);
//! - `top5` / `top5_identifiable`: the same against the raw Top-5;
//! - `in_pool`: the generating topology was fitted at all;
//! - `in_window`: it was fitted within [`WINDOW`] AICc of the raw winner;
//! - `answered`: the decision is not an abstention.

mod command;
pub mod stability;

pub use command::{command, compare, BenchArgs};

use crate::config::AnalysisConfig;
use eis_core::{commutative_signature, in_band_form, Band, Circuit, IngestConfig};
use serde::{Deserialize, Serialize};
use serde_json::Value;
use std::collections::{BTreeMap, HashSet};
use std::path::{Path, PathBuf};
use std::time::Instant;

/// The ΔAICc window of `in_window` (the production parsimony window).
pub const WINDOW: f64 = 8.0;

/// One row of a bank's `truth.csv`.
///
/// A synthetic bank carries `family` and the generating `parameters`; a
/// labelled real bank carries a `label` (the published circuit's family)
/// and no parameters. The row's family is `family`, else `label`.
#[derive(Clone, Debug, Deserialize)]
pub struct TruthRow {
    pub id: String,
    #[serde(default)]
    pub family: String,
    #[serde(default)]
    pub label: String,
    pub expression: String,
    /// The generating values, a JSON array; empty for a labelled real bank.
    #[serde(default)]
    pub parameters: String,
}

impl TruthRow {
    /// The family the row is tallied under.
    pub fn group(&self) -> &str {
        if self.family.is_empty() {
            &self.label
        } else {
            &self.family
        }
    }
}

/// The score of one spectrum.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Score {
    pub id: String,
    pub family: String,
    pub truth: String,
    pub selected: String,
    pub status: String,
    /// The row carries a truth (or published) circuit. An unlabelled row
    /// counts for `answered` and seed stability only.
    #[serde(default = "labelled_default")]
    pub labelled: bool,
    pub answered: bool,
    pub top1: bool,
    pub top1_identifiable: bool,
    pub top5: bool,
    pub top5_identifiable: bool,
    pub in_pool: bool,
    pub in_window: bool,
    /// Fitted candidates.
    pub candidates: usize,
    /// Wall time of the analysis, when recorded.
    pub seconds: Option<f64>,
}

/// Hits over a denominator.
#[derive(Clone, Copy, Debug, Default, PartialEq, Serialize, Deserialize)]
pub struct Tally {
    pub hits: usize,
    pub n: usize,
}

/// The metrics of [`Score`] that are counted.
pub const METRICS: [&str; 7] = [
    "answered",
    "top1",
    "top1_identifiable",
    "top5",
    "top5_identifiable",
    "in_pool",
    "in_window",
];

/// The tallies of a set of scores.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Summary {
    pub spectra: usize,
    pub overall: BTreeMap<String, Tally>,
    pub by_family: BTreeMap<String, BTreeMap<String, Tally>>,
    pub seconds_total: f64,
    pub seconds_median: Option<f64>,
    pub candidates_mean: f64,
}

/// A scored bank: the summary and the per-spectrum rows.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct BenchReport {
    pub bank: String,
    pub runs: String,
    pub summary: Summary,
    pub rows: Vec<Score>,
}

fn labelled_default() -> bool {
    true
}

impl Score {
    fn metric(&self, name: &str) -> bool {
        match name {
            "answered" => self.answered,
            "top1" => self.top1,
            "top1_identifiable" => self.top1_identifiable,
            "top5" => self.top5,
            "top5_identifiable" => self.top5_identifiable,
            "in_pool" => self.in_pool,
            "in_window" => self.in_window,
            _ => false,
        }
    }
}

/// Reads a bank's `truth.csv`, sorted by identifier.
///
/// # Errors
///
/// Fails when the file is missing or a row lacks a required column.
pub fn read_truth(bank: &Path) -> anyhow::Result<Vec<TruthRow>> {
    let mut reader = csv::Reader::from_path(bank.join("truth.csv"))?;
    let mut rows = reader
        .deserialize::<TruthRow>()
        .collect::<Result<Vec<_>, _>>()?;
    rows.sort_by(|a, b| a.id.cmp(&b.id));
    Ok(rows)
}

fn spectrum_path(bank: &Path, id: &str) -> PathBuf {
    bank.join("spectra").join(format!("{id}.csv"))
}

/// Analyses every spectrum of `rows` that has no `report.json` under
/// `runs/<id>/`, with `config`, and records the wall time in
/// `wall_seconds.txt`. Returns the number of spectra analysed.
///
/// # Errors
///
/// Fails on the first spectrum that cannot be read or analysed.
pub fn run_bank(
    bank: &Path,
    rows: &[TruthRow],
    runs: &Path,
    config: &AnalysisConfig,
) -> anyhow::Result<usize> {
    let mut analysed = 0;
    for row in rows {
        let target = runs.join(&row.id);
        if target.join("report.json").is_file() {
            continue;
        }
        let started = Instant::now();
        let imported = crate::load_imported(spectrum_path(bank, &row.id), config)?;
        let report = crate::analyze(&imported, config)?;
        std::fs::create_dir_all(&target)?;
        crate::write_artifacts(&report, &imported.spectrum, &target, config)?;
        std::fs::write(
            target.join("wall_seconds.txt"),
            format!("{:.4}\n", started.elapsed().as_secs_f64()),
        )?;
        analysed += 1;
    }
    Ok(analysed)
}

/// The topology signature of a circuit code; `None` when it does not parse.
fn signature(code: &str) -> Option<String> {
    code.parse::<Circuit>()
        .ok()
        .map(|circuit| commutative_signature(&circuit.root))
}

/// The measured band of a spectrum file.
fn band(path: &Path) -> anyhow::Result<Band> {
    let imported = eis_core::ImportedSpectrum::from_csv_path(path, &IngestConfig::default())?;
    let (mut low, mut high) = (f64::INFINITY, 0.0_f64);
    for point in &imported.spectrum.points {
        low = low.min(point.frequency_hz);
        high = high.max(point.frequency_hz);
    }
    Ok(Band {
        low_hz: low,
        high_hz: high,
    })
}

/// Scores one stored `report.json` against its truth row.
///
/// # Errors
///
/// Fails when the truth expression or its parameters do not parse.
pub fn score(
    row: &TruthRow,
    band: Band,
    report: &Value,
    seconds: Option<f64>,
) -> anyhow::Result<Score> {
    let decision = &report["decision"];
    let selected = decision["selected_circuit"]
        .as_str()
        .unwrap_or_default()
        .to_string();
    let ranking = &report["ranking"];
    let entries = ranking["entries"].as_array().cloned().unwrap_or_default();
    if row.expression.trim().is_empty() {
        return Ok(Score {
            id: row.id.clone(),
            family: row.group().to_string(),
            truth: String::new(),
            status: decision["status"].as_str().unwrap_or_default().to_string(),
            labelled: false,
            answered: !selected.is_empty(),
            top1: false,
            top1_identifiable: false,
            top5: false,
            top5_identifiable: false,
            in_pool: false,
            in_window: false,
            candidates: entries.len(),
            seconds,
            selected,
        });
    }
    let truth: Circuit = row.expression.parse()?;
    let truth_signature = commutative_signature(&truth.root);
    let mut accepted: HashSet<String> = HashSet::from([truth_signature.clone()]);
    // A labelled real bank has no generating values: no in-band form.
    if !row.parameters.trim().is_empty() {
        let parameters: Vec<f64> = serde_json::from_str(&row.parameters)?;
        if let Some((form, _)) = in_band_form(&truth, &parameters, band) {
            accepted.insert(commutative_signature(&form.root));
        }
    }
    let selected_signature = signature(&selected);
    let truth_entry = entries.iter().find(|entry| {
        entry["circuit"].as_str().and_then(signature).as_ref() == Some(&truth_signature)
    });
    let top5 = ranking["raw_top5"]["models"]
        .as_array()
        .cloned()
        .unwrap_or_default()
        .iter()
        .filter_map(|model| model["circuit"].as_str().and_then(signature))
        .collect::<Vec<_>>();
    let answered = !selected.is_empty();
    Ok(Score {
        id: row.id.clone(),
        family: row.group().to_string(),
        truth: row.expression.clone(),
        status: decision["status"].as_str().unwrap_or_default().to_string(),
        labelled: true,
        answered,
        top1: selected_signature.as_ref() == Some(&truth_signature),
        top1_identifiable: selected_signature.is_some_and(|s| accepted.contains(&s)),
        top5: top5.contains(&truth_signature),
        top5_identifiable: top5.iter().any(|s| accepted.contains(s)),
        in_pool: truth_entry.is_some(),
        in_window: truth_entry
            .and_then(|entry| entry["delta_aicc"].as_f64())
            .is_some_and(|delta| delta.is_finite() && delta <= WINDOW),
        candidates: entries.len(),
        seconds,
        selected,
    })
}

/// Scores every stored report of `rows` under `runs`; spectra without a
/// report are skipped.
///
/// # Errors
///
/// Fails when a stored report or a truth row cannot be read.
pub fn score_bank(bank: &Path, rows: &[TruthRow], runs: &Path) -> anyhow::Result<BenchReport> {
    let mut scores = Vec::new();
    for row in rows {
        let directory = runs.join(&row.id);
        let path = directory.join("report.json");
        if !path.is_file() {
            continue;
        }
        let report: Value = serde_json::from_str(&std::fs::read_to_string(&path)?)?;
        let seconds = std::fs::read_to_string(directory.join("wall_seconds.txt"))
            .ok()
            .and_then(|text| text.trim().parse::<f64>().ok());
        let band = band(&spectrum_path(bank, &row.id))?;
        scores.push(score(row, band, &report, seconds)?);
    }
    Ok(BenchReport {
        bank: bank.display().to_string(),
        runs: runs.display().to_string(),
        summary: summarise(&scores),
        rows: scores,
    })
}

/// The tallies of `scores`, overall and per family.
pub fn summarise(scores: &[Score]) -> Summary {
    // Truth metrics count the labelled rows only; `answered` counts all.
    let tally = |subset: &[&Score]| {
        METRICS
            .iter()
            .map(|name| {
                let pool = subset
                    .iter()
                    .filter(|score| *name == "answered" || score.labelled)
                    .collect::<Vec<_>>();
                let hits = pool.iter().filter(|score| score.metric(name)).count();
                (
                    name.to_string(),
                    Tally {
                        hits,
                        n: pool.len(),
                    },
                )
            })
            .collect::<BTreeMap<_, _>>()
    };
    let all = scores.iter().collect::<Vec<_>>();
    let mut families: BTreeMap<String, Vec<&Score>> = BTreeMap::new();
    for score in scores {
        families
            .entry(score.family.clone())
            .or_default()
            .push(score);
    }
    let mut seconds = scores.iter().filter_map(|s| s.seconds).collect::<Vec<_>>();
    seconds.sort_by(f64::total_cmp);
    Summary {
        spectra: scores.len(),
        overall: tally(&all),
        by_family: families
            .iter()
            .map(|(family, subset)| (family.clone(), tally(subset)))
            .collect(),
        seconds_total: seconds.iter().sum(),
        seconds_median: seconds.get(seconds.len() / 2).copied(),
        candidates_mean: scores.iter().map(|s| s.candidates as f64).sum::<f64>()
            / scores.len().max(1) as f64,
    }
}
