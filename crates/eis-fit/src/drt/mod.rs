//! Distribution of relaxation times (DRT) as auxiliary evidence.
//!
//! The DRT assumes a causal, capacitive response
//!
//! ```text
//! Z(ω) = R0 + jωL + ∫ γ(ln τ) / (1 + jωτ) d ln τ
//! ```
//!
//! discretized on a logarithmic grid of time constants. Because the problem
//! is ill-posed, it is solved with Tikhonov regularization on the second
//! differences of `γ` for a grid of regularization strengths; the reported
//! solution is the L-curve corner. Peaks are only trusted when they persist
//! across the regularization grid.
//!
//! A DRT peak is not a single physical process: it is evidence of a
//! relaxation scale that must be confirmed by fitting and identifiability
//! analysis.

mod blocks;
mod rbf;
mod solver;

#[cfg(test)]
mod tests;
#[cfg(test)]
mod tests_grid;

use crate::weighting::Weighting;
pub use blocks::{decompose, DrtBlock, DEFAULT_MIN_SHARE};
use eis_core::Spectrum;
use serde::{Deserialize, Serialize};
use solver::{build_tau_grid, find_peaks, regularization_grid, select_lambda, solve_grid};

/// DRT solver family.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, Serialize, Deserialize)]
pub enum DrtMethod {
    /// Tikhonov-regularized grid solver (the historical TR-NNLS path).
    #[default]
    TrNnls,
    /// Tikhonov-regularized Gaussian radial-basis representation in log τ.
    TrRbf,
}

/// DRT configuration.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct DrtConfig {
    /// Solver family.
    #[serde(default)]
    pub method: DrtMethod,
    /// Grid density in points per decade of relaxation time.
    pub terms_per_decade: usize,
    /// Hard cap on the number of grid terms.
    pub max_terms: usize,
    /// Fit a series inductance `jωL` together with the distribution.
    pub include_inductance: bool,
    /// Residual weighting of the linear system.
    pub weighting: Weighting,
    /// Minimum peak height relative to the largest `γ`.
    pub peak_threshold: f64,
    /// Minimum persistence across the regularization grid for a peak to be
    /// reported.
    pub min_persistence: f64,
    /// Widening of the time-constant grid beyond the measured band, in
    /// decades (0 = the grid stops at the band's edges).
    ///
    /// The grid of a measured band cannot represent a relaxation faster
    /// than the fastest measured frequency or slower than the slowest one:
    /// the solution then piles its mass up on the boundary cell, which reads
    /// as a distribution with no resolved structure.
    pub tau_extension_decades: f64,
    /// Explicit regularization grid; `None` uses a default logarithmic grid.
    pub regularization_grid: Option<Vec<f64>>,
    /// RBF centers per decade of relaxation time (TR-RBF only).
    #[serde(default = "default_rbf_centers_per_decade")]
    pub rbf_centers_per_decade: usize,
    /// Gaussian RBF width in decades of τ (TR-RBF only).
    #[serde(default = "default_rbf_width_decades")]
    pub rbf_width_decades: f64,
}

fn default_rbf_centers_per_decade() -> usize {
    5
}

fn default_rbf_width_decades() -> f64 {
    0.2
}

impl Default for DrtConfig {
    fn default() -> Self {
        Self {
            method: DrtMethod::default(),
            terms_per_decade: 10,
            max_terms: 200,
            include_inductance: true,
            weighting: Weighting::Modulus,
            peak_threshold: 0.05,
            min_persistence: 0.8,
            tau_extension_decades: 0.0,
            regularization_grid: None,
            rbf_centers_per_decade: default_rbf_centers_per_decade(),
            rbf_width_decades: default_rbf_width_decades(),
        }
    }
}

/// A persistent peak of the distribution.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct DrtPeak {
    /// Relaxation time of the peak (s).
    pub tau_s: f64,
    /// Characteristic frequency `1 / (2πτ)` (Hz).
    pub frequency_hz: f64,
    /// Peak density `γ` (Ω).
    pub amplitude: f64,
    /// Full width at half maximum in decades of `τ`.
    pub width_decades: f64,
    /// Fraction of the regularization grid where a peak appears nearby.
    pub persistence: f64,
    /// Standard deviation of the amplitude across the regularization grid
    /// (regularization uncertainty, not a statistical confidence interval).
    pub amplitude_std: f64,
}

/// A peak of the distribution that the persistence criterion rejected.
///
/// The record keeps the discarded peaks visible: a spectrum whose only peak
/// is broad (the arcs of a real cell overlap) is reported as "no peaks"
/// otherwise, and every downstream step — the arc count, the parameter
/// seeds — then works on an empty distribution.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct DiscardedPeak {
    /// Relaxation time of the peak (s).
    pub tau_s: f64,
    /// Characteristic frequency `1 / (2πτ)` (Hz).
    pub frequency_hz: f64,
    /// Peak density `γ` (Ω).
    pub amplitude: f64,
    /// Fraction of the regularization grid where a peak appears nearby.
    pub persistence: f64,
    /// Standard deviation of the amplitude across the regularization grid.
    pub amplitude_std: f64,
}

/// The share of the distribution's mass above which the report warns that
/// the mass piles up at the edge of the time-constant grid.
///
/// The grid of a measured band cannot represent a relaxation outside it:
/// the solution then piles its mass up on the boundary cell, which reads as
/// a distribution with no resolved structure. On the `batterydev500` bank
/// the blind spectra carry 66 % of their mass at the boundary and the
/// resolved ones 1.8 %. The threshold is
/// measured: at 0.5 the warning fires on 98.8 % of the blind spectra and
/// on 26.3 % of the resolved ones.
pub const BOUNDARY_MASS_WARN: f64 = 0.5;

/// Full DRT result.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct DrtReport {
    /// Solver family that produced this report.
    #[serde(default)]
    pub method: DrtMethod,
    /// Relaxation time axis (s), logarithmic and ascending.
    pub tau_s: Vec<f64>,
    /// Density `γ(ln τ)` in Ω per natural log unit.
    pub gamma: Vec<f64>,
    /// Regularization strength selected at the L-curve corner.
    pub regularization: f64,
    /// Evaluated regularization grid.
    pub regularization_grid: Vec<f64>,
    /// Relative RMS residual of the selected solution.
    pub residual_rms: f64,
    /// Polarization resistance `∫ γ d ln τ` (Ω).
    pub polarization_resistance_ohm: f64,
    /// Series resistance fitted together with the distribution (Ω).
    pub series_resistance_ohm: f64,
    /// Series inductance fitted together with the distribution (H).
    pub inductance_h: f64,
    /// True when the measured spectrum has inductive points (`Z'' > 0`).
    pub inductive: bool,
    pub peaks: Vec<DrtPeak>,
    /// The peaks the persistence criterion rejected, with their persistence.
    #[serde(default)]
    pub discarded_peaks: Vec<DiscardedPeak>,
    pub warnings: Vec<String>,
}

impl DrtReport {
    /// The peaks whose time constant lies inside the measured band.
    ///
    /// A grid that extends beyond the band lets the distribution describe a
    /// relaxation the measurement cannot see — the low-frequency tail, which
    /// has no cell of its own inside the band and would otherwise pile its
    /// mass up on the boundary cell. Such a peak
    /// is **not** an arc of the measured circuit: the engine must read the
    /// in-band peaks only.
    ///
    /// # Arguments
    ///
    /// - `tau_min`: the fastest measured time constant (s).
    /// - `tau_max`: the slowest measured time constant (s).
    pub fn in_band_peaks(&self, tau_min: f64, tau_max: f64) -> Vec<&DrtPeak> {
        self.peaks
            .iter()
            .filter(|peak| peak.tau_s >= tau_min && peak.tau_s <= tau_max)
            .collect()
    }
}

/// Computes the DRT of a spectrum.
///
/// # Errors
///
/// Fails if the configuration is invalid or the regularized linear systems
/// cannot be solved.
pub fn drt(spectrum: &Spectrum, config: &DrtConfig) -> anyhow::Result<DrtReport> {
    anyhow::ensure!(
        config.terms_per_decade > 0,
        "terms_per_decade must be greater than zero"
    );
    anyhow::ensure!(config.max_terms >= 2, "max_terms must be at least 2");
    anyhow::ensure!(
        config.peak_threshold >= 0.0 && config.peak_threshold < 1.0,
        "peak_threshold must be in [0, 1)"
    );
    anyhow::ensure!(
        config.tau_extension_decades.is_finite() && config.tau_extension_decades >= 0.0,
        "tau_extension_decades must be a non-negative finite number"
    );
    anyhow::ensure!(
        config.rbf_centers_per_decade > 0,
        "rbf_centers_per_decade must be greater than zero"
    );
    anyhow::ensure!(
        config.rbf_width_decades.is_finite() && config.rbf_width_decades > 0.0,
        "rbf_width_decades must be a positive finite number"
    );
    let mut points = spectrum.points.clone();
    points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    let frequencies = points
        .iter()
        .map(|point| point.frequency_hz)
        .collect::<Vec<_>>();
    let impedances = points.iter().map(|p| p.z()).collect::<Vec<_>>();

    let taus = build_tau_grid(
        &frequencies,
        config.terms_per_decade,
        config.max_terms,
        config.tau_extension_decades,
    );
    let lambdas = config
        .regularization_grid
        .clone()
        .unwrap_or_else(regularization_grid);
    // External configuration: an empty or non-positive grid is a caller
    // error, not a solvable problem (it used to index an empty solution list).
    anyhow::ensure!(
        !lambdas.is_empty(),
        "regularization_grid must contain at least one value"
    );
    anyhow::ensure!(
        lambdas
            .iter()
            .all(|lambda| lambda.is_finite() && *lambda > 0.0),
        "regularization_grid values must be positive and finite"
    );
    let solutions = solve_grid(&frequencies, &impedances, &taus, config, &lambdas)?;
    let selected = select_lambda(&solutions);
    let chosen = &solutions[selected];

    let spacing = (taus[1] / taus[0]).ln();
    let gamma = chosen
        .coefficients
        .iter()
        .map(|c| c / spacing)
        .collect::<Vec<_>>();
    let polarization_resistance_ohm = chosen.coefficients.iter().sum::<f64>();

    let raw_peaks = find_peaks(&taus, &gamma, config.peak_threshold);
    let mut peaks = Vec::new();
    let mut discarded_peaks = Vec::new();
    for raw in &raw_peaks {
        let (persistence, amplitude_std) = peak_stability(raw, &taus, &solutions, spacing);
        if persistence < config.min_persistence {
            discarded_peaks.push(DiscardedPeak {
                tau_s: raw.tau_s,
                frequency_hz: 1.0 / (std::f64::consts::TAU * raw.tau_s),
                amplitude: raw.amplitude,
                persistence,
                amplitude_std,
            });
            continue;
        }
        peaks.push(DrtPeak {
            tau_s: raw.tau_s,
            frequency_hz: 1.0 / (std::f64::consts::TAU * raw.tau_s),
            amplitude: raw.amplitude,
            width_decades: raw.width_decades,
            persistence,
            amplitude_std,
        });
    }

    let inductive = points.iter().any(|point| point.z_im > 0.0);
    let mut warnings = Vec::new();
    if inductive {
        warnings.push("Inductive region detected in the data".to_string());
    }
    if chosen.residual_rms > 0.05 {
        warnings.push("Poor DRT fit; the spectrum may be inconsistent".to_string());
    }
    let boundary_share = boundary_mass_share(&gamma, &taus);
    if boundary_share > BOUNDARY_MASS_WARN {
        warnings.push(format!(
            "The distribution piles up at the edge of the time-constant grid ({:.0} % of its mass): the measured band cannot resolve the relaxation that sits there",
            100.0 * boundary_share
        ));
    }
    let max_gamma = gamma.iter().copied().fold(0.0, f64::max);
    if gamma.iter().any(|g| *g < -0.05 * max_gamma.max(1e-30)) {
        warnings.push("Negative DRT regions (non-causal or inductive data)".to_string());
    }
    if peaks
        .iter()
        .any(|peak| peak.tau_s <= taus[1] || peak.tau_s >= taus[taus.len() - 2])
    {
        warnings.push("A DRT peak lies at the edge of the time-constant grid".to_string());
    }
    if peaks.is_empty() {
        warnings.push("No significant DRT peaks found".to_string());
    }
    if !discarded_peaks.is_empty() {
        warnings.push(format!(
            "Discarded {} non-persistent DRT peaks (persistence < {})",
            discarded_peaks.len(),
            config.min_persistence
        ));
    }

    Ok(DrtReport {
        method: config.method,
        tau_s: taus,
        gamma,
        regularization: chosen.lambda,
        regularization_grid: lambdas,
        residual_rms: chosen.residual_rms,
        polarization_resistance_ohm,
        series_resistance_ohm: chosen.series_resistance,
        inductance_h: chosen.inductance,
        inductive,
        peaks,
        discarded_peaks,
        warnings,
    })
}

/// Persistence and amplitude spread of a peak across the regularization grid.
///
/// A solution *contains* the peak when it has a local maximum within
/// `tolerance` decades of the reference position — or when it still carries
/// the same **density** at the reference time constant. The second test
/// matters for the broad peaks of a real cell: the arcs overlap, the peak
/// flattens and shifts with the regularization, and a criterion that only
/// matches positions empties the distribution of a third of the corpus
///.
fn peak_stability(
    peak: &solver::RawPeak,
    taus: &[f64],
    solutions: &[solver::GridSolution],
    spacing: f64,
) -> (f64, f64) {
    let tolerance = (0.5 * peak.width_decades).max(0.3);
    let mut amplitudes = Vec::new();
    for solution in solutions {
        let gamma = solution
            .coefficients
            .iter()
            .map(|c| c / spacing)
            .collect::<Vec<_>>();
        let nearby = find_peaks(taus, &gamma, 0.0)
            .into_iter()
            .filter(|candidate| (candidate.tau_s.log10() - peak.tau_s.log10()).abs() <= tolerance)
            .map(|candidate| candidate.amplitude)
            .fold(f64::NEG_INFINITY, f64::max);
        if nearby.is_finite() {
            amplitudes.push(nearby);
            continue;
        }
        // The peak moved or broadened with the regularization: it is still
        // present when the solution carries the relaxation there.
        let density = density_at(taus, &gamma, peak.tau_s);
        let maximum = gamma.iter().copied().fold(f64::NEG_INFINITY, f64::max);
        if density >= 0.5 * maximum {
            amplitudes.push(density);
        }
    }
    let persistence = amplitudes.len() as f64 / solutions.len().max(1) as f64;
    let mean = amplitudes.iter().sum::<f64>() / amplitudes.len().max(1) as f64;
    let variance =
        amplitudes.iter().map(|a| (a - mean).powi(2)).sum::<f64>() / amplitudes.len().max(1) as f64;
    (persistence, variance.sqrt())
}

/// The share of the distribution's mass carried by the two ends of the grid.
///
/// The cells of the first and of the last tenth of the band are the
/// boundary: a relaxation faster than the fastest measured frequency or
/// slower than the slowest one has no cell of its own, so the solution
/// piles its mass up there.
fn boundary_mass_share(gamma: &[f64], taus: &[f64]) -> f64 {
    let n = gamma.len().min(taus.len());
    if n < 3 {
        return 0.0;
    }
    let positive: Vec<f64> = gamma.iter().take(n).map(|g| g.max(0.0)).collect();
    let mass: Vec<f64> = (0..n)
        .map(|k| {
            let width = if k + 1 < n {
                (taus[k + 1] / taus[k]).ln()
            } else {
                (taus[k] / taus[k - 1]).ln()
            };
            positive[k] * width
        })
        .collect();
    let total: f64 = mass.iter().sum();
    if total <= 0.0 {
        return 0.0;
    }
    let edge = (n / 10).max(1);
    let boundary: f64 =
        mass[..edge].iter().sum::<f64>() + mass[n.saturating_sub(edge)..].iter().sum::<f64>();
    boundary / total
}

/// The density `γ` at a given time constant, interpolated in `log10 τ`.
fn density_at(taus: &[f64], gamma: &[f64], tau_s: f64) -> f64 {
    if taus.len() < 2 {
        return gamma.first().copied().unwrap_or(0.0);
    }
    let target = tau_s.log10();
    if target <= taus[0].log10() {
        return gamma[0];
    }
    for index in 1..taus.len() {
        let (x0, x1) = (taus[index - 1].log10(), taus[index].log10());
        if target <= x1 {
            let span = x1 - x0;
            let weight = if span > 0.0 {
                (target - x0) / span
            } else {
                0.0
            };
            return gamma[index - 1] + weight * (gamma[index] - gamma[index - 1]);
        }
    }
    gamma[gamma.len() - 1]
}
