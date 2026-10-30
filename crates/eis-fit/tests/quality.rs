//! Integration tests of the quality-control report.

use eis_core::ingest::{ImportedSpectrum, IngestConfig};
use eis_core::{Circuit, Point, Spectrum};
use eis_fit::quality::{assess, assess_imported, QualityConfig};
use rand::{Rng, SeedableRng};
use rand_chacha::ChaCha8Rng;

/// Builds a noiseless spectrum from a circuit over a logarithmic frequency range.
fn spectrum(code: &str, params: &[f64], decades: (f64, f64), n: usize) -> Spectrum {
    let circuit: Circuit = code.parse().unwrap();
    let points = (0..n)
        .map(|k| {
            let f = 10f64.powf(decades.0 + (decades.1 - decades.0) * k as f64 / (n - 1) as f64);
            let z = circuit.impedance(f, params);
            Point {
                frequency_hz: f,
                z_re: z.re,
                z_im: z.im,
            }
        })
        .collect();
    Spectrum::new(points).unwrap()
}

#[test]
fn clean_spectrum_is_usable_for_fitting_and_training() {
    let s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 60);
    let report = assess(&s, &QualityConfig::default());
    assert!(report.quality_score > 0.9, "{report:?}");
    assert!(report.usable_for_fitting);
    assert!(report.usable_for_training);
    assert!(report.outlier_indices.is_empty());
    assert!(!report.suspected_drift);
    assert_eq!(report.dominant_sign, "capacitive");
    assert!(report.estimated_noise < 0.005, "{}", report.estimated_noise);
}

#[test]
fn outlier_is_detected_and_blocks_training() {
    let mut s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 60);
    s.points[30].z_re *= 1.5;
    let report = assess(&s, &QualityConfig::default());
    assert_eq!(report.outlier_indices, [30]);
    assert!(!report.usable_for_training);
    assert!(report.usable_for_fitting);
    assert!(report
        .warnings
        .iter()
        .any(|warning| warning.contains("outliers")));
}

#[test]
fn noisy_spectrum_estimates_noise_and_blocks_training() {
    let mut s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 60);
    let mut rng = ChaCha8Rng::seed_from_u64(11);
    for point in &mut s.points {
        let noise = rng.gen_range(-0.03..0.03);
        point.z_re *= 1.0 + noise;
        point.z_im *= 1.0 + noise;
    }
    let report = assess(&s, &QualityConfig::default());
    assert!(
        report.estimated_noise > 0.005 && report.estimated_noise < 0.1,
        "noise={}",
        report.estimated_noise
    );
    assert!(!report.usable_for_training);
    assert!(report.usable_for_fitting);
}

#[test]
fn repeated_values_are_flagged_as_saturation() {
    let mut s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 30);
    for point in s.points.iter_mut().take(6) {
        point.z_re = 10.0;
        point.z_im = 0.0;
    }
    let report = assess(&s, &QualityConfig::default());
    assert!(report.saturation);
    assert!(!report.usable_for_fitting);
}

#[test]
fn low_frequency_drift_is_suspected() {
    let mut s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 60);
    let scale = s
        .points
        .iter()
        .map(|point| point.z().norm())
        .fold(0.0, f64::max);
    // Drift signature: inflated real part and flattened imaginary tail.
    for point in s.points.iter_mut().take(10) {
        point.z_re *= 1.3;
        point.z_im = -0.05 * scale;
    }
    let report = assess(&s, &QualityConfig::default());
    assert!(report.suspected_drift, "{report:?}");
    assert!(!report.usable_for_training);
}

#[test]
fn imported_duplicates_are_reported_and_block_training() {
    let text = "frequency_hz,z_re,z_im\n1,10,0\n1,12,-1\n2,9,-1\n4,8,-2\n8,7,-3\n16,6,-4\n";
    let imported =
        ImportedSpectrum::from_csv_str(text, "sample.csv", &IngestConfig::default()).unwrap();
    let report = assess_imported(&imported, &QualityConfig::default());
    assert_eq!(report.duplicate_count, 1);
    assert!(!report.usable_for_training);
}

#[test]
fn empty_spectrum_returns_a_minimal_report() {
    // `Spectrum` fields are public, so a struct literal bypasses `new`.
    let empty = Spectrum { points: Vec::new() };
    let report = assess(&empty, &QualityConfig::default());
    assert_eq!(report.quality_score, 0.0);
    assert!(!report.usable_for_fitting);
    assert!(!report.usable_for_training);
    assert_eq!(report.point_count, 0);
    assert!(report.outlier_indices.is_empty());
    assert!(report.abrupt_change_indices.is_empty());
    assert!(report
        .warnings
        .iter()
        .any(|warning| warning.contains("empty spectrum")));
}

#[test]
fn shuffled_spectrum_reports_a_single_outlier_index() {
    let mut s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 60);
    let corrupted = 13;
    s.points[corrupted].z_re *= 1.5;
    // Shuffle the input order so the frequency-sorted index of the corrupted
    // point differs from its input index: cluster collapsing must happen in
    // sorted order and be mapped back afterwards.
    let mut rng = ChaCha8Rng::seed_from_u64(23);
    for i in (1..s.points.len()).rev() {
        let j = rng.gen_range(0..=i);
        s.points.swap(i, j);
    }
    let report = assess(&s, &QualityConfig::default());
    assert_eq!(
        report.outlier_indices.len(),
        1,
        "one corrupted point must collapse to one outlier: {:?}",
        report.outlier_indices
    );
    // The surviving index must point into the corrupted point's frequency
    // neighborhood: the 7-point filter support spans ±3 sorted positions.
    let mut frequencies = s
        .points
        .iter()
        .map(|point| point.frequency_hz)
        .collect::<Vec<_>>();
    frequencies.sort_by(f64::total_cmp);
    let position = frequencies
        .iter()
        .position(|frequency| *frequency == s.points[corrupted].frequency_hz)
        .unwrap();
    let low = frequencies[position.saturating_sub(3)];
    let high = frequencies[(position + 3).min(frequencies.len() - 1)];
    let reported = report.outlier_indices[0];
    assert!(
        s.points[reported].frequency_hz >= low && s.points[reported].frequency_hz <= high,
        "reported index {reported} is outside the corrupted point's support"
    );
}

#[test]
fn assessment_is_deterministic() {
    let s = spectrum("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-3, 0.8], (-2.0, 5.0), 40);
    let a = assess(&s, &QualityConfig::default());
    let b = assess(&s, &QualityConfig::default());
    assert_eq!(a, b);
}
