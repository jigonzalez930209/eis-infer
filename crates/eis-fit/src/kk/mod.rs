//! Kramers-Kronig consistency validation with the linear measurement model of
//! Boukamp/Schönleber (Lin-KK).
//!
//! The measurement model is
//!
//! ```text
//! Z(ω) = R0 + Σ_k R_k / (1 + jωτ_k) + jωL + 1 / (jωC)
//! ```
//!
//! with a fixed logarithmic grid of time constants `τ_k` covering the measured
//! window. The model is linear in `R0`, `R_k`, `L` and `1/C`, so it is solved
//! by modulus-weighted least squares. The report is not a boolean `passed`: it
//! includes residuals per frequency band, sensitivity to the number of terms
//! and drift suspicion.

mod model;

#[cfg(test)]
mod tests;

use eis_core::{Point, Spectrum};
use model::{band_residuals, fit, relative_residuals, rms, runs_z, schoenleber, signed_residuals};
use serde::{Deserialize, Serialize};

pub use crate::weighting::Weighting;

/// Lin-KK validation configuration.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct KkConfig {
    /// Number of RC terms; `None` uses the number of points (capped at 200).
    pub max_terms: Option<usize>,
    /// Residual weighting.
    pub weighting: Weighting,
    /// Include the inductive term `jωL`.
    pub with_inductance: bool,
    /// Include the capacitive term `1/(jωC)` (blocking electrodes).
    pub with_capacitance: bool,
    /// `relative_rms` threshold for `pass`.
    pub pass_rms: f64,
    /// Low-band residual threshold for `pass` (gate D3.1: a global pass with
    /// a drifting low band downgrades to `conditional_pass`).
    pub pass_low_rms: f64,
    /// `relative_rms` threshold for `conditional_pass`.
    pub conditional_rms: f64,
    /// Tikhonov regularization applied to the normalized design matrix.
    pub tikhonov: f64,
    /// Schönleber cutoff for the reduced ladder (the scan stops at
    /// `mu < cutoff`; the Schönleber et al. heuristic is 0.85).
    #[serde(default = "default_schoenleber_cutoff")]
    pub schoenleber_cutoff: f64,
    /// Maximum ladder size scanned for the Schönleber criterion.
    #[serde(default = "default_schoenleber_max_terms")]
    pub schoenleber_max_terms: usize,
    /// Robust IRLS reweighting of the measurement model.
    #[serde(default)]
    pub robust: bool,
    /// Huber threshold on the relative residual when `robust` is set.
    #[serde(default = "default_robust_delta")]
    pub robust_delta: f64,
    /// Maximum IRLS iterations when `robust` is set.
    #[serde(default = "default_robust_iterations")]
    pub robust_iterations: usize,
}

fn default_robust_delta() -> f64 {
    0.05
}

fn default_robust_iterations() -> usize {
    5
}

/// Default Schönleber cutoff (the published heuristic).
fn default_schoenleber_cutoff() -> f64 {
    0.85
}

/// Default maximum ladder for the Schönleber scan.
fn default_schoenleber_max_terms() -> usize {
    50
}

impl Default for KkConfig {
    fn default() -> Self {
        Self {
            max_terms: None,
            weighting: Weighting::Modulus,
            with_inductance: true,
            with_capacitance: true,
            pass_rms: 0.02,
            pass_low_rms: 0.03,
            conditional_rms: 0.05,
            tikhonov: 1e-10,
            schoenleber_cutoff: 0.85,
            schoenleber_max_terms: 50,
            robust: false,
            robust_delta: default_robust_delta(),
            robust_iterations: default_robust_iterations(),
        }
    }
}

/// Residual and fitted impedance of a single point.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct KkPoint {
    pub frequency_hz: f64,
    pub relative_residual: f64,
    pub z_fit_re: f64,
    pub z_fit_im: f64,
}

/// Full result of the Lin-KK validation.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct KkReport {
    /// `pass`, `conditional_pass` or `fail`.
    pub status: String,
    /// RMS of the relative residual of the main model.
    pub relative_rms: f64,
    pub high_frequency_residual: f64,
    pub mid_frequency_residual: f64,
    pub low_frequency_residual: f64,
    /// Probable drift: low-band residual much larger than the mid band.
    pub suspected_drift: bool,
    /// The residual keeps decreasing with the ladder size: the finite RC
    /// approximation limits it, not a physical inconsistency. Such a
    /// spectrum is classified `conditional_pass` even above the conditional
    /// threshold and is never downgraded when drift is suspected.
    #[serde(default)]
    pub approximation_limited: bool,
    /// Number of RC terms of the main model.
    pub terms: usize,
    /// RMS for each evaluated number of terms (sensitivity).
    pub relative_rms_by_terms: Vec<(usize, f64)>,
    pub points: Vec<KkPoint>,
    /// Frequencies with residuals well above the global noise floor.
    pub problematic_frequencies_hz: Vec<f64>,
    pub warnings: Vec<String>,
    /// Schönleber ladder size: the first `M` whose `mu` is below the cutoff
    /// (`None` when the scan was disabled).
    #[serde(default)]
    pub schoenleber_m: Option<usize>,
    /// Schönleber under/over-fitting measure at [`KkReport::schoenleber_m`]
    /// (`1 - negative mass / positive mass` of the ladder resistances).
    #[serde(default)]
    pub schoenleber_mu: Option<f64>,
    /// The report used the robust IRLS reweighting.
    #[serde(default)]
    pub robust: bool,
    /// Runs-test z-score of the signs of the real and imaginary residuals in
    /// frequency order (the more negative of the two).
    #[serde(default)]
    pub residual_runs_z: Option<f64>,
    /// The residual is above the conditional threshold but its signs are
    /// consistent with random noise: the spectrum is noisy, not
    /// Kramers–Kronig inconsistent, and is classified `conditional_pass`.
    #[serde(default)]
    pub noise_dominated: bool,
    /// Additive noise floor (ohm) of the error model
    /// `sigma^2 = a^2 |Z|^2 + b^2`, estimated from the Lin-KK residuals as
    /// `b / a` (`None` when the residuals show no additive component).
    #[serde(default)]
    pub noise_floor_ohm: Option<f64>,
}

/// Fits `e_i^2 = a^2 |Z_i|^2 + b^2` to the squared absolute Lin-KK residuals
/// by ordinary least squares and returns the floor `b / a`.
///
/// The floor is capped at the median `|Z|`, so it can never turn the fit into
/// an unweighted one; `None` when either coefficient is not positive or there
/// are fewer than 8 points.
fn noise_floor(moduli: &[f64], relative_residuals: &[f64]) -> Option<f64> {
    if moduli.len() < 8 {
        return None;
    }
    let x = moduli.iter().map(|m| m * m).collect::<Vec<_>>();
    let y = moduli
        .iter()
        .zip(relative_residuals)
        .map(|(m, r)| (m * r).powi(2))
        .collect::<Vec<_>>();
    let n = x.len() as f64;
    let mean_x = x.iter().sum::<f64>() / n;
    let mean_y = y.iter().sum::<f64>() / n;
    let sxx = x.iter().map(|v| (v - mean_x).powi(2)).sum::<f64>();
    let sxy = x
        .iter()
        .zip(&y)
        .map(|(a, b)| (a - mean_x) * (b - mean_y))
        .sum::<f64>();
    if sxx <= 0.0 {
        return None;
    }
    let slope = sxy / sxx;
    let intercept = mean_y - slope * mean_x;
    if !(slope > 0.0 && intercept > 0.0) {
        return None;
    }
    let mut sorted = moduli.to_vec();
    sorted.sort_by(f64::total_cmp);
    let median = sorted[sorted.len() / 2];
    Some((intercept / slope).sqrt().min(median))
}

/// Runs-test z-score below which the residual signs are taken as structured
/// (one-sided, about the 2.5 % level).
const STRUCTURED_RUNS_Z: f64 = -1.96;

/// True when the residual keeps decreasing with the ladder size: the finite
/// RC approximation limits it, not noise or an inconsistency.
fn still_improving_with_terms(by_terms: &[(usize, f64)], main_rms: f64) -> bool {
    by_terms
        .first()
        .is_some_and(|(_, small)| *small - main_rms > 0.1 * main_rms)
}

/// KK status from the band residuals; an approximation-limited residual
/// (see [`still_improving_with_terms`]) downgrades `fail` to
/// `conditional_pass`.
fn classify_status(
    main_rms: f64,
    low: f64,
    high: f64,
    approximation_limited: bool,
    noise_dominated: bool,
    config: &KkConfig,
) -> &'static str {
    if main_rms <= config.pass_rms && low <= config.pass_low_rms && high <= config.conditional_rms {
        "pass"
    } else if main_rms <= config.conditional_rms || approximation_limited || noise_dominated {
        "conditional_pass"
    } else {
        "fail"
    }
}

/// Runs the Lin-KK validation on a spectrum.
///
/// # Errors
///
/// Returns an error if the thresholds in `config` are inconsistent or if the
/// linear system cannot be solved.
pub fn lin_kk(spectrum: &Spectrum, config: &KkConfig) -> anyhow::Result<KkReport> {
    anyhow::ensure!(config.pass_rms > 0.0, "pass_rms must be positive");
    anyhow::ensure!(
        config.conditional_rms >= config.pass_rms,
        "conditional_rms must be greater than or equal to pass_rms"
    );
    let mut points = spectrum.points.clone();
    points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    let n = points.len();
    let terms = config.max_terms.unwrap_or(n).clamp(2, 200).min(n.max(2));

    let frequencies = points
        .iter()
        .map(|point| point.frequency_hz)
        .collect::<Vec<_>>();
    let impedances = points.iter().map(Point::z).collect::<Vec<_>>();

    let fitted = fit(&frequencies, &impedances, terms, config)?;
    let residuals = relative_residuals(&impedances, &fitted);
    let relative_rms = rms(&residuals);
    let (high, mid, low) = band_residuals(&frequencies, &residuals);

    // Sensitivity: repeat the fit with fewer terms to detect overfitting.
    let mut by_terms = Vec::new();
    let mut candidate_terms = vec![terms, terms / 2, terms / 4];
    candidate_terms.sort_unstable();
    candidate_terms.dedup();
    for candidate in candidate_terms {
        if candidate < 1 {
            continue;
        }
        let candidate_fitted = fit(&frequencies, &impedances, candidate, config)?;
        let rms = rms(&relative_residuals(&impedances, &candidate_fitted));
        by_terms.push((candidate, rms));
    }
    by_terms.sort_by_key(|(candidate, _)| *candidate);

    let main_rms = relative_rms;
    let half_rms = by_terms
        .iter()
        .find(|(candidate, _)| *candidate == terms / 2)
        .map(|(_, rms)| *rms);

    let suspected_drift = low > 2.0 * mid.max(1e-12) && low > 0.02;
    let mut warnings = Vec::new();
    if suspected_drift {
        warnings.push("Possible low-frequency drift".to_string());
    }
    if high > 2.0 * mid.max(1e-12) && high > 0.02 {
        warnings.push("High high-frequency residual (inductance or artifact?)".to_string());
    }
    if let Some(half) = half_rms {
        if main_rms < 0.5 * half {
            warnings.push("Residual strongly depends on the number of terms".to_string());
        }
    }
    if main_rms > config.conditional_rms {
        warnings.push("Significant Kramers-Kronig inconsistency".to_string());
    }
    // A residual above the conditional threshold that is still clearly
    // decreasing with the ladder size is limited by the finite RC
    // approximation (CPE-dominated spectra floor near 5 % even at 2 %
    // noise), not by a Kramers-Kronig inconsistency; suspected drift is
    // never downgraded (docs/DATA.md).
    let approximation_limited = !suspected_drift && still_improving_with_terms(&by_terms, main_rms);
    if approximation_limited && main_rms > config.conditional_rms {
        warnings.push(
            "Residual limited by the finite-ladder approximation (still decreasing with terms)"
                .to_string(),
        );
    }

    let problematic_threshold = (3.0 * main_rms).max(0.02);
    let problematic_frequencies_hz = points
        .iter()
        .zip(&residuals)
        .filter(|(_, residual)| **residual > problematic_threshold)
        .map(|(point, _)| point.frequency_hz)
        .collect::<Vec<_>>();

    // Schönleber criterion: the smallest reduced ladder whose resistances
    // carry enough negative mass (mirrors impedance.py's `c=0.85` protocol).
    let (schoenleber_m, schoenleber_mu) = if config.schoenleber_max_terms > 0 {
        let (m, mu) = schoenleber(&frequencies, &impedances, config)?;
        (Some(m), Some(mu))
    } else {
        (None, None)
    };

    // A large residual whose signs alternate like noise is a noisy
    // measurement, not a Kramers-Kronig inconsistency; drift is never
    // downgraded.
    let residual_runs_z = [
        runs_z(&signed_residuals(&impedances, &fitted, |delta| delta.re)),
        runs_z(&signed_residuals(&impedances, &fitted, |delta| delta.im)),
    ]
    .into_iter()
    .flatten()
    .reduce(f64::min);
    let noise_dominated = main_rms > config.conditional_rms
        && !suspected_drift
        && residual_runs_z.is_some_and(|z| z > STRUCTURED_RUNS_Z);
    if noise_dominated {
        warnings
            .push("Residual above the threshold but random in sign (noise-dominated)".to_string());
    }
    let status = classify_status(
        main_rms,
        low,
        high,
        approximation_limited,
        noise_dominated,
        config,
    );

    Ok(KkReport {
        status: status.to_string(),
        relative_rms: main_rms,
        high_frequency_residual: high,
        mid_frequency_residual: mid,
        low_frequency_residual: low,
        suspected_drift,
        approximation_limited,
        terms,
        relative_rms_by_terms: by_terms,
        points: points
            .iter()
            .zip(fitted.iter().zip(&residuals))
            .map(|(point, (z_fit, residual))| KkPoint {
                frequency_hz: point.frequency_hz,
                relative_residual: *residual,
                z_fit_re: z_fit.re,
                z_fit_im: z_fit.im,
            })
            .collect(),
        problematic_frequencies_hz,
        warnings,
        schoenleber_m,
        schoenleber_mu,
        robust: config.robust,
        residual_runs_z,
        noise_dominated,
        noise_floor_ohm: noise_floor(
            &impedances.iter().map(|z| z.norm()).collect::<Vec<_>>(),
            &residuals,
        ),
    })
}
