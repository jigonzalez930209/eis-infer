//! Header canonicalization, column recognition and unit parsing.

/// Column roles recognized in a tabular EIS file.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub(super) enum Column {
    Frequency,
    ZRe,
    ZIm,
    Magnitude,
    Phase,
}

/// A recognized column with its position, unit scale, phase unit and sign.
#[derive(Clone, Copy, Debug, PartialEq)]
pub(super) struct ColumnMatch {
    pub index: usize,
    pub column: Column,
    /// Multiplicative unit scale (1.0 when no unit is declared). `mHz` is
    /// millihertz; `MHz`/`MHZ`/`Mhz`/`mhz` are megahertz.
    pub scale: f64,
    /// True when a phase column is expressed in degrees.
    pub phase_degrees: bool,
    /// Sign declared in the header (`-Im(Z)` is negative).
    pub sign: f64,
}

/// Selected roles for a table.
#[derive(Clone, Copy, Debug, PartialEq)]
pub(super) struct Roles {
    pub frequency: ColumnMatch,
    /// `ZRe` or `Magnitude` column.
    pub real: ColumnMatch,
    /// `ZIm` or `Phase` column.
    pub imag: ColumnMatch,
    /// True when `real`/`imag` are magnitude and phase.
    pub use_phase: bool,
}

/// Canonical form of a header: lowercase ASCII alphanumerics, with `Ω`/`ω`
/// expanded to `ohm` and `µ`/`μ` to `u`.
pub(super) fn canonical(header: &str) -> String {
    let mut out = String::new();
    for ch in header.chars() {
        match ch {
            'Ω' | 'ω' => out.push_str("ohm"),
            'µ' | 'μ' => out.push('u'),
            c if c.is_ascii_alphanumeric() => out.push(c.to_ascii_lowercase()),
            _ => {}
        }
    }
    out
}

/// Known unit suffixes, longest first so compound units win over their tails.
const UNITS: [&str; 11] = [
    "megohm", "gohm", "kohm", "mohm", "ohm", "ghz", "mhz", "khz", "hz", "deg", "rad",
];

/// Splits a canonical name into its alias part and the declared unit suffix.
fn split_unit(name: &str) -> (&str, Option<&'static str>) {
    for unit in UNITS {
        if let Some(prefix) = name.strip_suffix(unit) {
            if is_alias_like(prefix) {
                return (prefix, Some(unit));
            }
        }
        let plural = format!("{unit}s");
        if let Some(prefix) = name.strip_suffix(&plural) {
            if is_alias_like(prefix) {
                return (prefix, Some(unit));
            }
        }
    }
    (name, None)
}

/// Canonical unit name when `name` is exactly a known unit (plural accepted).
fn unit_name(name: &str) -> Option<&'static str> {
    UNITS
        .iter()
        .copied()
        .find(|unit| name == *unit || name.strip_suffix('s') == Some(*unit))
}

/// True when `token` is a bare declared unit such as `kHz`, `Ohm` or `mHz`.
pub(super) fn is_unit_token(token: &str) -> bool {
    let name = canonical(token);
    !name.is_empty() && unit_name(&name).is_some()
}

/// Declared unit suffix of a token (`Z' (kΩ)` → `Some("kohm")`).
pub(super) fn declared_unit(token: &str) -> Option<&'static str> {
    let name = canonical(token);
    split_unit(&name).1
}

/// Selects roles from a header followed by a units row.
///
/// Header tokens without a declared unit receive the unit of the same column
/// (`Freq` + `kHz` → `Freq kHz`) before [`select_roles`] runs on the combined
/// tokens; a token that already carries a unit (`Freq (kHz)`) is kept as-is.
/// Returns `None` when the rows have different lengths or no roles match.
pub(super) fn select_roles_with_units(header: &[String], units: &[String]) -> Option<Roles> {
    if header.len() != units.len() {
        return None;
    }
    let combined = header
        .iter()
        .zip(units)
        .map(|(token, unit)| match declared_unit(token) {
            Some(_) => token.clone(),
            None => format!("{token} {unit}"),
        })
        .collect::<Vec<_>>();
    select_roles(&combined)
}

/// Multiplicative scale of a declared unit.
///
/// `mohm` is ambiguous between milli-ohm and mega-ohm; following EIS practice
/// it is interpreted as mega-ohm and can be overridden in the configuration.
/// `mHz` (exact camel case) is millihertz, while `MHz`, `MHZ`, `Mhz` and the
/// all-lowercase `mhz` are megahertz; canonicalization lowercases the token,
/// so the raw `original` is needed to disambiguate.
fn unit_scale(unit: Option<&str>, original: &str) -> f64 {
    match unit {
        Some("ghz") => 1e9,
        Some("mhz") => {
            if original.contains("mHz") {
                1e-3
            } else {
                1e6
            }
        }
        Some("khz") => 1e3,
        Some("gohm") => 1e9,
        Some("megohm" | "mohm") => 1e6,
        Some("kohm") => 1e3,
        _ => 1.0,
    }
}

/// True when `name` equals a known alias stem or extends it with digits.
fn is_alias_like(name: &str) -> bool {
    const STEMS: [&str; 18] = [
        "frequency",
        "freq",
        "f",
        "zreal",
        "zre",
        "rez",
        "zimag",
        "zim",
        "imz",
        "zabs",
        "absz",
        "zmag",
        "magz",
        "magnitude",
        "phase",
        "angle",
        "theta",
        "z",
    ];
    STEMS.iter().any(|stem| {
        name == *stem
            || name.strip_prefix(stem).is_some_and(|rest| {
                !rest.is_empty() && rest.chars().all(|c| c.is_ascii_digit() || c == '_')
            })
    })
}

/// Classifies a header into a column role.
///
/// Prime markers (`Z'`, `Z''`), double quotes (`Z"`) and bars (`|Z|`) are
/// resolved before alias matching because canonicalization removes them.
fn classify(name: &str, original: &str) -> Option<Column> {
    if original.contains("''")
        || original.contains('″')
        || original.contains('”')
        || original.contains('"')
    {
        return Some(Column::ZIm);
    }
    if original.contains('\'') || original.contains('′') || original.contains('’') {
        return Some(Column::ZRe);
    }
    if original.contains('|') && (original.contains('z') || original.contains('Z')) {
        return Some(Column::Magnitude);
    }
    let stripped = name;
    if stripped == "f" || stripped.starts_with("freq") {
        return Some(Column::Frequency);
    }
    if stripped.starts_with("phase")
        || stripped.starts_with("angle")
        || stripped.starts_with("theta")
    {
        return Some(Column::Phase);
    }
    if stripped.starts_with("zabs")
        || stripped.starts_with("absz")
        || stripped.starts_with("zmag")
        || stripped.starts_with("magz")
        || stripped.starts_with("magnitude")
        || stripped == "z"
    {
        return Some(Column::Magnitude);
    }
    if stripped.starts_with("zre")
        || stripped.starts_with("rez")
        || stripped == "real"
        || stripped == "z1"
    {
        return Some(Column::ZRe);
    }
    if stripped.starts_with("zim")
        || stripped.starts_with("imz")
        || stripped == "imag"
        || stripped == "z2"
    {
        return Some(Column::ZIm);
    }
    None
}

/// Matches one token, returning its role when recognized.
pub(super) fn match_token(index: usize, token: &str) -> Option<ColumnMatch> {
    let trimmed = token.trim();
    let name = canonical(trimmed);
    let (stripped, unit) = split_unit(&name);
    let column = classify(stripped, trimmed)?;
    let scale = match column {
        Column::Phase => 1.0,
        _ => unit_scale(unit, trimmed),
    };
    let sign = if column == Column::ZIm && trimmed.starts_with('-') {
        -1.0
    } else {
        1.0
    };
    Some(ColumnMatch {
        index,
        column,
        scale,
        phase_degrees: unit != Some("rad"),
        sign,
    })
}

/// Selects the roles of a table, preferring `(ZRe, ZIm)` over
/// `(Magnitude, Phase)`.
pub(super) fn select_roles(tokens: &[String]) -> Option<Roles> {
    let matches = tokens
        .iter()
        .enumerate()
        .filter_map(|(index, token)| match_token(index, token))
        .collect::<Vec<_>>();
    let find = |column: Column| matches.iter().find(|entry| entry.column == column).copied();
    let frequency = find(Column::Frequency)?;
    if let (Some(real), Some(imag)) = (find(Column::ZRe), find(Column::ZIm)) {
        return Some(Roles {
            frequency,
            real,
            imag,
            use_phase: false,
        });
    }
    let real = find(Column::Magnitude)?;
    let imag = find(Column::Phase)?;
    Some(Roles {
        frequency,
        real,
        imag,
        use_phase: true,
    })
}
