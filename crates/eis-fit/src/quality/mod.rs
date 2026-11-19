//! Data quality control for EIS spectra.
//!
//! The report keeps `usable_for_fitting` and `usable_for_training` separate: a
//! spectrum can be useful for exploration yet not reliable enough to join the
//! training set. No point is ever removed silently; problems are reported as
//! warnings and outlier indices.

#[cfg(test)]
mod tests;
mod train;

use eis_core::{ImportedSpectrum, Spectrum};
use serde::{Deserialize, Serialize};

pub use train::{
    apply_parameter_ratio, assess_train_sufficiency, TrainSufficiencyConfig,
    TrainSufficiencyReport, TrainSufficiencyState,
};

/// Quality-control configuration.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct QualityConfig {
    /// Minimum number of points to consider the spectrum usable.
    pub min_points: usize,
    /// Minimum point density for fitting (points per decade).
    pub min_points_per_decade: f64,
    /// Minimum point density for training (points per decade).
    pub training_points_per_decade: f64,
    /// Robust z-score above which a point is an outlier.
    pub outlier_threshold: f64,
    /// A logarithmic gap larger than this factor times the median is a gap.
    pub gap_factor: f64,
    /// Maximum relative noise accepted for training.
    pub noise_training_limit: f64,
    /// Maximum phase jump between consecutive points (rad).
    pub max_phase_jump: f64,
    /// Maximum `log10 |Z|` jump between consecutive points.
    pub max_magnitude_jump: f64,
}

impl Default for QualityConfig {
    fn default() -> Self {
        Self {
            min_points: 10,
            min_points_per_decade: 3.0,
            training_points_per_decade: 5.0,
            outlier_threshold: 5.0,
            gap_factor: 3.0,
            noise_training_limit: 0.02,
            max_phase_jump: 0.6,
            max_magnitude_jump: 0.5,
        }
    }
}

/// Quality report for one spectrum.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct QualityReport {
    /// Overall score in `[0, 1]`.
    pub quality_score: f64,
    pub usable_for_fitting: bool,
    pub usable_for_training: bool,
    pub point_count: usize,
    pub frequency_decades: f64,
    pub points_per_decade: f64,
    /// Duplicated frequencies consolidated during ingestion.
    pub duplicate_count: usize,
    /// Estimated missing points from anomalous logarithmic gaps.
    pub missing_frequency_count: usize,
    /// Indices (in the input order) of robust outliers.
    pub outlier_indices: Vec<usize>,
    /// Estimated relative noise of `log10 |Z|`.
    pub estimated_noise: f64,
    /// Fraction of points with `Z'' > 0`.
    pub inductive_fraction: f64,
    /// `capacitive`, `inductive` or `mixed`.
    pub dominant_sign: String,
    /// Largest phase jump between consecutive points (rad).
    pub phase_continuity: f64,
    /// Largest `log10 |Z|` jump between consecutive points.
    pub magnitude_continuity: f64,
    /// Heuristic low-frequency drift suspicion.
    pub suspected_drift: bool,
    /// Repeated identical values in a row (possible saturation).
    pub saturation: bool,
    /// Indices (in the input order) of abrupt changes.
    pub abrupt_change_indices: Vec<usize>,
    pub warnings: Vec<String>,
}

/// Assesses a spectrum without ingestion context.
pub fn assess(spectrum: &Spectrum, config: &QualityConfig) -> QualityReport {
    assess_with_duplicates(spectrum, 0, config)
}

/// Assesses an imported spectrum, taking duplicates from its provenance.
pub fn assess_imported(imported: &ImportedSpectrum, config: &QualityConfig) -> QualityReport {
    assess_with_duplicates(&imported.spectrum, imported.duplicate_count(), config)
}

fn assess_with_duplicates(
    spectrum: &Spectrum,
    duplicates: usize,
    config: &QualityConfig,
) -> QualityReport {
    // `Spectrum` normally guarantees at least four points, but its fields are
    // public, so a struct literal can hold an empty list. Return a minimal
    // report instead of indexing `log_f[0]`.
    if spectrum.points.is_empty() {
        return QualityReport {
            quality_score: 0.0,
            usable_for_fitting: false,
            usable_for_training: false,
            point_count: 0,
            frequency_decades: 0.0,
            points_per_decade: 0.0,
            duplicate_count: duplicates,
            missing_frequency_count: 0,
            outlier_indices: Vec::new(),
            estimated_noise: 0.0,
            inductive_fraction: 0.0,
            dominant_sign: "capacitive".to_string(),
            phase_continuity: 0.0,
            magnitude_continuity: 0.0,
            suspected_drift: false,
            saturation: false,
            abrupt_change_indices: Vec::new(),
            warnings: vec!["empty spectrum".to_string()],
        };
    }
    // Work in ascending frequency while remembering the input indices.
    let mut order = (0..spectrum.points.len()).collect::<Vec<_>>();
    order.sort_by(|&a, &b| {
        spectrum.points[a]
            .frequency_hz
            .total_cmp(&spectrum.points[b].frequency_hz)
    });
    let points = order
        .iter()
        .map(|&index| spectrum.points[index])
        .collect::<Vec<_>>();
    let n = points.len();
    let log_f = points
        .iter()
        .map(|point| point.frequency_hz.log10())
        .collect::<Vec<_>>();
    let log_magnitude = points
        .iter()
        .map(|point| point.z().norm().max(1e-300).log10())
        .collect::<Vec<_>>();
    let phase = points
        .iter()
        .map(|point| point.z().arg())
        .collect::<Vec<_>>();

    let frequency_decades = log_f.last().copied().unwrap_or(0.0) - log_f[0];
    let points_per_decade = if frequency_decades > 0.0 {
        (n - 1) as f64 / frequency_decades
    } else {
        n as f64
    };

    // Logarithmic gaps.
    let spacings = log_f
        .windows(2)
        .map(|pair| pair[1] - pair[0])
        .collect::<Vec<_>>();
    let median_spacing = median(&spacings).max(1e-9);
    let mut missing_frequency_count = 0usize;
    for &spacing in &spacings {
        if spacing > config.gap_factor * median_spacing {
            missing_frequency_count +=
                ((spacing / median_spacing).round() as usize).saturating_sub(1);
        }
    }

    // Continuity and abrupt changes.
    let mut phase_continuity = 0.0f64;
    let mut magnitude_continuity = 0.0f64;
    let mut abrupt_change_indices = Vec::new();
    for i in 1..n {
        let phase_jump = wrapped_difference(phase[i] - phase[i - 1]);
        let magnitude_jump = (log_magnitude[i] - log_magnitude[i - 1]).abs();
        phase_continuity = phase_continuity.max(phase_jump.abs());
        magnitude_continuity = magnitude_continuity.max(magnitude_jump);
        let is_gap = spacings[i - 1] > config.gap_factor * median_spacing;
        if !is_gap
            && (magnitude_jump > config.max_magnitude_jump
                || phase_jump.abs() > config.max_phase_jump)
        {
            abrupt_change_indices.push(order[i]);
        }
    }

    // Robust outliers and noise from a 7-point quartic Savitzky-Golay
    // residual: the filter removes trends up to fourth order. Outliers are
    // detected against the local median so the smooth systematic part of the
    // residual is not flagged.
    let mut outlier_indices = Vec::new();
    let mut estimated_noise = 0.0;
    let residual = (3..n.saturating_sub(3))
        .map(|i| {
            (2.0 * log_magnitude[i - 3] - 3.0 * log_magnitude[i - 2] - 6.0 * log_magnitude[i - 1]
                + 14.0 * log_magnitude[i]
                - 6.0 * log_magnitude[i + 1]
                - 3.0 * log_magnitude[i + 2]
                + 2.0 * log_magnitude[i + 3])
                / 21.0
        })
        .collect::<Vec<_>>();
    if residual.len() >= 3 {
        let center = median(&residual);
        let mad = median(
            &residual
                .iter()
                .map(|value| (value - center).abs())
                .collect::<Vec<_>>(),
        );
        let scale = 1.4826 * mad;
        // Variance of the 7-point quartic residual is (2/3) σ²; the report
        // expresses noise as a relative value (σ_log10 · ln 10).
        estimated_noise = scale / (2.0f64 / 3.0).sqrt() * std::f64::consts::LN_10;
        let window = 15usize;
        let mut flagged = Vec::new();
        for (offset, &value) in residual.iter().enumerate() {
            let lo = offset.saturating_sub(window);
            let hi = (offset + window + 1).min(residual.len());
            let local = &residual[lo..hi];
            let local_center = median(local);
            let local_mad = median(
                &local
                    .iter()
                    .map(|sample| (sample - local_center).abs())
                    .collect::<Vec<_>>(),
            );
            let local_scale = 1.4826 * local_mad;
            if local_scale > 0.0 {
                let z_score = (value - local_center).abs() / local_scale;
                if z_score > config.outlier_threshold {
                    // Residual index in frequency-sorted order.
                    flagged.push((offset + 3, z_score));
                }
            }
        }
        // A single outlier contaminates several consecutive residuals of the
        // 7-point filter; collapse clusters within its support radius to the
        // strongest point. The residuals live in frequency-sorted order, so
        // the collapse runs on sorted indices and is mapped back to input
        // indices afterwards.
        flagged.sort_by_key(|(index, _)| *index);
        let mut collapsed = Vec::new();
        let mut best: Option<(usize, f64)> = None;
        for (index, z_score) in flagged {
            match best {
                Some((best_index, best_score)) if index <= best_index + 3 => {
                    if z_score > best_score {
                        best = Some((index, z_score));
                    }
                }
                Some((best_index, _)) => {
                    collapsed.push(best_index);
                    best = Some((index, z_score));
                }
                None => best = Some((index, z_score)),
            }
        }
        if let Some((best_index, _)) = best {
            collapsed.push(best_index);
        }
        outlier_indices = collapsed.into_iter().map(|index| order[index]).collect();
    }

    let inductive_count = points.iter().filter(|point| point.z_im > 0.0).count();
    let inductive_fraction = inductive_count as f64 / n as f64;
    let dominant_sign = if inductive_fraction >= 0.8 {
        "inductive"
    } else if inductive_fraction <= 0.2 {
        "capacitive"
    } else {
        "mixed"
    }
    .to_string();

    // Repeated identical values in a row.
    let mut saturation = false;
    let mut run = 1usize;
    for i in 1..n {
        if points[i].z_re == points[i - 1].z_re && points[i].z_im == points[i - 1].z_im {
            run += 1;
            saturation |= run >= 3;
        } else {
            run = 1;
        }
    }

    // Drift suspicion: the Lin-KK low-band residual is the reference check
    // ; for very short spectra fall back to a slope heuristic.
    let scale = points
        .iter()
        .map(|point| point.z().norm())
        .fold(0.0, f64::max)
        .max(1e-300);
    // The slope heuristic is the fallback only: on spectra long enough for
    // the Lin-KK check it fired on 122 of the 512 drift-free `frozen500`
    // spectra (the low-frequency flank of an arc flattens without drift),
    // while the Lin-KK low-band residual fired on none.
    let slope_drift = if (8..20).contains(&n) {
        let quarter = n / 4;
        let low = slope(
            &log_f[..quarter],
            &points[..quarter]
                .iter()
                .map(|point| point.z_im / scale)
                .collect::<Vec<_>>(),
        );
        let mid = slope(
            &log_f[quarter..2 * quarter],
            &points[quarter..2 * quarter]
                .iter()
                .map(|point| point.z_im / scale)
                .collect::<Vec<_>>(),
        );
        // A capacitive response decays with frequency (negative slope); drift
        // flattens the low-frequency end.
        mid < -0.01 && low > 0.5 * mid
    } else {
        false
    };
    let kk_drift = if n >= 20 {
        crate::kk::lin_kk(
            spectrum,
            &crate::kk::KkConfig {
                max_terms: Some(n.min(60)),
                ..Default::default()
            },
        )
        .map(|report| report.suspected_drift)
        .unwrap_or(false)
    } else {
        false
    };
    let suspected_drift = slope_drift || kk_drift;

    let mut score = 1.0;
    if n < config.min_points {
        score -= 0.4;
    }
    if frequency_decades < 2.0 {
        score -= 0.2;
    }
    if points_per_decade < config.min_points_per_decade {
        score -= 0.15;
    }
    score -= 0.05 * duplicates.min(4) as f64;
    score -= 0.03 * missing_frequency_count.min(5) as f64;
    score -= 0.1 * outlier_indices.len().min(3) as f64;
    if estimated_noise > 0.05 {
        score -= 0.2;
    } else if estimated_noise > config.noise_training_limit {
        score -= 0.1;
    }
    if suspected_drift {
        score -= 0.2;
    }
    if saturation {
        score -= 0.3;
    }
    if dominant_sign == "mixed" {
        score -= 0.1;
    }
    if !abrupt_change_indices.is_empty() {
        score -= 0.1;
    }
    let quality_score = score.clamp(0.0, 1.0);

    let usable_for_fitting =
        quality_score >= 0.5 && n >= config.min_points && !saturation && frequency_decades >= 1.0;
    let usable_for_training = usable_for_fitting
        && outlier_indices.is_empty()
        && !suspected_drift
        && estimated_noise <= config.noise_training_limit
        && duplicates == 0
        && points_per_decade >= config.training_points_per_decade
        && dominant_sign != "mixed";

    let mut warnings = Vec::new();
    if n < config.min_points {
        warnings.push(format!("Too few points ({n})"));
    }
    if frequency_decades < 2.0 {
        warnings.push(format!(
            "Narrow frequency window ({frequency_decades:.2} decades)"
        ));
    }
    if points_per_decade < config.min_points_per_decade {
        warnings.push(format!(
            "Low point density ({points_per_decade:.1} per decade)"
        ));
    }
    if duplicates > 0 {
        warnings.push(format!("{duplicates} duplicate frequencies"));
    }
    if missing_frequency_count > 0 {
        warnings.push(format!(
            "{missing_frequency_count} missing frequencies (log gaps)"
        ));
    }
    if !outlier_indices.is_empty() {
        warnings.push(format!("{} robust outliers", outlier_indices.len()));
    }
    if estimated_noise > config.noise_training_limit {
        warnings.push(format!(
            "Estimated relative noise {estimated_noise:.3} exceeds the training limit"
        ));
    }
    if suspected_drift {
        warnings.push("Possible low-frequency drift".to_string());
    }
    if saturation {
        warnings.push("Repeated identical values (possible saturation)".to_string());
    }
    if dominant_sign == "mixed" {
        warnings.push("Mixed capacitive/inductive sign".to_string());
    }
    if inductive_count > 0 {
        warnings.push(format!(
            "Inductive region present ({:.0}% of points)",
            100.0 * inductive_fraction
        ));
    }
    if !abrupt_change_indices.is_empty() {
        warnings.push(format!(
            "{} abrupt changes between consecutive points",
            abrupt_change_indices.len()
        ));
    }

    QualityReport {
        quality_score,
        usable_for_fitting,
        usable_for_training,
        point_count: n,
        frequency_decades,
        points_per_decade,
        duplicate_count: duplicates,
        missing_frequency_count,
        outlier_indices,
        estimated_noise,
        inductive_fraction,
        dominant_sign,
        phase_continuity,
        magnitude_continuity,
        suspected_drift,
        saturation,
        abrupt_change_indices,
        warnings,
    }
}

/// Median of a slice (0 for an empty slice); sorts a copy internally.
pub(super) fn median(values: &[f64]) -> f64 {
    if values.is_empty() {
        return 0.0;
    }
    let mut sorted = values.to_vec();
    sorted.sort_by(f64::total_cmp);
    let middle = sorted.len() / 2;
    if sorted.len().is_multiple_of(2) {
        0.5 * (sorted[middle - 1] + sorted[middle])
    } else {
        sorted[middle]
    }
}

/// Least-squares slope of `y` against `x`.
pub(super) fn slope(x: &[f64], y: &[f64]) -> f64 {
    let n = x.len() as f64;
    let mean_x = x.iter().sum::<f64>() / n;
    let mean_y = y.iter().sum::<f64>() / n;
    let mut numerator = 0.0;
    let mut denominator = 0.0;
    for (xi, yi) in x.iter().zip(y) {
        numerator += (xi - mean_x) * (yi - mean_y);
        denominator += (xi - mean_x).powi(2);
    }
    if denominator <= 0.0 {
        0.0
    } else {
        numerator / denominator
    }
}

/// Difference wrapped into `(-π, π]`.
fn wrapped_difference(difference: f64) -> f64 {
    let mut value = difference;
    while value > std::f64::consts::PI {
        value -= std::f64::consts::TAU;
    }
    while value <= -std::f64::consts::PI {
        value += std::f64::consts::TAU;
    }
    value
}
