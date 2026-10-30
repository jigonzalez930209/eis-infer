//! Generic table scanner for instrument exports: delimiter detection,
//! preamble skipping, quoted headers, headerless numeric tables and
//! per-column unit/sign handling.

use super::columns::{is_unit_token, match_token, select_roles, select_roles_with_units, Roles};
use super::metadata::Transformation;
use crate::spectrum::Point;

/// Maximum number of lines scanned while looking for the header.
const MAX_HEADER_SCAN: usize = 2_000;
/// Maximum number of individual skipped-row entries recorded.
const MAX_INDIVIDUAL_SKIPS: usize = 20;

/// Parsed table with the decisions taken by the scanner.
pub(super) struct ParsedTable {
    pub points: Vec<Point>,
    pub transformations: Vec<Transformation>,
}

/// Parses a text table into points already in the internal unit convention.
///
/// The optional `frequency_override`/`impedance_override` factors replace the
/// unit scales detected from the header when set; both are recorded in the
/// transformation log. An impedance override replaces the scale only, so a
/// declared `-Im(Z)` sign is still applied and logged.
pub(super) fn parse_table(
    text: &str,
    max_rows: usize,
    frequency_override: Option<f64>,
    impedance_override: Option<f64>,
) -> anyhow::Result<ParsedTable> {
    let lines = text
        .lines()
        .map(|line| line.trim_end_matches('\r'))
        .collect::<Vec<_>>();
    let mut format = detect_format(&lines)?;
    apply_unit_overrides(&mut format.roles, frequency_override, impedance_override);
    let mut transformations = Vec::new();
    if format.headerless {
        transformations.push(Transformation {
            operation: "headerless_table_assumed".to_string(),
            original_index: None,
            frequency_hz: None,
            reason: "columns assumed to be frequency, z_re, z_im".to_string(),
        });
    } else {
        transformations.push(Transformation {
            operation: "header_detected".to_string(),
            original_index: Some(format.header_line),
            frequency_hz: None,
            reason: format!(
                "line {} with delimiter '{}'",
                format.header_line,
                delimiter_name(format.delimiter)
            ),
        });
    }
    if let Some(factor) = frequency_override {
        transformations.push(Transformation {
            operation: "frequency_unit_scaled".to_string(),
            original_index: None,
            frequency_hz: None,
            reason: format!("frequency multiplied by {factor} (override)"),
        });
    } else if format.roles.frequency.scale != 1.0 {
        transformations.push(Transformation {
            operation: "frequency_unit_scaled".to_string(),
            original_index: None,
            frequency_hz: None,
            reason: format!("frequency multiplied by {}", format.roles.frequency.scale),
        });
    }
    if let Some(factor) = impedance_override {
        transformations.push(Transformation {
            operation: "impedance_unit_scaled".to_string(),
            original_index: None,
            frequency_hz: None,
            reason: format!("impedance multiplied by {factor} (override)"),
        });
    } else if !format.roles.use_phase {
        if format.roles.real.scale != 1.0 || format.roles.imag.scale != 1.0 {
            transformations.push(Transformation {
                operation: "impedance_unit_scaled".to_string(),
                original_index: None,
                frequency_hz: None,
                reason: format!(
                    "impedance multiplied by {} (real) and {} (imaginary)",
                    format.roles.real.scale, format.roles.imag.scale
                ),
            });
        }
    } else if format.roles.real.scale != 1.0 {
        transformations.push(Transformation {
            operation: "impedance_unit_scaled".to_string(),
            original_index: None,
            frequency_hz: None,
            reason: format!("magnitude multiplied by {}", format.roles.real.scale),
        });
    }
    // A declared `-Im(Z)` sign survives an impedance override: the override
    // replaces the scale only, so the sign is logged independently.
    if !format.roles.use_phase && format.roles.imag.sign < 0.0 {
        transformations.push(Transformation {
            operation: "imaginary_column_negated".to_string(),
            original_index: None,
            frequency_hz: None,
            reason: "header declares a negated imaginary part".to_string(),
        });
    }

    let (points, skipped, row_transformations) = parse_rows(&lines, &format, max_rows)?;
    transformations.extend(row_transformations);
    if skipped > MAX_INDIVIDUAL_SKIPS {
        transformations.push(Transformation {
            operation: "rows_skipped".to_string(),
            original_index: None,
            frequency_hz: None,
            reason: format!("{skipped} rows skipped during parsing"),
        });
    }
    anyhow::ensure!(!points.is_empty(), "no valid data rows found");
    Ok(ParsedTable {
        points,
        transformations,
    })
}

/// Detected table layout.
struct Format {
    delimiter: char,
    /// 0-based index into the line array.
    header_line: usize,
    roles: Roles,
    headerless: bool,
}

/// Replaces the header-detected unit scales with the explicit overrides.
///
/// The complex path scales the real and the imaginary parts; the
/// magnitude/phase path scales the magnitude only (the phase keeps its own
/// radians/degrees conversion).
fn apply_unit_overrides(roles: &mut Roles, frequency: Option<f64>, impedance: Option<f64>) {
    if let Some(factor) = frequency {
        roles.frequency.scale = factor;
    }
    if let Some(factor) = impedance {
        roles.real.scale = factor;
        if !roles.use_phase {
            roles.imag.scale = factor;
        }
    }
}

/// Finds the header (or the first numeric row of a headerless table).
fn detect_format(lines: &[&str]) -> anyhow::Result<Format> {
    let mut candidates = Vec::new();
    for (index, line) in lines.iter().enumerate().take(MAX_HEADER_SCAN) {
        let trimmed = line.trim();
        if trimmed.is_empty() || is_comment(trimmed) {
            continue;
        }
        candidates.push(index);
    }
    anyhow::ensure!(!candidates.is_empty(), "empty table");

    let mut saw_impedance_header = false;
    for (position, window) in candidates.windows(2).enumerate() {
        let index = window[0];
        let next = window[1];
        let header_line = lines[index].trim();
        let data_line = lines[next].trim();
        let data_delimiter = detect_delimiter(data_line);
        let expected = split_fields(data_line, data_delimiter).len();
        let header_fields = if data_delimiter == ' ' || !header_line.contains(data_delimiter) {
            split_fields(header_line, ' ')
        } else {
            split_fields(header_line, data_delimiter)
        };
        let tokens = expand_tokens(&header_fields, expected);
        let following = candidates.get(position + 2).map(|&line| lines[line].trim());
        if let Some((roles, delimiter)) = match_units_continuation(&tokens, data_line, following) {
            return Ok(Format {
                delimiter,
                header_line: next,
                roles,
                headerless: false,
            });
        }
        if let Some(roles) = select_roles(&tokens) {
            return Ok(Format {
                delimiter: data_delimiter,
                header_line: index,
                roles,
                headerless: false,
            });
        }
        if tokens.iter().any(|token| {
            matches!(
                match_token(0, token).map(|entry| entry.column),
                Some(super::columns::Column::ZRe)
                    | Some(super::columns::Column::ZIm)
                    | Some(super::columns::Column::Magnitude)
                    | Some(super::columns::Column::Phase)
            )
        }) {
            saw_impedance_header = true;
        }
    }

    for &index in &candidates {
        let line = lines[index].trim();
        if is_numeric_row(line) {
            let delimiter = detect_delimiter(line);
            let tokens = ["frequency", "z_re", "z_im"].map(str::to_string);
            let roles = select_roles(&tokens).expect("assumed roles are valid");
            return Ok(Format {
                delimiter,
                header_line: index,
                roles,
                headerless: true,
            });
        }
    }
    anyhow::ensure!(
        !saw_impedance_header,
        "impedance columns found but the frequency column is missing"
    );
    anyhow::bail!("could not find a header or a numeric table")
}

/// Reads a units-only line that continues a header (`Freq Z' Z''` followed by
/// `kHz Ohm Ohm`) and combines both rows so the declared scales are applied.
///
/// `following` is the first candidate line after the units line; it must be a
/// numeric data row. Returns the roles and the delimiter of that data row, or
/// `None` when the units row is absent/unrecognized or no numeric data follows.
fn match_units_continuation(
    header_tokens: &[String],
    units_line: &str,
    following: Option<&str>,
) -> Option<(Roles, char)> {
    if !is_units_row(units_line) {
        return None;
    }
    let units = split_fields(units_line, detect_delimiter(units_line));
    let data_line = following?;
    if !is_numeric_row(data_line) {
        return None;
    }
    let roles = select_roles_with_units(header_tokens, &units)?;
    Some((roles, detect_delimiter(data_line)))
}

/// True when every field of the line is a bare unit token (`kHz Ohm Ohm`).
fn is_units_row(line: &str) -> bool {
    let fields = split_fields(line, detect_delimiter(line));
    !fields.is_empty() && fields.iter().all(|field| is_unit_token(field))
}

/// True when the line is a numeric data row (at least 3 fields, all `f64`).
fn is_numeric_row(line: &str) -> bool {
    let fields = split_fields(line, detect_delimiter(line));
    fields.len() >= 3 && fields.iter().all(|field| field.parse::<f64>().is_ok())
}

/// Parses the data rows, applying unit scales and declared column signs.
fn parse_rows(
    lines: &[&str],
    format: &Format,
    max_rows: usize,
) -> anyhow::Result<(Vec<Point>, usize, Vec<Transformation>)> {
    let required_max = format
        .roles
        .frequency
        .index
        .max(format.roles.real.index)
        .max(format.roles.imag.index);
    let mut points = Vec::new();
    let mut transformations = Vec::new();
    let mut skipped = 0usize;
    let mut started = false;
    let data_start = if format.headerless {
        format.header_line
    } else {
        format.header_line + 1
    };
    for (index, line) in lines.iter().enumerate().skip(data_start) {
        let trimmed = line.trim();
        if trimmed.is_empty() || is_comment(trimmed) {
            continue;
        }
        let fields = split_fields(trimmed, format.delimiter);
        // Section tags (for example `</Segment1>` in VersaStudio exports)
        // terminate the data block regardless of the field count: the
        // two-pass scanner must not treat free-text tags as malformed rows.
        if trimmed.starts_with('<') {
            if started {
                break;
            }
            continue;
        }
        // A section boundary is free text, not `NaN`/`inf`: those parse as
        // `f64` and must reach `parse_field`, which records a skip.
        let non_numeric = fields
            .iter()
            .filter(|field| !field.is_empty() && field.parse::<f64>().is_err())
            .count();
        if fields.len() <= required_max || non_numeric >= 2 {
            if non_numeric >= 2 {
                if !started {
                    continue; // section note between the header and the data
                }
                break; // new section or repeated header
            }
            anyhow::bail!("missing fields in line {}", index + 1);
        }
        anyhow::ensure!(
            points.len() < max_rows,
            "row limit {max_rows} exceeded at line {}",
            index + 1
        );
        let frequency = parse_field(fields[format.roles.frequency.index].trim());
        let real = parse_field(fields[format.roles.real.index].trim());
        let imag = parse_field(fields[format.roles.imag.index].trim());
        match (frequency, real, imag) {
            (Field::Value(f), Field::Value(re), Field::Value(im)) => {
                let frequency_hz = f * format.roles.frequency.scale;
                let (z_re, z_im) = if format.roles.use_phase {
                    let magnitude = re * format.roles.real.scale;
                    let radians = if format.roles.imag.phase_degrees {
                        im.to_radians()
                    } else {
                        im
                    };
                    (magnitude * radians.cos(), magnitude * radians.sin())
                } else {
                    (
                        re * format.roles.real.scale * format.roles.real.sign,
                        im * format.roles.imag.scale * format.roles.imag.sign,
                    )
                };
                if frequency_hz <= 0.0 {
                    skipped += 1;
                    record_skip(
                        &mut transformations,
                        skipped,
                        "row_skipped_non_positive_frequency",
                        index,
                        None,
                    );
                    continue;
                }
                points.push(Point {
                    frequency_hz,
                    z_re,
                    z_im,
                });
                started = true;
            }
            (Field::Invalid, _, _) | (_, Field::Invalid, _) | (_, _, Field::Invalid) => {
                anyhow::bail!("invalid number in line {}", index + 1);
            }
            (Field::NonFinite, _, _) | (_, Field::NonFinite, _) | (_, _, Field::NonFinite) => {
                skipped += 1;
                record_skip(
                    &mut transformations,
                    skipped,
                    "row_skipped_non_finite",
                    index,
                    None,
                );
            }
            _ => {
                skipped += 1;
                record_skip(
                    &mut transformations,
                    skipped,
                    "row_skipped_incomplete",
                    index,
                    None,
                );
            }
        }
    }
    Ok((points, skipped, transformations))
}

/// Value of a required field.
enum Field {
    Value(f64),
    Empty,
    NonFinite,
    Invalid,
}

fn parse_field(raw: &str) -> Field {
    if raw.is_empty() {
        return Field::Empty;
    }
    match raw.parse::<f64>() {
        Ok(value) if value.is_finite() => Field::Value(value),
        Ok(_) => Field::NonFinite,
        Err(_) => Field::Invalid,
    }
}

/// Records individual skipped rows up to the cap.
fn record_skip(
    transformations: &mut Vec<Transformation>,
    count: usize,
    operation: &str,
    line_index: usize,
    frequency_hz: Option<f64>,
) {
    if count <= MAX_INDIVIDUAL_SKIPS {
        transformations.push(Transformation {
            operation: operation.to_string(),
            original_index: Some(line_index + 1),
            frequency_hz,
            reason: format!("line {}", line_index + 1),
        });
    }
}

fn is_comment(line: &str) -> bool {
    line.starts_with('#') || line.starts_with('!') || line.starts_with('%')
}

fn detect_delimiter(line: &str) -> char {
    if line.contains('\t') {
        '\t'
    } else if line.contains(',') {
        ','
    } else if line.contains(';') {
        ';'
    } else {
        ' '
    }
}

fn split_fields(line: &str, delimiter: char) -> Vec<String> {
    if delimiter == ' ' {
        line.split_whitespace()
            .map(|token| token.trim_matches('"').to_string())
            .collect()
    } else {
        line.split(delimiter)
            .map(|field| field.trim().trim_matches('"').trim().to_string())
            .collect()
    }
}

/// Expands space-separated names inside quoted header fields when needed.
///
/// Parenthetical unit fragments (`Freq (Hz)`) are merged back into the
/// previous token so the expanded count matches the data columns.
fn expand_tokens(fields: &[String], expected: usize) -> Vec<String> {
    if fields.len() == expected {
        return fields.to_vec();
    }
    let mut expanded: Vec<String> = Vec::new();
    for field in fields {
        for token in field.split_whitespace() {
            if token.starts_with('(') && !expanded.is_empty() {
                let last = expanded.last_mut().expect("non-empty");
                last.push(' ');
                last.push_str(token);
            } else {
                expanded.push(token.to_string());
            }
        }
    }
    if expanded.len() == expected {
        expanded
    } else {
        fields.to_vec()
    }
}

fn delimiter_name(delimiter: char) -> &'static str {
    match delimiter {
        '\t' => "tab",
        ',' => "comma",
        ';' => "semicolon",
        _ => "whitespace",
    }
}
