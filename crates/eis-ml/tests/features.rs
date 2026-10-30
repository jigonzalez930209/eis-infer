//! Integration tests of the versioned feature extractor.

use eis_core::{Circuit, Point, Spectrum};
use eis_ml::features::{dimension, features, FEATURE_VERSION};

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
fn dimension_and_channels_are_consistent() {
    let s = spectrum("R0-p(R1,CPE1)", &[5.0, 100.0, 1e-3, 0.8], (-2.0, 5.0), 40);
    let x = features(&s, 16);
    assert_eq!(x.len(), dimension(16));
    assert_eq!(x.len(), 6 * 16 + 3);
    // Mask is one everywhere: the grid is covered by observed points.
    for bin in 0..16 {
        assert_eq!(x[4 * 16 + bin], 1.0);
    }
    // Frequency range and scale tail.
    assert!((x[6 * 16] - (-2.0)).abs() < 1e-5);
    assert!((x[6 * 16 + 1] - 5.0).abs() < 1e-5);
    assert!((x[6 * 16 + 2] - 105f64.log10() as f32).abs() < 0.05);
    assert_eq!(FEATURE_VERSION, "eis-features-v2");
}

#[test]
fn mask_is_zero_inside_a_missing_band() {
    let mut s = spectrum("R0-p(R1,C1)", &[10.0, 200.0, 1e-3], (-2.0, 4.0), 60);
    let lo = s.points.first().unwrap().frequency_hz.log10();
    let hi = s.points.last().unwrap().frequency_hz.log10();
    let center = 0.5 * (lo + hi);
    s.points
        .retain(|point| (point.frequency_hz.log10() - center).abs() > 0.5);
    let x = features(&s, 32);
    let masked = (0..32).filter(|&bin| x[4 * 32 + bin] == 0.0).count();
    assert!(masked > 0, "expected masked bins in the missing band");
    for bin in 0..32 {
        if x[4 * 32 + bin] == 0.0 {
            assert_eq!(x[5 * 32 + bin], 0.0, "unobserved bins have zero slope");
        }
    }
}

#[test]
fn derivative_matches_a_power_law() {
    // |Z| proportional to f^(-1/2) gives d log10|Z| / d log10 f = -0.5.
    let points = (0..40)
        .map(|k| {
            let f = 10f64.powf(-1.0 + 3.0 * k as f64 / 39.0);
            let magnitude = 10.0 * f.powf(-0.5);
            Point {
                frequency_hz: f,
                z_re: magnitude * 0.5,
                z_im: -magnitude * 0.866,
            }
        })
        .collect();
    let s = Spectrum::new(points).unwrap();
    let x = features(&s, 16);
    for bin in 1..15 {
        let slope = x[5 * 16 + bin];
        assert!((slope + 0.5).abs() < 1e-4, "slope={slope}");
    }
}
