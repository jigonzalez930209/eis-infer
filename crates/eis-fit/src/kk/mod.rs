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

mod error_profile;
mod model;
mod report;

#[cfg(test)]
mod tests;

use eis_core::{Point, Spectrum};
use model::{
    band_residuals, drift_test, fit, relative_residuals, rms, runs_z, schoenleber,
    sign_change_fraction, signed_residuals,
};
use serde::{Deserialize, Serialize};

pub use crate::weighting::Weighting;
pub use error_profile::{error_profile, interpolate_log, ErrorBand, ErrorProfile, SIGMA_FLOOR};
pub use report::{BandCut, CorrectedDrift, KkConfig, KkPoint, KkReport, KkValidity};

/// Lin-KK residual below which a spectrum is exact to the ladder: no
/// instrument reaches a relative noise of 1e-5.
const NOISE_FREE_RMS: f64 = 1e-5;
/// Largest residual that can still be an approximation residual rather than
/// noise, when it keeps falling with the ladder size.
const NOISE_FREE_MAX_RMS: f64 = 6e-4;
/// A residual that falls below this fraction of the half-ladder residual is
/// still being reduced by the approximation; a noise floor would plateau
/// (expected ratio about 0.8 from the degrees of freedom alone).
const NOISE_FREE_DECAY: f64 = 0.4;
/// Fewer points give the doubled ladder enough freedom to interpolate noise.
const NOISE_FREE_MIN_POINTS: usize = 20;
/// Ranking floor (relative residual) of a spectrum without measurement
/// noise: the scale at which [`without_measurement_noise`] calls a residual
/// exact, far above what the optimiser reaches on an exact fit (<= 1e-7) and
/// far below any instrument noise (>= 1e-4). Fits below it tie on likelihood
/// and the parameter count decides.
pub const NOISE_FREE_RANKING_FLOOR: f64 = NOISE_FREE_RMS;
/// Relative RMSE at which a fit reproduces a spectrum without measurement
/// noise exactly. An in-library circuit reaches about 1e-15 on such a
/// spectrum; a library circuit approximating an out-of-library one stays
/// above 1e-6 (development data, `paper/protocols/test-3/PROTOCOL.md` §4). A
/// noise-free spectrum that no candidate reproduces exactly was not generated
/// by a library circuit.
pub const NOISE_FREE_EXACT_FIT: f64 = 1e-8;

/// The error profile ([`ErrorProfile`]) from a measurement model of `terms`
/// RC terms (`None`: the Schönleber ladder, or half the points when the scan
/// is disabled).
///
/// # Errors
///
/// Fails when the measurement model cannot be solved.
pub fn kk_error_profile(
    spectrum: &Spectrum,
    config: &KkConfig,
    terms: Option<usize>,
) -> anyhow::Result<Option<ErrorProfile>> {
    let mut points = spectrum.points.clone();
    points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    let frequencies = points.iter().map(|p| p.frequency_hz).collect::<Vec<_>>();
    let impedances = points.iter().map(Point::z).collect::<Vec<_>>();
    let n = points.len();
    let terms = match terms {
        Some(terms) => terms,
        None if config.schoenleber_max_terms > 0 => {
            schoenleber(&frequencies, &impedances, config)?.0
        }
        None => n / 2,
    }
    .clamp(1, n.max(1));
    let fitted = fit(&frequencies, &impedances, terms, config)?;
    let parameters =
        1 + terms + usize::from(config.with_inductance) + usize::from(config.with_capacitance);
    Ok(error_profile(
        &frequencies,
        &impedances,
        &fitted,
        parameters,
    ))
}

/// True when the spectrum carries no measurement noise.
///
/// A noisy spectrum's Lin-KK residual plateaus at the noise level as the
/// ladder grows; an exact one keeps falling, because only the finite ladder
/// limits it. On the development data (`paper/protocols/test-3/PROTOCOL.md`
/// §4; the synthetic validation draw, 12 measured banks and the labelled
/// synthetic banks) this rule recognised 52 of 52 exact spectra and flagged 2
/// of 599 noisy or measured ones; thresholds between 0.4 and 0.5 (decay) and
/// 6e-4 and 1e-3 (residual) gave the same result.
fn without_measurement_noise(main_rms: f64, half_rms: Option<f64>, points: usize) -> bool {
    if main_rms < NOISE_FREE_RMS {
        return true;
    }
    points >= NOISE_FREE_MIN_POINTS
        && main_rms < NOISE_FREE_MAX_RMS
        && half_rms.is_some_and(|half| main_rms < NOISE_FREE_DECAY * half)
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

/// F statistic above which the sweep-drift regressor is significant. Under
/// white noise the statistic follows F(1, ~n), and 15 is beyond its 0.1 %
/// tail; correlated noise inflates it, which [`SWEEP_DRIFT_FRACTION`] bounds.
/// Set on the development draws (`paper/protocols/test-4/`).
pub const SWEEP_DRIFT_F: f64 = 15.0;
/// Smallest relative change of the impedance over the sweep that counts as
/// drift: smaller changes are significant on very clean data but do not
/// change the fitted circuit.
pub const SWEEP_DRIFT_FRACTION: f64 = 0.025;

/// Runs-test z-score below which the residual signs are taken as structured
/// (one-sided, about the 2.5 % level).
pub const STRUCTURED_RUNS_Z: f64 = -1.96;

/// Lowest [`KkReport::effective_sample_fraction`]. Below about a fifth, the
/// small-sample correction makes every multi-arc circuit inadmissible on a
/// short spectrum. On the S3 development draw, floors from 0.15 to 0.25
/// gave the same selections.
pub const EFFECTIVE_FRACTION_FLOOR: f64 = 0.2;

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
    let noise_free = without_measurement_noise(main_rms, half_rms, points.len());
    let effective_sample_fraction = if noise_free {
        None
    } else {
        [
            sign_change_fraction(&signed_residuals(&impedances, &fitted, |delta| delta.re)),
            sign_change_fraction(&signed_residuals(&impedances, &fitted, |delta| delta.im)),
        ]
        .into_iter()
        .flatten()
        .reduce(f64::min)
        .map(|changes| {
            let rho = (std::f64::consts::PI * changes.min(0.5)).cos();
            ((1.0 - rho) / (1.0 + rho)).clamp(EFFECTIVE_FRACTION_FLOOR, 1.0)
        })
    };
    // The drift test uses a smaller ladder than the main fit: a ladder with
    // one element per point absorbs a smooth drift.
    let (drift_f_statistic, drift_fraction) = if noise_free || points.len() < 8 {
        (None, None)
    } else {
        let (f, beta) = drift_test(&frequencies, &impedances, (terms / 2).max(2), config)?;
        (Some(f), Some(beta))
    };
    let sweep_drift = drift_f_statistic.is_some_and(|f| f > SWEEP_DRIFT_F)
        && drift_fraction.is_some_and(|beta| beta.abs() >= SWEEP_DRIFT_FRACTION);
    if sweep_drift {
        warnings.push(format!(
            "The measurement changed during the sweep (about {:.1} % of |Z|, drift test F = {:.0}): the data are not stationary",
            100.0 * drift_fraction.unwrap_or(0.0).abs(),
            drift_f_statistic.unwrap_or(0.0)
        ));
    }
    if noise_free {
        warnings.push(
            "No measurement noise: the residual is at the ladder-approximation level (model-generated spectrum?)"
                .to_string(),
        );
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
        effective_sample_fraction,
        noise_dominated,
        noise_floor_ohm: noise_floor(
            &impedances.iter().map(|z| z.norm()).collect::<Vec<_>>(),
            &residuals,
        ),
        noise_free,
        drift_f_statistic,
        drift_fraction,
        sweep_drift,
        corrected_drift: None,
        full_spectrum_status: None,
        band_cut: None,
        error_profile: None,
        validity: None,
    })
}
