//! Development check of the Lin-KK error profile (`eis_fit::kk::ErrorProfile`).
//!
//! On a labelled bank (a `truth.csv` with the generating expression and its
//! parameters) the true relative error of every point is known: the data
//! minus the generating circuit, over `|Z|`. This compares the stochastic
//! error the profile estimates with the true one, globally and per band, for
//! three ladder sizes. On an unlabelled bank it prints the profile only.
//!
//! ```text
//! cargo run --release -p eis-pipeline --example error_profile_check -- datasets/banks/frozen500
//! ```

use eis_core::Circuit;
use eis_fit::kk::{kk_error_profile, KkConfig};
use eis_pipeline::{load_imported, AnalysisConfig};
use std::path::PathBuf;

fn rms(values: &[f64]) -> f64 {
    if values.is_empty() {
        return f64::NAN;
    }
    (values.iter().map(|v| v * v).sum::<f64>() / values.len() as f64).sqrt()
}

fn main() -> anyhow::Result<()> {
    let bank = PathBuf::from(std::env::args().nth(1).expect("bank directory"));
    let mut reader = csv::Reader::from_path(bank.join("truth.csv"))?;
    let headers = reader.headers()?.clone();
    let column = |name: &str| headers.iter().position(|h| h == name);
    let (id_col, expr_col, par_col) = (
        column("id").unwrap_or(0),
        column("expression"),
        column("parameters"),
    );
    let analysis = AnalysisConfig::default();
    let kk = KkConfig::default();
    println!("id,true,true_hi,true_mid,true_lo,full,full_hi,full_mid,full_lo,half,schoen_ladder,structured_full,model_params");
    for record in reader.records() {
        let record = record?;
        let id = &record[id_col];
        let path = bank.join("spectra").join(format!("{id}.csv"));
        let Ok(imported) = load_imported(&path, &analysis) else {
            continue;
        };
        let spectrum = &imported.spectrum;
        let mut points = spectrum.points.clone();
        points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
        let n = points.len();
        // True per-component relative errors, by band.
        let truth = expr_col.zip(par_col).and_then(|(e, p)| {
            let circuit: Circuit = record[e].parse().ok()?;
            let params: Vec<f64> = serde_json::from_str(&record[p]).ok()?;
            Some((circuit, params))
        });
        let (lo, hi) = (
            points[0].frequency_hz.log10(),
            points[n - 1].frequency_hz.log10(),
        );
        let band = |f: f64| (((f.log10() - lo) / (hi - lo) * 3.0) as usize).min(2);
        let mut errors: [Vec<f64>; 4] = Default::default();
        if let Some((circuit, params)) = &truth {
            for point in &points {
                let z = point.z();
                let delta = (z - circuit.impedance(point.frequency_hz, params)) / z.norm();
                for value in [delta.re, delta.im] {
                    errors[3].push(value);
                    errors[band(point.frequency_hz)].push(value);
                }
            }
        }
        let schoen = kk_error_profile(spectrum, &kk, Some(n))?;
        let schoen_only = kk_error_profile(spectrum, &kk, None)?;
        let half = kk_error_profile(spectrum, &kk, Some(n / 2))?;
        let full = schoen_only;
        let Some(schoen) = schoen else { continue };
        println!(
            "{id},{},{},{},{},{},{},{},{},{},{},{},{}",
            rms(&errors[3]),
            rms(&errors[2]),
            rms(&errors[1]),
            rms(&errors[0]),
            schoen.stochastic,
            schoen.high.stochastic,
            schoen.mid.stochastic,
            schoen.low.stochastic,
            half.map_or(f64::NAN, |p| p.stochastic),
            full.map_or(f64::NAN, |p| p.stochastic),
            schoen.structured,
            schoen.model_parameters,
        );
    }
    Ok(())
}
