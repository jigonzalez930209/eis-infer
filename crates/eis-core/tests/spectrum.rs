//! Integration tests of spectra: validation and CSV round-trip.

use eis_core::{Point, Spectrum};

fn point(frequency_hz: f64) -> Point {
    Point {
        frequency_hz,
        z_re: 1.0,
        z_im: -0.5,
    }
}

#[test]
fn rejects_too_few_points() {
    assert!(Spectrum::new(vec![point(1.0), point(2.0), point(3.0)]).is_err());
}

#[test]
fn rejects_non_positive_or_non_finite_values() {
    let mut points = (0..4).map(|k| point(10f64.powi(k))).collect::<Vec<_>>();
    points[1].frequency_hz = 0.0;
    assert!(Spectrum::new(points).is_err());

    let mut points = (0..4).map(|k| point(10f64.powi(k))).collect::<Vec<_>>();
    points[2].z_im = f64::NAN;
    assert!(Spectrum::new(points).is_err());
}

#[test]
fn rejects_non_finite_frequency() {
    let mut points = (0..4).map(|k| point(10f64.powi(k))).collect::<Vec<_>>();
    points[1].frequency_hz = f64::NAN;
    assert!(Spectrum::new(points).is_err());

    let mut points = (0..4).map(|k| point(10f64.powi(k))).collect::<Vec<_>>();
    points[2].frequency_hz = f64::INFINITY;
    assert!(Spectrum::new(points).is_err());
}

#[test]
fn csv_round_trip() {
    let points = (0..5).map(|k| point(10f64.powi(k))).collect::<Vec<_>>();
    let spectrum = Spectrum::new(points).unwrap();
    let path = std::env::temp_dir().join("eis-core-spectrum-roundtrip.csv");
    spectrum.to_csv(&path).unwrap();
    let back = Spectrum::from_csv(&path).unwrap();
    assert_eq!(back.points.len(), spectrum.points.len());
    for (a, b) in back.points.iter().zip(&spectrum.points) {
        assert_eq!(a.frequency_hz, b.frequency_hz);
        assert_eq!(a.z_re, b.z_re);
        assert_eq!(a.z_im, b.z_im);
    }
    let _ = std::fs::remove_file(path);
}
