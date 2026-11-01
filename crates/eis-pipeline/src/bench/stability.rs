//! Seed stability of the decisions: the same bank scored under several
//! multistart seeds.
//!
//! A spectrum is **stable** when every seed returns the same topology
//! ([`eis_core::commutative_signature`] of the selected circuit) and
//! **stable and correct** when that topology is also the generating one.
//! The pairwise agreement is the fraction of seed pairs that agree, averaged
//! over the spectra. Spectra missing from a report are left out.

use super::BenchReport;
use eis_core::{commutative_signature, Circuit};
use serde::{Deserialize, Serialize};
use std::collections::BTreeMap;

/// The seed stability of a set of scored runs of one bank.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Stability {
    /// Seeds (scored reports) compared.
    pub seeds: usize,
    /// Spectra present in every report.
    pub spectra: usize,
    /// Spectra with the same selected topology under every seed.
    pub stable: usize,
    /// Stable spectra whose topology is the generating one.
    pub stable_correct: usize,
    /// Mean fraction of agreeing seed pairs.
    pub pairwise_agreement: f64,
    /// Mean Top-1 rate over the seeds.
    pub mean_top1: f64,
    /// `stable` per family.
    pub by_family: BTreeMap<String, (usize, usize)>,
}

fn signature(code: &str) -> String {
    code.parse::<Circuit>()
        .map(|circuit| commutative_signature(&circuit.root))
        .unwrap_or_default()
}

/// The stability of `reports` (one per seed, same bank).
pub fn stability(reports: &[BenchReport]) -> Stability {
    let mut by_id: BTreeMap<&str, Vec<(String, bool, &str)>> = BTreeMap::new();
    for report in reports {
        for row in &report.rows {
            by_id.entry(row.id.as_str()).or_default().push((
                signature(&row.selected),
                row.top1,
                row.family.as_str(),
            ));
        }
    }
    let complete = by_id
        .values()
        .filter(|seeds| seeds.len() == reports.len() && !seeds.is_empty())
        .collect::<Vec<_>>();
    let mut stable = 0;
    let mut stable_correct = 0;
    let mut agreement = 0.0;
    let mut top1 = 0.0;
    let mut by_family: BTreeMap<String, (usize, usize)> = BTreeMap::new();
    for seeds in &complete {
        let first = &seeds[0].0;
        let same = seeds.iter().all(|(signature, _, _)| signature == first);
        let entry = by_family.entry(seeds[0].2.to_string()).or_default();
        entry.1 += 1;
        if same {
            stable += 1;
            entry.0 += 1;
            if seeds[0].1 {
                stable_correct += 1;
            }
        }
        let pairs = seeds.len() * (seeds.len() - 1) / 2;
        if pairs > 0 {
            let mut agree = 0;
            for i in 0..seeds.len() {
                for j in i + 1..seeds.len() {
                    agree += usize::from(seeds[i].0 == seeds[j].0);
                }
            }
            agreement += agree as f64 / pairs as f64;
        } else {
            agreement += 1.0;
        }
        top1 += seeds.iter().filter(|(_, hit, _)| *hit).count() as f64 / seeds.len() as f64;
    }
    let n = complete.len().max(1) as f64;
    Stability {
        seeds: reports.len(),
        spectra: complete.len(),
        stable,
        stable_correct,
        pairwise_agreement: agreement / n,
        mean_top1: top1 / n,
        by_family,
    }
}

/// Command-line options of `eis bench-stability`.
#[derive(clap::Args, Debug)]
pub struct StabilityArgs {
    /// Scored banks (`eis bench --out`), one per seed.
    #[arg(long, num_args = 2.., required = true)]
    pub reports: Vec<std::path::PathBuf>,
    /// Optional JSON output.
    #[arg(long)]
    pub out: Option<std::path::PathBuf>,
}

/// Runs `eis bench-stability`.
///
/// # Errors
///
/// Fails when a report cannot be read or the output cannot be written.
pub fn command(args: &StabilityArgs) -> anyhow::Result<()> {
    let reports = args
        .reports
        .iter()
        .map(|path| -> anyhow::Result<BenchReport> {
            Ok(serde_json::from_str(&std::fs::read_to_string(path)?)?)
        })
        .collect::<anyhow::Result<Vec<_>>>()?;
    let result = stability(&reports);
    println!(
        "seeds={} spectra={} stable={} stable_correct={} pairwise={:.3} mean_top1={:.3}",
        result.seeds,
        result.spectra,
        result.stable,
        result.stable_correct,
        result.pairwise_agreement,
        result.mean_top1
    );
    if let Some(out) = &args.out {
        std::fs::write(out, serde_json::to_string_pretty(&result)?)?;
    }
    Ok(())
}
