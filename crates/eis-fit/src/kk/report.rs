//! Configuration and report types of the Lin-KK validation.

use super::*;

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
    /// Share of the observations an information criterion should count as
    /// independent, `n_eff / n = (1 - rho) / (1 + rho)` for the lag-1
    /// correlation `rho` of the residuals (AR(1) errors), floored at
    /// [`EFFECTIVE_FRACTION_FLOOR`]. `rho` comes from the signs: for
    /// Gaussian AR(1) errors consecutive signs differ with probability
    /// `arccos(rho) / pi`, so `rho = cos(pi p)` for the observed share `p` of
    /// sign changes (the smaller of the real and imaginary series). The
    /// estimate needs no error model and ignores outliers. `None` on a
    /// noise-free spectrum or below eight points; one when the residuals do
    /// not change sign less often than independent noise.
    #[serde(default)]
    pub effective_sample_fraction: Option<f64>,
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
    /// The spectrum carries no measurement noise: the Lin-KK residual is at
    /// the level of the ladder approximation, not of a noise floor (see
    /// [`without_measurement_noise`]). Such a spectrum is model-generated
    /// (a simulation or a published fit), and an information criterion that
    /// assumes a noise model cannot rank circuits on it.
    #[serde(default)]
    pub noise_free: bool,
    /// F statistic of the sweep-drift regressor (see [`SWEEP_DRIFT_F`]):
    /// how much better a spectrum that changes linearly during the sweep
    /// explains the data than the Kramers–Kronig measurement model alone.
    #[serde(default)]
    pub drift_f_statistic: Option<f64>,
    /// Relative change of the impedance over the sweep that the drift test
    /// fits (signed; the sign depends on the sweep direction).
    #[serde(default)]
    pub drift_fraction: Option<f64>,
    /// The measurement changed during the sweep: the drift regressor is
    /// significant (`F > SWEEP_DRIFT_F`) and the change is at least
    /// [`SWEEP_DRIFT_FRACTION`], and dividing the measurement by the fitted
    /// linear drift does not remove it. The data are not stationary; the
    /// report marks them invalid but still states the best circuit.
    #[serde(default)]
    pub sweep_drift: bool,
    /// The drift that was removed when this report describes the measurement
    /// corrected for a linear drift over the sweep (`None`: no correction).
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub corrected_drift: Option<CorrectedDrift>,
    /// Status of the full spectrum when this report describes its
    /// Kramers–Kronig-consistent band (`None`: the report is the full one).
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub full_spectrum_status: Option<String>,
    /// The edge cut that produced the consistent band.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub band_cut: Option<BandCut>,
    /// The residuals decomposed into stochastic error and structured
    /// deviation, globally and per band (`kk_error_profile`); set by the
    /// pipeline on a spectrum that carries measurement noise.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub error_profile: Option<ErrorProfile>,
    /// Graded validity of the measurement ([`KkValidity::grade`]); set by
    /// the pipeline, which knows the declared instrument accuracy.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub validity: Option<KkValidity>,
}

/// How far the measurement can be trusted, from the Lin-KK verdict, the
/// serial correlation of its residuals and the structured part of its error
/// profile against the declared instrument accuracy.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum KkValidity {
    /// Kramers–Kronig inconsistent (`fail`) or changed during the sweep.
    Inconsistent,
    /// Model-generated: the residual is at the ladder-approximation level.
    NoiseFree,
    /// The residuals look like independent noise.
    Independent,
    /// The residuals are serially correlated, but their structured part is
    /// below the declared instrument accuracy in every band: a systematic
    /// error the instrument does not vouch against, not a property of the
    /// cell that a circuit ranking could resolve.
    SubInstrumentBias,
    /// Serially correlated residuals with structure above the declared
    /// accuracy (or no accuracy declared).
    Correlated,
}

impl KkValidity {
    /// Grades a report; `accuracy` is the declared relative accuracy of the
    /// instrument (0: none declared).
    pub fn grade(report: &KkReport, accuracy: f64) -> Self {
        if report.status == "fail" || report.sweep_drift {
            return Self::Inconsistent;
        }
        if report.noise_free {
            return Self::NoiseFree;
        }
        if report
            .residual_runs_z
            .is_none_or(|z| z >= STRUCTURED_RUNS_Z)
        {
            return Self::Independent;
        }
        let below_accuracy = accuracy > 0.0
            && report.error_profile.as_ref().is_some_and(|profile| {
                [
                    profile.structured,
                    profile.high.structured,
                    profile.mid.structured,
                    profile.low.structured,
                ]
                .into_iter()
                .all(|structured| structured <= accuracy)
            });
        if below_accuracy {
            Self::SubInstrumentBias
        } else {
            Self::Correlated
        }
    }
}

/// A linear drift over the sweep removed from the measurement: each point was
/// divided by `1 + fraction · t`, `t` running from 0 to 1 over the points in
/// increasing frequency, as the drift test fits it.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct CorrectedDrift {
    /// Relative change of the impedance over the sweep before the correction.
    pub fraction: f64,
    /// F statistic of the drift regressor before the correction.
    pub f_statistic: f64,
}

/// Points removed from one edge to reach a Kramers–Kronig-consistent band.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct BandCut {
    /// `low` or `high`.
    pub edge: String,
    pub removed_points: usize,
    /// Frequency of the innermost removed point.
    pub cut_frequency_hz: f64,
}
