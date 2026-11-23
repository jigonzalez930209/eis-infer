//! `eis bench`: the command-line entry point and the text comparison.

use super::{read_truth, run_bank, score_bank, BenchReport, Summary, Tally, METRICS};
use crate::config::{AnalysisConfig, AnalysisMode};
use std::path::PathBuf;

/// A plain-text comparison of two summaries: overall metrics, run time and
/// the per-family `top1`, `top1_identifiable`, `top5` and `in_pool`.
pub fn compare(before: &Summary, after: &Summary) -> String {
    use std::fmt::Write as _;
    let mut text = format!("{:<20}{:>12}{:>12}\n", "metric", "before", "after");
    let cell =
        |tally: Option<&Tally>| tally.map_or("-".to_string(), |t| format!("{}/{}", t.hits, t.n));
    for name in METRICS {
        let _ = writeln!(
            text,
            "{name:<20}{:>12}{:>12}",
            cell(before.overall.get(name)),
            cell(after.overall.get(name))
        );
    }
    let _ = writeln!(
        text,
        "{:<20}{:>12.1}{:>12.1}\n",
        "seconds_total", before.seconds_total, after.seconds_total
    );
    let columns = ["top1", "top1_identifiable", "top5", "in_pool"];
    let _ = write!(text, "{:<16}", "family");
    for column in columns {
        let _ = write!(text, "{column:>20}");
    }
    text.push('\n');
    let families = before
        .by_family
        .keys()
        .chain(after.by_family.keys())
        .collect::<std::collections::BTreeSet<_>>();
    for family in families {
        let _ = write!(text, "{family:<16}");
        for column in columns {
            let get = |summary: &Summary| {
                summary
                    .by_family
                    .get(family)
                    .and_then(|metrics| metrics.get(column))
                    .copied()
            };
            let b = get(before).map_or("-".to_string(), |t| t.hits.to_string());
            let _ = write!(
                text,
                "{:>20}",
                format!("{b} -> {}", cell(get(after).as_ref()))
            );
        }
        text.push('\n');
    }
    text
}

/// Command-line options of `eis bench`.
#[derive(clap::Args, Debug)]
pub struct BenchArgs {
    /// Bank directory (`spectra/` and `truth.csv`).
    #[arg(long)]
    pub bank: PathBuf,
    /// Directory of the per-spectrum runs (reused when present).
    #[arg(long)]
    pub runs: PathBuf,
    /// Output JSON file of the scored bank.
    #[arg(long)]
    pub out: PathBuf,
    /// Only score the stored runs (no analysis).
    #[arg(long, default_value_t = false)]
    pub score_only: bool,
    /// Restrict the bank to these families (comma-separated).
    #[arg(long, value_delimiter = ',')]
    pub families: Option<Vec<String>>,
    /// Analyse in `quick` mode instead of `full`.
    #[arg(long, default_value_t = false)]
    pub quick: bool,
    /// Disable the neighbourhood search (library, data-gated and DRT candidates only).
    #[arg(long, default_value_t = false)]
    pub no_neighbours: bool,
    /// Fit and rank exactly these circuits (`;`-separated codes).
    #[arg(long, value_delimiter = ';')]
    pub candidates: Option<Vec<String>>,
    /// Enable the extended distributed elements (Wog, Wsg, Gf, Gs, Wsph).
    #[arg(long, default_value_t = false)]
    pub extended_diffusion: bool,
    /// Disable the nesting repair.
    #[arg(long, default_value_t = false)]
    pub no_nesting_repair: bool,
    /// Do not propose the ideal-capacitor networks beside their CPE forms.
    #[arg(long, default_value_t = false)]
    pub no_ideal_variants: bool,
    /// Declared relative accuracy entered in the ranking's error model.
    #[arg(long)]
    pub accuracy_floor: Option<f64>,
    /// Declared instrument accuracy for the accuracy-parsimony rule.
    #[arg(long)]
    pub instrument_accuracy: Option<f64>,
    /// Apply the accuracy parsimony to every certified candidate.
    #[arg(long, default_value_t = false)]
    pub accuracy_all_candidates: bool,
    /// Independent search passes merged before the decision (default: 1).
    #[arg(long)]
    pub search_passes: Option<usize>,
    /// Error model (`proportional`, `kk-shape`, `kk-known`,
    /// `kk-known-global`; default: proportional). Experimental.
    #[arg(long)]
    pub error_model: Option<String>,
    /// Starts of each neighbour fit, explicit guesses included (default:
    /// the production value).
    #[arg(long)]
    pub neighbour_starts: Option<usize>,
    /// Root seed of the multistart (default: the production seed).
    #[arg(long)]
    pub seed: Option<u64>,
    /// A previous scored bank to compare against.
    #[arg(long)]
    pub compare: Option<PathBuf>,
}

/// Runs `eis bench`.
///
/// # Errors
///
/// Fails when the bank cannot be read, an analysis fails or a file cannot
/// be written.
pub fn command(args: &BenchArgs) -> anyhow::Result<()> {
    let mut rows = read_truth(&args.bank)?;
    if let Some(families) = &args.families {
        rows.retain(|row| families.iter().any(|family| family == row.group()));
    }
    if !args.score_only {
        let mode = if args.quick {
            AnalysisMode::Quick
        } else {
            AnalysisMode::Full
        };
        let mut config = AnalysisConfig::for_mode(mode);
        // `eis analyze` always runs the structural search.
        config.structural_search = true;
        config.neighbour_search = !args.no_neighbours;
        config.candidates = args.candidates.clone().unwrap_or_default();
        config.extended_diffusion = args.extended_diffusion;
        config.nesting_repair = !args.no_nesting_repair;
        config.ideal_variants = !args.no_ideal_variants;
        if let Some(value) = args.accuracy_floor {
            config.accuracy_floor = value;
        }
        if let Some(value) = args.instrument_accuracy {
            config.instrument_accuracy = value;
        }
        config.accuracy_all_candidates = args.accuracy_all_candidates;
        if let Some(value) = args.search_passes {
            anyhow::ensure!(value > 0, "search-passes must be greater than zero");
            config.search_passes = value;
        }
        if let Some(model) = &args.error_model {
            use crate::config::ErrorModel;
            config.error_model = match model.as_str() {
                "proportional" => ErrorModel::Proportional,
                "kk-shape" => ErrorModel::KkShape,
                "kk-known" => ErrorModel::KkKnown,
                "kk-known-global" => ErrorModel::KkKnownGlobal,
                other => anyhow::bail!("unknown error model '{other}'"),
            };
        }
        if let Some(value) = args.neighbour_starts {
            anyhow::ensure!(value > 0, "neighbour-starts must be greater than zero");
            config.neighbour_starts = value;
        }
        if let Some(seed) = args.seed {
            config.fitting.seed = seed;
        }
        let analysed = run_bank(&args.bank, &rows, &args.runs, &config)?;
        eprintln!("{analysed} spectra analysed into {}", args.runs.display());
    }
    let report = score_bank(&args.bank, &rows, &args.runs)?;
    if let Some(parent) = args.out.parent() {
        std::fs::create_dir_all(parent)?;
    }
    std::fs::write(&args.out, serde_json::to_string_pretty(&report)?)?;
    let overall = &report.summary.overall;
    let line = METRICS
        .iter()
        .map(|name| {
            let tally = overall.get(*name).copied().unwrap_or_default();
            format!("{name}={}/{}", tally.hits, tally.n)
        })
        .collect::<Vec<_>>()
        .join(" ");
    println!("{line} seconds={:.1}", report.summary.seconds_total);
    if let Some(previous) = &args.compare {
        let before: BenchReport = serde_json::from_str(&std::fs::read_to_string(previous)?)?;
        print!("{}", compare(&before.summary, &report.summary));
    }
    Ok(())
}
