//! The error profile of a spectrum, decomposed from the Lin-KK residuals.
//!
//! The Lin-KK residual mixes two things that the rest of the pipeline must
//! treat differently: the **stochastic** error of each point (the noise a
//! likelihood should weigh) and a **structured** deviation that changes
//! slowly with frequency (drift, a non-stationary low band, an artefact the
//! ladder cannot represent). A single RMS used as the noise level conflates
//! them: a correlated bias would enter the likelihood as white noise.
//!
//! The stochastic part is estimated from the **first differences** of the
//! signed residuals, `(e_{i+1} - e_i) / sqrt(2)`, robustly (median absolute
//! value × 1.4826): a deviation that is smooth on the frequency grid cancels
//! in the difference, independent noise does not (the von Neumann / Rice
//! estimator). It is computed globally, per band (the thirds of the
//! log-frequency span, as [`super::KkReport`] reports the residual) and per
//! point over a sliding window. The structured part of a band is the excess
//! of its residual RMS over the stochastic part,
//! `sqrt(max(rms² − σ_stoch², 0))`.
//!
//! All quantities are **per scalar component** (the real or the imaginary
//! part) and relative to `|Z|`: a spectrum with independent errors of
//! standard deviation `σ |Z|` on each part has `σ_stoch = σ`. (The
//! `relative_rms` of [`super::KkReport`] is the complex modulus, `√2` times
//! larger for the same noise.)
//!
//! The measurement model removes some noise with its own parameters; the
//! residuals of a ladder with `p` coefficients fitted to `2n` observations
//! are shrunk by about `sqrt((2n − p) / 2n)`. The estimates are corrected by
//! the inverse factor.
//!
//! The instrument's accuracy is not estimated here: a systematic error that
//! is causal and stationary satisfies Kramers–Kronig and is absorbed by the
//! ladder. It must be declared.

use num_complex::Complex64;
use serde::{Deserialize, Serialize};

/// Points on each side of a point in the window of its local estimate.
const WINDOW_HALF_WIDTH: usize = 4;
/// Normal consistency constant of the median absolute value.
const MAD_NORMAL: f64 = 1.482_602_218_505_602;
/// Smallest stochastic error reported (relative): below it a spectrum is
/// exact to the ladder, not measured.
pub const SIGMA_FLOOR: f64 = 1e-6;

/// The error of one frequency band.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ErrorBand {
    /// Stochastic error (per component, fraction of `|Z|`).
    pub stochastic: f64,
    /// Structured deviation beyond the stochastic error.
    pub structured: f64,
    /// RMS of the signed residuals of the band (per component, corrected for
    /// the ladder's degrees of freedom).
    pub rms: f64,
}

/// The decomposed error profile of a spectrum.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ErrorProfile {
    /// Coefficients of the measurement model the residuals come from.
    pub model_parameters: usize,
    /// Global stochastic error.
    pub stochastic: f64,
    /// Global structured deviation.
    pub structured: f64,
    pub high: ErrorBand,
    pub mid: ErrorBand,
    pub low: ErrorBand,
    /// Local stochastic error at each frequency (ascending frequency):
    /// `(frequency_hz, sigma)`.
    pub points: Vec<(f64, f64)>,
}

impl ErrorProfile {
    /// The local stochastic error at `frequency_hz`, interpolated linearly in
    /// log-frequency and held constant outside the measured window.
    pub fn sigma_at(&self, frequency_hz: f64) -> f64 {
        interpolate_log(&self.points, frequency_hz).unwrap_or(self.stochastic)
    }
}

/// The value of an ascending `(frequency_hz, value)` table at
/// `frequency_hz`, interpolated linearly in log-frequency and held constant
/// outside it (`None` for an empty table).
pub fn interpolate_log(table: &[(f64, f64)], frequency_hz: f64) -> Option<f64> {
    let first = table.first()?;
    if frequency_hz <= first.0 {
        return Some(first.1);
    }
    for pair in table.windows(2) {
        let ((f0, s0), (f1, s1)) = (pair[0], pair[1]);
        if frequency_hz <= f1 {
            let span = (f1 / f0).ln();
            if span <= 0.0 {
                return Some(s1);
            }
            let t = (frequency_hz / f0).ln() / span;
            return Some(s0 + t * (s1 - s0));
        }
    }
    table.last().map(|point| point.1)
}

/// Robust scale of the first differences of two component series over
/// `range` (indices of points; the differences between consecutive points
/// inside it).
fn difference_scale(re: &[f64], im: &[f64], range: std::ops::Range<usize>) -> Option<f64> {
    let mut magnitudes = Vec::with_capacity(2 * range.len());
    for series in [re, im] {
        let slice = &series[range.clone()];
        magnitudes.extend(slice.windows(2).map(|pair| (pair[1] - pair[0]).abs()));
    }
    if magnitudes.len() < 4 {
        return None;
    }
    magnitudes.sort_by(f64::total_cmp);
    let middle = magnitudes.len() / 2;
    let median = if magnitudes.len() % 2 == 0 {
        0.5 * (magnitudes[middle - 1] + magnitudes[middle])
    } else {
        magnitudes[middle]
    };
    Some(MAD_NORMAL * median / std::f64::consts::SQRT_2)
}

/// RMS of the two component series over `range`.
fn component_rms(re: &[f64], im: &[f64], range: std::ops::Range<usize>) -> f64 {
    let count = 2 * range.len();
    if count == 0 {
        return 0.0;
    }
    let sum = re[range.clone()]
        .iter()
        .chain(&im[range])
        .map(|value| value * value)
        .sum::<f64>();
    (sum / count as f64).sqrt()
}

/// The error profile of a spectrum from the measurement model's fit.
///
/// `frequencies` ascend; `fitted` is the measurement model at the same
/// frequencies and `model_parameters` its number of coefficients.
pub fn error_profile(
    frequencies: &[f64],
    impedances: &[Complex64],
    fitted: &[Complex64],
    model_parameters: usize,
) -> Option<ErrorProfile> {
    let n = frequencies.len();
    if n < 8 || impedances.len() != n || fitted.len() != n {
        return None;
    }
    let observations = 2 * n;
    let free = observations.saturating_sub(model_parameters).max(1);
    let correction = (observations as f64 / free as f64).sqrt();
    let (re, im): (Vec<f64>, Vec<f64>) = impedances
        .iter()
        .zip(fitted)
        .map(|(z, fit)| {
            let delta = (z - fit) / z.norm().max(1e-300);
            (delta.re, delta.im)
        })
        .unzip();
    let floor = |value: f64| (value * correction).max(SIGMA_FLOOR);
    let stochastic = floor(difference_scale(&re, &im, 0..n)?);
    let rms_all = component_rms(&re, &im, 0..n) * correction;
    // The band thirds of the log-frequency span, as `band_residuals`.
    let lo = frequencies[0].log10();
    let span = frequencies[n - 1].log10() - lo;
    let band_of = |frequency: f64| {
        if span <= 0.0 {
            1
        } else {
            (((frequency.log10() - lo) / span * 3.0) as usize).min(2)
        }
    };
    let band = |index: usize| {
        let start = frequencies
            .iter()
            .position(|&f| band_of(f) == index)
            .unwrap_or(0);
        let end = frequencies
            .iter()
            .rposition(|&f| band_of(f) == index)
            .map_or(start, |last| last + 1);
        let stochastic_band = difference_scale(&re, &im, start..end).map_or(stochastic, floor);
        let rms = component_rms(&re, &im, start..end) * correction;
        ErrorBand {
            stochastic: stochastic_band,
            structured: (rms * rms - stochastic_band * stochastic_band)
                .max(0.0)
                .sqrt(),
            rms,
        }
    };
    let points = (0..n)
        .map(|index| {
            let start = index.saturating_sub(WINDOW_HALF_WIDTH);
            let end = (index + WINDOW_HALF_WIDTH + 1).min(n);
            let sigma = difference_scale(&re, &im, start..end).map_or(stochastic, floor);
            (frequencies[index], sigma)
        })
        .collect();
    Some(ErrorProfile {
        model_parameters,
        stochastic,
        structured: (rms_all * rms_all - stochastic * stochastic)
            .max(0.0)
            .sqrt(),
        low: band(0),
        mid: band(1),
        high: band(2),
        points,
    })
}

#[cfg(test)]
mod tests {
    use super::*;
    use rand::{Rng, SeedableRng};
    use rand_chacha::ChaCha8Rng;

    /// Standard normal draw (Box–Muller).
    fn normal(rng: &mut ChaCha8Rng) -> f64 {
        let u: f64 = rng.gen_range(f64::MIN_POSITIVE..1.0);
        let v: f64 = rng.gen_range(0.0..1.0);
        (-2.0 * u.ln()).sqrt() * (std::f64::consts::TAU * v).cos()
    }

    fn grid(n: usize) -> Vec<f64> {
        (0..n)
            .map(|k| 10f64.powf(-2.0 + 7.0 * k as f64 / (n - 1) as f64))
            .collect()
    }

    /// A smooth "model" and data with independent errors of `sigma(f) |Z|`
    /// per component plus a smooth relative bias `bias(f)`.
    fn data(
        sigma: impl Fn(f64) -> f64,
        bias: impl Fn(f64) -> f64,
        seed: u64,
    ) -> (Vec<f64>, Vec<Complex64>, Vec<Complex64>) {
        let mut rng = ChaCha8Rng::seed_from_u64(seed);
        let frequencies = grid(200);
        let fitted = frequencies
            .iter()
            .map(|&f| {
                let w = std::f64::consts::TAU * f;
                Complex64::new(10.0, 0.0) + 100.0 / (1.0 + Complex64::new(0.0, w * 1e-3))
            })
            .collect::<Vec<_>>();
        let measured = frequencies
            .iter()
            .zip(&fitted)
            .map(|(&f, z)| {
                let s = sigma(f) * z.norm();
                let b = bias(f) * z.norm();
                z + Complex64::new(b + s * normal(&mut rng), b + s * normal(&mut rng))
            })
            .collect::<Vec<_>>();
        (frequencies, measured, fitted)
    }

    #[test]
    fn stochastic_error_is_recovered() {
        let (f, z, fit) = data(|_| 0.005, |_| 0.0, 1);
        let profile = error_profile(&f, &z, &fit, 0).unwrap();
        assert!(
            (profile.stochastic / 0.005 - 1.0).abs() < 0.15,
            "{profile:?}"
        );
        assert!(profile.structured < 0.5 * profile.stochastic, "{profile:?}");
    }

    #[test]
    fn smooth_bias_is_structured_not_stochastic() {
        let (f, z, fit) = data(|_| 0.001, |f| 0.01 * (f.log10() / 2.0).sin(), 2);
        let profile = error_profile(&f, &z, &fit, 0).unwrap();
        assert!(
            (profile.stochastic / 0.001 - 1.0).abs() < 0.2,
            "{profile:?}"
        );
        assert!(profile.structured > 3.0 * profile.stochastic, "{profile:?}");
    }

    #[test]
    fn band_dependence_is_resolved() {
        // Noisy high band, quiet low band.
        let (f, z, fit) = data(|f| if f > 1e3 { 0.01 } else { 0.001 }, |_| 0.0, 3);
        let profile = error_profile(&f, &z, &fit, 0).unwrap();
        assert!(
            profile.high.stochastic > 5.0 * profile.low.stochastic,
            "{profile:?}"
        );
        assert!(profile.sigma_at(1e4) > 5.0 * profile.sigma_at(1e-1));
    }

    #[test]
    fn interpolation_is_log_linear_and_clamped() {
        let table = [(1.0, 1.0), (100.0, 3.0)];
        assert_eq!(interpolate_log(&table, 0.1), Some(1.0));
        assert!((interpolate_log(&table, 10.0).unwrap() - 2.0).abs() < 1e-12);
        assert_eq!(interpolate_log(&table, 1e4), Some(3.0));
        assert_eq!(interpolate_log(&[], 1.0), None);
    }
}
