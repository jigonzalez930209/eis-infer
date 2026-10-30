//! Integration tests of the ingestion pipeline.

use eis_core::ingest::{
    DuplicatePolicy, ImportedSpectrum, IngestConfig, SignConvention, PARSER_VERSION,
};

fn import(text: &str) -> ImportedSpectrum {
    ImportedSpectrum::from_csv_str(text, "sample.csv", &IngestConfig::default()).unwrap()
}

#[test]
fn imports_standard_headers_with_provenance() {
    let text = "frequency_hz,z_re,z_im\n1,10,0\n2,9,-1\n4,8,-2\n8,7,-3\n16,6,-4\n";
    let imported = import(text);
    assert_eq!(imported.spectrum.points.len(), 5);
    assert_eq!(imported.provenance.file_name, "sample.csv");
    assert_eq!(imported.provenance.parser, PARSER_VERSION);
    assert_eq!(imported.source_hash().len(), 64);
    assert!(imported.provenance.imported_at.ends_with('Z'));
    assert_eq!(imported.duplicate_count(), 0);
    assert!(imported
        .provenance
        .transformations
        .iter()
        .any(|entry| entry.operation == "header_detected"));
}

#[test]
fn converts_units_and_flips_positive_capacitive_sign() {
    let text = "Freq (kHz),Z' (kΩ),Z'' (kΩ)\n\
                0.001,10.0,3.0\n0.01,9.0,2.5\n0.1,8.0,1.5\n1.0,7.0,0.5\n10.0,6.0,0.05\n";
    let imported = import(text);
    let first = imported.spectrum.points[0];
    assert!((first.frequency_hz - 1.0).abs() < 1e-12);
    assert!((first.z_re - 10_000.0).abs() < 1e-9);
    assert!((first.z_im + 3_000.0).abs() < 1e-9);
    let operations = imported
        .provenance
        .transformations
        .iter()
        .map(|entry| entry.operation.as_str())
        .collect::<Vec<_>>();
    assert!(operations.contains(&"frequency_unit_scaled"));
    assert!(operations.contains(&"impedance_unit_scaled"));
    assert!(operations.contains(&"imaginary_sign_flipped"));
}

#[test]
fn converts_magnitude_phase_tables() {
    let text = "f (Hz),|Z| (ohm),phase (deg)\n\
                1,100,-30\n2,90,-25\n4,80,-20\n8,70,-15\n16,60,-10\n";
    let imported = import(text);
    let first = imported.spectrum.points[0];
    assert!((first.z_re - 100.0 * (-30f64).to_radians().cos()).abs() < 1e-9);
    assert!((first.z_im - 100.0 * (-30f64).to_radians().sin()).abs() < 1e-9);
}

#[test]
fn imports_biologic_style_tables_with_negated_imaginary_column() {
    let text = "EC-Lab ASCII FILE\nNb header lines : 4\n\n\
                freq/Hz\tRe(Z)/Ohm\t-Im(Z)/Ohm\t|Z|/Ohm\tPhase(Z)/deg\n\
                1000\t65.4\t0.39\t65.4\t-0.34\n\
                500\t64.9\t0.71\t64.9\t-0.63\n\
                100\t63.4\t1.66\t63.5\t-1.50\n\
                10\t57.9\t9.94\t58.7\t-9.75\n";
    let imported = import(text);
    assert_eq!(imported.spectrum.points.len(), 4);
    let first = *imported.spectrum.points.last().unwrap();
    assert!((first.frequency_hz - 1000.0).abs() < 1e-9);
    assert!((first.z_re - 65.4).abs() < 1e-9);
    assert!((first.z_im + 0.39).abs() < 1e-9);
    let operations = imported
        .provenance
        .transformations
        .iter()
        .map(|entry| entry.operation.as_str())
        .collect::<Vec<_>>();
    assert!(operations.contains(&"imaginary_column_negated"));
    assert!(!operations.contains(&"imaginary_sign_flipped"));
}

#[test]
fn imports_gamry_style_tables_with_metadata() {
    let text = "EXPLAIN\nTAG\tEISPOT\nFREQINIT\tQUANT\t2.00000E+005\tInitial Freq. (Hz)\n\n\
                ZCURVE\tTABLE\n\tPt\tTime\tFreq\tZreal\tZimag\tZsig\n\
                \t#\ts\tHz\tohm\tohm\tV\n\
                \t0\t1\t200015.6\t825.8584\t-1367.239\t1\n\
                \t1\t2\t100000.0\t900.0\t-1500.0\t1\n\
                \t2\t3\t10000.0\t1200.0\t-2000.0\t1\n\
                \t3\t4\t1000.0\t1500.0\t-2500.0\t1\n";
    let imported = import(text);
    assert_eq!(imported.spectrum.points.len(), 4);
    let highest = *imported.spectrum.points.last().unwrap();
    assert!((highest.frequency_hz - 200_015.6).abs() < 1e-6);
    assert!((highest.z_im + 1367.239).abs() < 1e-9);
}

#[test]
fn skips_dc_rows_and_reports_them() {
    let text = "Potential (V)\tFrequency (Hz)\tZre (ohms)\tZim (ohms)\n\
                3.49\t0\t0\t0\n3.48\t0\t0\t0\n3.47\t10000\t-0.0005\t0.0175\n\
                3.46\t1000\t0.1\t-0.02\n3.45\t100\t0.2\t-0.05\n3.44\t10\t0.3\t-0.1\n";
    let imported = import(text);
    assert_eq!(imported.spectrum.points.len(), 4);
    let skipped = imported
        .provenance
        .transformations
        .iter()
        .filter(|entry| entry.operation == "row_skipped_non_positive_frequency")
        .count();
    assert_eq!(skipped, 2);
}

#[test]
fn sorts_and_consolidates_duplicates() {
    let text = "frequency_hz,z_re,z_im\n8,7,-3\n1,10,0\n1,12,-1\n4,8,-2\n2,9,-1\n16,6,-4\n";
    let imported = import(text);
    let frequencies = imported
        .spectrum
        .points
        .iter()
        .map(|point| point.frequency_hz)
        .collect::<Vec<_>>();
    assert_eq!(frequencies, [1.0, 2.0, 4.0, 8.0, 16.0]);
    assert_eq!(imported.spectrum.points.len(), 5);
    assert!((imported.spectrum.points[0].z_re - 11.0).abs() < 1e-12);
    assert!((imported.spectrum.points[0].z_im + 0.5).abs() < 1e-12);
    assert_eq!(imported.duplicate_count(), 1);
    assert!(imported
        .provenance
        .transformations
        .iter()
        .any(|entry| entry.operation == "sorted_by_frequency"));
}

#[test]
fn duplicate_policy_error_rejects_the_file() {
    let text = "frequency_hz,z_re,z_im\n1,10,0\n1,12,-1\n2,9,-1\n4,8,-2\n8,7,-3\n";
    let config = IngestConfig {
        duplicates: DuplicatePolicy::Error,
        ..Default::default()
    };
    assert!(ImportedSpectrum::from_csv_str(text, "sample.csv", &config).is_err());
    let config = IngestConfig {
        duplicates: DuplicatePolicy::KeepFirst,
        ..Default::default()
    };
    let imported = ImportedSpectrum::from_csv_str(text, "sample.csv", &config).unwrap();
    assert_eq!(imported.spectrum.points.len(), 4);
    assert!((imported.spectrum.points[0].z_re - 10.0).abs() < 1e-12);
}

#[test]
fn explicit_sign_convention_overrides_detection() {
    let text = "frequency_hz,z_re,z_im\n1,10,1\n2,9,-1\n4,8,-2\n8,7,-3\n16,6,-4\n";
    let keep = IngestConfig {
        sign: SignConvention::CapacitiveNegative,
        ..Default::default()
    };
    let imported = ImportedSpectrum::from_csv_str(text, "sample.csv", &keep).unwrap();
    assert!(imported.spectrum.points[0].z_im > 0.0);
    let flip = IngestConfig {
        sign: SignConvention::CapacitivePositive,
        ..Default::default()
    };
    let imported = ImportedSpectrum::from_csv_str(text, "sample.csv", &flip).unwrap();
    assert!(imported.spectrum.points[0].z_im < 0.0);
}

#[test]
fn non_utf8_bytes_are_replaced_and_recorded() {
    let mut bytes = b"EC-Lab ASCII FILE\nCs/m\xb5F\nfreq/Hz\tRe(Z)/Ohm\t-Im(Z)/Ohm\n".to_vec();
    bytes
        .extend_from_slice(b"1000\t65.4\t0.39\n500\t64.9\t0.71\n100\t63.4\t1.66\n10\t57.9\t9.94\n");
    let imported =
        ImportedSpectrum::from_bytes(&bytes, "sample.mpt", &IngestConfig::default()).unwrap();
    assert_eq!(imported.spectrum.points.len(), 4);
    assert!(imported
        .provenance
        .transformations
        .iter()
        .any(|entry| entry.operation == "non_utf8_bytes_replaced"));
}

#[test]
fn rejects_invalid_inputs() {
    let two_columns = "a,b\n1,2\n3,4\n5,6\n7,8\n";
    assert!(
        ImportedSpectrum::from_csv_str(two_columns, "x.csv", &IngestConfig::default()).is_err()
    );

    let non_numeric = "frequency_hz,z_re,z_im\nx,1,2\n1,2,3\n2,3,4\n3,4,5\n";
    assert!(
        ImportedSpectrum::from_csv_str(non_numeric, "x.csv", &IngestConfig::default()).is_err()
    );

    let all_dc = "frequency_hz,z_re,z_im\n0,1,2\n0,2,3\n0,3,4\n0,4,5\n";
    assert!(ImportedSpectrum::from_csv_str(all_dc, "x.csv", &IngestConfig::default()).is_err());

    let limited = IngestConfig {
        max_rows: 3,
        ..Default::default()
    };
    let long = "frequency_hz,z_re,z_im\n1,1,0\n2,2,-1\n3,3,-2\n4,4,-3\n";
    assert!(ImportedSpectrum::from_csv_str(long, "x.csv", &limited).is_err());
}

#[test]
fn json_round_trip_preserves_everything() {
    let text = "frequency_hz,z_re,z_im\n1,10,0\n2,9,-1\n4,8,-2\n8,7,-3\n16,6,-4\n";
    let imported = import(text);
    let path = std::env::temp_dir().join("eis-core-import-roundtrip.json");
    imported.save_json(&path).unwrap();
    let back = ImportedSpectrum::load_json(&path).unwrap();
    assert_eq!(imported, back);
    let csv_path = std::env::temp_dir().join("eis-core-import-normalized.csv");
    imported.save_normalized_csv(&csv_path).unwrap();
    let spectrum = eis_core::Spectrum::from_csv(&csv_path).unwrap();
    assert_eq!(spectrum.points.len(), imported.spectrum.points.len());
    let _ = std::fs::remove_file(path);
    let _ = std::fs::remove_file(csv_path);
}

#[test]
fn unit_overrides_replace_the_header_scale() {
    let text = "Freq (kHz),Z' (kΩ),Z'' (kΩ)\n\
                0.001,10.0,3.0\n0.01,9.0,2.5\n0.1,8.0,1.5\n1.0,7.0,0.5\n10.0,6.0,0.05\n";
    let config = IngestConfig {
        frequency_unit_override: Some(1.0),
        impedance_unit_override: Some(1.0),
        sign: SignConvention::CapacitiveNegative,
        ..IngestConfig::default()
    };
    let imported = ImportedSpectrum::from_csv_str(text, "sample.csv", &config).unwrap();
    let first = imported.spectrum.points[0];
    // The kHz/kΩ header scales are replaced, not multiplied on top.
    assert!((first.frequency_hz - 0.001).abs() < 1e-15);
    assert!((first.z_re - 10.0).abs() < 1e-12);
    assert!((first.z_im - 3.0).abs() < 1e-12);
    let reasons = imported
        .provenance
        .transformations
        .iter()
        .filter(|entry| entry.operation.ends_with("_unit_scaled"))
        .map(|entry| entry.reason.as_str())
        .collect::<Vec<_>>();
    assert_eq!(reasons.len(), 2, "{reasons:?}");
    assert!(
        reasons.iter().all(|reason| reason.contains("(override)")),
        "{reasons:?}"
    );
}

#[test]
fn unit_override_keeps_the_declared_imaginary_sign() {
    let text = "freq/Hz,Re(Z)/Ohm,-Im(Z)/kOhm\n\
                1000,65.4,0.39\n500,64.9,0.71\n100,63.4,1.66\n10,57.9,9.94\n";
    let config = IngestConfig {
        impedance_unit_override: Some(1e3),
        ..IngestConfig::default()
    };
    let imported = ImportedSpectrum::from_csv_str(text, "sample.csv", &config).unwrap();
    assert_eq!(imported.spectrum.points.len(), 4);
    let highest = *imported.spectrum.points.last().unwrap();
    assert!((highest.frequency_hz - 1000.0).abs() < 1e-9);
    // The override replaces the scale; the declared `-Im(Z)` sign still flips.
    assert!((highest.z_im + 390.0).abs() < 1e-9);
    let operations = imported
        .provenance
        .transformations
        .iter()
        .map(|entry| entry.operation.as_str())
        .collect::<Vec<_>>();
    assert!(operations.contains(&"imaginary_column_negated"));
    let scaled = imported
        .provenance
        .transformations
        .iter()
        .find(|entry| entry.operation == "impedance_unit_scaled")
        .expect("override scale logged");
    assert!(scaled.reason.contains("(override)"), "{}", scaled.reason);
}

#[test]
fn impedance_alias_preamble_falls_back_to_headerless() {
    let text = "Zreal vs Zimag\n1,10,-1\n2,9,-2\n4,8,-3\n8,7,-4\n";
    let imported = import(text);
    assert_eq!(imported.spectrum.points.len(), 4);
    let first = imported.spectrum.points[0];
    assert_eq!(first.frequency_hz, 1.0);
    assert_eq!(first.z_re, 10.0);
    assert_eq!(first.z_im, -1.0);
    assert!(imported
        .provenance
        .transformations
        .iter()
        .any(|entry| entry.operation == "headerless_table_assumed"));
}

#[test]
fn versastudio_section_tags_terminate_the_data_block() {
    // VersaStudio exports close the data block with `</Segment1>`; the tag
    // must terminate the block instead of being parsed as a malformed row
    // (the two-pass scanner rule of gate D4.1).
    let text = "<Segment1>\n\
        Definition=Segment #, Point #, E(V), I(A), Elapsed Time(s), ADC Sync Input(V), Current Range, Status, E Applied(V), Frequency(Hz), E Real, E Imag, I Real, I Imag, Z Real, Z Imag, E2 Status, E2(V), E2 Real, E2 Imag, Z2 Real, Z2 Imag, ActionId, AC Amplitude, 0\n\
        0,0,0,-3.2E-06,1.8,-0.0024,5,53,0,100000,-0.0036,-0.0179,-9.1E-05,-0.0003,10.0,-2.0,0,0,0,0,0,0,21,0.02\n\
        0,1,0,-3.2E-06,2.1,-0.0024,5,53,0,10000,-0.02,-0.0073,-0.00035,-0.00011,9.0,-3.0,0,0,0,0,0,0,21,0.02\n\
        0,2,0,-3.2E-06,2.6,-0.0024,5,53,0,1000,-0.019,-0.0102,0.00032,-0.00017,8.0,-4.0,0,0,0,0,0,0,21,0.02\n\
        0,3,0,-3.2E-06,3.0,-0.0027,5,53,0,100,-0.019,-0.0094,-0.00031,-0.00017,7.0,-5.0,0,0,0,0,0,0,21,0.02\n\
        </Segment1>\n\
        <Graph1>\n\
        Analysis=0\n";
    let imported = import(text);
    assert_eq!(imported.spectrum.points.len(), 4);
    // The points are sorted by ascending frequency.
    let first = imported.spectrum.points[0];
    assert_eq!(first.frequency_hz, 100.0);
    assert_eq!(first.z_re, 7.0);
    assert_eq!(first.z_im, -5.0);
}

#[test]
fn from_csv_path_rejects_oversized_files_before_reading() {
    let path = std::env::temp_dir().join("eis-core-oversized.csv");
    let content = "frequency_hz,z_re,z_im\n1,10,0\n2,9,-1\n4,8,-2\n8,7,-3\n16,6,-4\n";
    std::fs::write(&path, content).unwrap();
    let config = IngestConfig {
        max_file_bytes: 16,
        ..IngestConfig::default()
    };
    let error = ImportedSpectrum::from_csv_path(&path, &config).unwrap_err();
    assert!(error.to_string().contains("max_file_bytes"), "{error}");
    let _ = std::fs::remove_file(path);
}

#[test]
fn explicit_positive_capacitive_logs_a_configured_reason() {
    let text = "frequency_hz,z_re,z_im\n1,10,1\n2,9,0.5\n4,8,0.2\n8,7,0.1\n16,6,0.05\n";
    let config = IngestConfig {
        sign: SignConvention::CapacitivePositive,
        ..IngestConfig::default()
    };
    let imported = ImportedSpectrum::from_csv_str(text, "sample.csv", &config).unwrap();
    assert!(imported.spectrum.points[0].z_im < 0.0);
    let reason = imported
        .provenance
        .transformations
        .iter()
        .find(|entry| entry.operation == "imaginary_sign_flipped")
        .map(|entry| entry.reason.as_str())
        .unwrap();
    assert_eq!(reason, "configured positive-capacitive convention");
}
