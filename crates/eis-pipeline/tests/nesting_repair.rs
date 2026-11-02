//! No fitted model fits worse than a model it contains.

use eis_core::{Circuit, ImportedSpectrum, IngestConfig};
use eis_pipeline::{analyze, AnalysisConfig, AnalysisMode};

/// A milliohm-free, noise-free single-arc spectrum (a BatteryDEV-like cell):
/// the regime where the data-derived boxes of the inductive variant exclude
/// the arc's optimum.
fn spectrum() -> ImportedSpectrum {
    let circuit: Circuit = "R0-p(R1,CPE1)".parse().expect("parses");
    let mut csv = String::from("frequency_hz,z_re,z_im\n");
    for index in 0..51 {
        let frequency = 10f64.powf(index as f64 / 10.0);
        let z = circuit.impedance(frequency, &[317.0, 1760.0, 1.89e-10, 0.728]);
        csv.push_str(&format!("{frequency},{},{}\n", z.re, z.im));
    }
    ImportedSpectrum::from_csv_str(&csv, "nesting.csv", &IngestConfig::default())
        .expect("the spectrum imports")
}

fn rss(report: &eis_pipeline::AnalysisReport, code: &str) -> f64 {
    report
        .fits
        .iter()
        .find(|fit| fit.circuit == code)
        .map(|fit| fit.rss)
        .unwrap_or_else(|| panic!("{code} was fitted"))
}

#[test]
fn the_repair_closes_the_inversions() {
    let codes = [
        "R0-p(R1,CPE1)",
        "L0-R0-p(R1,CPE1)",
        "R0-p(R1,CPE1)-W1",
        "R0-p(R1,CPE1)-p(R2,CPE2)",
    ];
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.run_uncertainty = false;
    config.candidates = codes.iter().map(|code| code.to_string()).collect();
    let report = analyze(&spectrum(), &config).expect("the analysis runs");
    let base = rss(&report, codes[0]);
    // The engine's margin: 1e-6 relative plus 1e-16 per point.
    let floor = 1e-16 * 51.0;
    for outer in &codes[1..] {
        assert!(
            rss(&report, outer) <= base * (1.0 + 1e-6) + floor,
            "{outer}: {} > {base}",
            rss(&report, outer)
        );
    }
    assert!(report
        .warnings
        .iter()
        .all(|warning| !warning.contains("nesting inversion")));
}
