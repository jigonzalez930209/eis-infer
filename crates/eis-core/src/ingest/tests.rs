//! Unit tests of the private ingestion helpers.

use super::columns::{match_token, select_roles, Column};
use super::table::parse_table;
use super::{civil_from_days, detect_capacitive_positive, sha256_hex};
use crate::spectrum::Point;

#[test]
fn canonical_expands_units_and_strips_separators() {
    assert_eq!(super::columns::canonical("Freq (kHz)"), "freqkhz");
    assert_eq!(super::columns::canonical("Z' (kΩ)"), "zkohm");
    assert_eq!(super::columns::canonical("Z'' (Ω)"), "zohm");
    assert_eq!(super::columns::canonical("|Z| (MΩ)"), "zmohm");
    assert_eq!(super::columns::canonical("phase (deg)"), "phasedeg");
}

#[test]
fn match_token_reads_aliases_units_and_signs() {
    let entry = match_token(0, "-Im(Z)/Ohm").unwrap();
    assert_eq!(entry.column, Column::ZIm);
    assert_eq!(entry.sign, -1.0);
    let entry = match_token(1, "Re(Z)/Ohm").unwrap();
    assert_eq!(entry.column, Column::ZRe);
    let entry = match_token(2, "|Z| (kΩ)").unwrap();
    assert_eq!(entry.column, Column::Magnitude);
    assert_eq!(entry.scale, 1e3);
    let entry = match_token(3, "phase (deg)").unwrap();
    assert_eq!(entry.column, Column::Phase);
    assert!(entry.phase_degrees);
    let entry = match_token(4, "Freq (kHz)").unwrap();
    assert_eq!(entry.column, Column::Frequency);
    assert_eq!(entry.scale, 1e3);
    assert!(match_token(5, "Potential (V)").is_none());
    assert!(match_token(6, "|Vac| (V)").is_none());
}

#[test]
fn match_token_distinguishes_millihertz_from_megahertz() {
    assert_eq!(match_token(0, "Freq (mHz)").unwrap().scale, 1e-3);
    assert_eq!(match_token(1, "Freq (MHz)").unwrap().scale, 1e6);
    assert_eq!(match_token(2, "Freq (MHZ)").unwrap().scale, 1e6);
    assert_eq!(match_token(3, "Freq (Mhz)").unwrap().scale, 1e6);
    assert_eq!(match_token(4, "Freq (mhz)").unwrap().scale, 1e6);
}

#[test]
fn select_roles_prefers_impedance_over_magnitude_phase() {
    let tokens = [
        "freq/Hz",
        "Re(Z)/Ohm",
        "-Im(Z)/Ohm",
        "|Z|/Ohm",
        "Phase(Z)/deg",
    ]
    .map(str::to_string);
    let roles = select_roles(&tokens).unwrap();
    assert!(!roles.use_phase);
    assert_eq!(roles.real.index, 1);
    assert_eq!(roles.imag.index, 2);
    assert_eq!(roles.imag.sign, -1.0);

    let tokens = ["f (Hz)", "|Z| (ohm)", "phase (rad)"].map(str::to_string);
    let roles = select_roles(&tokens).unwrap();
    assert!(roles.use_phase);
}

#[test]
fn select_roles_rejects_missing_frequency() {
    let tokens = ["Re(Z)/Ohm", "-Im(Z)/Ohm"].map(str::to_string);
    assert!(select_roles(&tokens).is_none());
}

#[test]
fn parse_table_handles_preamble_and_quoted_header() {
    let text = "\u{feff}\"Z60W Data File: Version 1.1\"\n\"\"\n0,2,0,1,0.1,10000\n41\n\"  Freq (Hz)    Ampl     Bias   Time(Sec)   Z'(a)    Z''(b)    GD   Err   Range\"\n10000,0,0,0,0.013785863964281,0.007191946305823,0,0,0\n1000,0,0,0,0.1,-0.02,0,0,0\n";
    let parsed = parse_table(text, 100, None, None).unwrap();
    assert_eq!(parsed.points.len(), 2);
    assert!(parsed
        .transformations
        .iter()
        .any(|entry| entry.operation == "header_detected"));
    assert_eq!(parsed.points[0].frequency_hz, 10_000.0);
    assert!((parsed.points[0].z_re - 0.013785863964281).abs() < 1e-15);
}

#[test]
fn parse_table_handles_headerless_numeric_tables() {
    let text = "3.1623e-3,4.9499e-2,-2.0438e-2\n3.9811e-3,4.7765e-2,-1.8285e-2\n5.0118e-3,4.6135e-2,-1.6343e-2\n";
    let parsed = parse_table(text, 100, None, None).unwrap();
    assert!(parsed
        .transformations
        .iter()
        .any(|entry| entry.operation == "headerless_table_assumed"));
    assert_eq!(parsed.points.len(), 3);
}

#[test]
fn parse_table_applies_units_row_after_the_header() {
    let text = "Freq  Z'  Z''\nkHz  kOhm  kOhm\n1  10  -1\n2  9  -2\n4  8  -3\n8  7  -4\n";
    let parsed = parse_table(text, 100, None, None).unwrap();
    assert_eq!(parsed.points.len(), 4);
    assert_eq!(parsed.points[0].frequency_hz, 1000.0);
    assert_eq!(parsed.points[0].z_re, 10_000.0);
    assert_eq!(parsed.points[0].z_im, -1_000.0);
    assert!(parsed
        .transformations
        .iter()
        .any(|entry| entry.operation == "frequency_unit_scaled"));

    let text = "Freq  Z'  Z''\nkHz  Ohm  Ohm\n1  10  -1\n2  9  -2\n4  8  -3\n8  7  -4\n";
    let parsed = parse_table(text, 100, None, None).unwrap();
    assert_eq!(parsed.points[0].frequency_hz, 1000.0);
    assert_eq!(parsed.points[0].z_re, 10.0);
    assert_eq!(parsed.points[0].z_im, -1.0);
}

#[test]
fn parse_table_skips_nan_rows_without_truncating() {
    let text = "frequency_hz,z_re,z_im\n\
                1,10,0\n2,9,-1\nNaN,NaN,NaN\ninf,inf,inf\n4,8,-2\n8,7,-3\n16,6,-4\n";
    let parsed = parse_table(text, 100, None, None).unwrap();
    assert_eq!(parsed.points.len(), 5);
    assert_eq!(
        parsed
            .transformations
            .iter()
            .filter(|entry| entry.operation == "row_skipped_non_finite")
            .count(),
        2
    );
    assert_eq!(parsed.points[2].frequency_hz, 4.0);
}

#[test]
fn parse_table_skips_dc_rows_and_records_them() {
    let text = "Frequency (Hz)\tZre (ohms)\tZim (ohms)\n0\t0\t0\n0\t0\t0\n10000\t-0.0004\t0.017\n1000\t0.1\t-0.02\n";
    let parsed = parse_table(text, 100, None, None).unwrap();
    assert_eq!(parsed.points.len(), 2);
    assert!(parsed
        .transformations
        .iter()
        .any(|entry| entry.operation == "row_skipped_non_positive_frequency"));
}

#[test]
fn parse_table_rejects_missing_frequency_column() {
    let text = "Re(Z)/Ohm\t-Im(Z)/Ohm\t|Z|/Ohm\nn/a\tn/a\tn/a\nn/a\tn/a\tn/a\n";
    assert!(parse_table(text, 100, None, None).is_err());
}

#[test]
fn detects_positive_capacitive_convention() {
    let points = (0..8)
        .map(|k| {
            let frequency_hz = 10f64.powf(k as f64);
            let arc = 100.0 / (1.0 + frequency_hz);
            Point {
                frequency_hz,
                z_re: 10.0 + arc,
                z_im: arc * 0.5,
            }
        })
        .collect::<Vec<_>>();
    assert!(detect_capacitive_positive(&points));

    let inductive = (0..8)
        .map(|k| {
            let frequency_hz = 10f64.powf(k as f64);
            Point {
                frequency_hz,
                z_re: 10.0,
                z_im: 1e-6 * frequency_hz,
            }
        })
        .collect::<Vec<_>>();
    assert!(!detect_capacitive_positive(&inductive));
}

#[test]
fn hash_and_civil_date_are_stable() {
    assert_eq!(sha256_hex(b"abc").len(), 64);
    assert_eq!(sha256_hex(b"abc"), sha256_hex(b"abc"));
    assert_ne!(sha256_hex(b"abc"), sha256_hex(b"abd"));
    assert_eq!(civil_from_days(0), (1970, 1, 1));
    assert_eq!(civil_from_days(10_957), (2000, 1, 1));
}
