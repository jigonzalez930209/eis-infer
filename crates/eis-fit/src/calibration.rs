//! Robust complex-gain calibration for measured impedance spectra.
//!
//! A potentiostat measures `Z_obs(f) = g(f) Z_model(f) + noise`, where `g(f)`
//! collects the instrument gain/phase and the fixture response. This module
//! estimates a **piecewise-constant complex gain** from paired observed/model
//! points:
//!
//! ```text
//! minimise  sum_k w_k |Z_obs,k - g_segment(k) Z_model,k|^2
//!           + penalty * (number of segments - 1)
//! ```
//!
//! For a fixed segmentation the optimal gain of each segment is the weighted
//! complex least-squares estimator
//!
//! ```text
//! g = sum_k w_k Z_obs,k conj(Z_model,k) / sum_k w_k |Z_model,k|^2
//! ```
//!
//! and the segment cost is `sum w|Z_obs|^2 - |sum w Z_obs conj(Z_model)|^2 /
//! sum w|Z_model|^2`. The optimal segmentation is found exactly by dynamic
//! programming in `O(max_segments * n^2)`; the subproblem is convex for fixed
//! segments. Huber reweighting makes the estimator robust to isolated outliers
//! and gain jumps.
//!
//! The module is deliberately independent of the fitting pipeline: it takes
//! paired points and returns a calibration. A caller can use it to diagnose an
//! instrument, to pre-calibrate a spectrum, or to score a candidate under a
//! nuisance gain. It does **not** claim that a gain correction makes a wrong
//! circuit right; the fixture can be frequency-dependent and not transferable
//! between measurements.

use num_complex::Complex64;
use serde::{Deserialize, Serialize};

/// One paired observed/model point.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct CalibrationPoint {
    pub frequency_hz: f64,
    pub observed: Complex64,
    pub model: Complex64,
    /// Non-negative weight; the least-squares objective is `sum w |...|^2`.
    pub weight: f64,
}

/// A complex gain `re + i im`.
#[derive(Clone, Copy, Debug, Default, PartialEq, Serialize, Deserialize)]
pub struct ComplexGain {
    pub re: f64,
    pub im: f64,
}

impl ComplexGain {
    pub fn as_complex(self) -> Complex64 {
        Complex64::new(self.re, self.im)
    }

    pub fn magnitude(self) -> f64 {
        self.re.hypot(self.im)
    }

    pub fn phase_deg(self) -> f64 {
        self.im.atan2(self.re).to_degrees()
    }
}

impl From<Complex64> for ComplexGain {
    fn from(value: Complex64) -> Self {
        Self {
            re: value.re,
            im: value.im,
        }
    }
}

/// One constant-gain segment, in the order of the input points.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct GainSegment {
    /// First point index, inclusive.
    pub first: usize,
    /// Last point index, inclusive.
    pub last: usize,
    pub gain: ComplexGain,
}

impl GainSegment {
    pub fn len(&self) -> usize {
        self.last.saturating_sub(self.first) + 1
    }

    pub fn is_empty(&self) -> bool {
        self.last < self.first
    }
}

/// Result of a calibration.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct GainCalibration {
    pub segments: Vec<GainSegment>,
    /// Weighted residual sum of squares after the calibration.
    pub rss: f64,
    /// Weighted residual sum of squares with a single unit gain.
    pub baseline_rss: f64,
    /// Bayesian information criterion of the segmented model, with two real
    /// parameters per segment and `n` points.
    pub bic: f64,
    /// Number of Huber iterations actually run.
    pub iterations: usize,
}

impl GainCalibration {
    /// Relative reduction of the residual sum of squares.
    pub fn improvement(&self) -> f64 {
        if self.baseline_rss <= 0.0 {
            0.0
        } else {
            1.0 - self.rss / self.baseline_rss
        }
    }

    /// Gain of the segment that contains `index`, if any.
    pub fn gain_at(&self, index: usize) -> Option<ComplexGain> {
        self.segments
            .iter()
            .find(|segment| segment.first <= index && index <= segment.last)
            .map(|segment| segment.gain)
    }
}

/// Configuration of the segmented-gain estimator.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct CalibrationConfig {
    /// Maximum number of constant-gain segments. One disables segmentation.
    pub max_segments: usize,
    /// Penalty added for every additional segment. With `auto_penalty`, this
    /// is ignored and the scale-aware BIC penalty `2 sigma^2 ln(n)` is used,
    /// where `sigma^2` is the per-point residual variance of the one-segment
    /// fit. A larger explicit value favours fewer segments.
    pub segment_penalty: f64,
    /// Use the scale-aware BIC penalty. Set false and give an explicit
    /// `segment_penalty` to force or forbid a change point in a test.
    pub auto_penalty: bool,
    /// Huber threshold on the relative residual `|Z_obs - g Z_model| /
    /// |Z_model|`. `None` is plain least squares; `Some(delta)` runs IRLS.
    pub huber_delta: Option<f64>,
    /// Optional hard rejection: a point whose relative residual exceeds this
    /// value receives zero weight. This is a trimmed Huber estimator, robust
    /// to gross outliers and gain jumps that are not of interest. `None`
    /// keeps every point.
    pub reject_above: Option<f64>,
    /// Maximum Huber reweighting iterations.
    pub robust_iterations: usize,
}

impl CalibrationConfig {
    /// Recommended starting point for a diagnostic segmentation: up to four
    /// segments, scale-aware BIC penalty, Huber reweighting with hard
    /// rejection of gross outliers.
    pub fn diagnostic() -> Self {
        Self {
            max_segments: 4,
            segment_penalty: 0.0,
            auto_penalty: true,
            huber_delta: Some(0.05),
            reject_above: Some(0.50),
            robust_iterations: 4,
        }
    }
}

impl Default for CalibrationConfig {
    fn default() -> Self {
        Self {
            max_segments: 1,
            segment_penalty: 0.0,
            auto_penalty: true,
            huber_delta: None,
            reject_above: None,
            robust_iterations: 0,
        }
    }
}

/// Component-wise median of the per-point ratios `Z_obs / Z_model`.
///
/// It is a high-breakdown initialiser: an isolated gain jump or a gross
/// outlier cannot move it, unlike the least-squares estimator.
pub fn median_gain(points: &[CalibrationPoint]) -> ComplexGain {
    let mut real = Vec::new();
    let mut imaginary = Vec::new();
    for point in points {
        if point.model.norm_sqr() > f64::MIN_POSITIVE {
            let ratio = point.observed / point.model;
            real.push(ratio.re);
            imaginary.push(ratio.im);
        }
    }
    if real.is_empty() {
        return ComplexGain { re: 1.0, im: 0.0 };
    }
    real.sort_by(f64::total_cmp);
    imaginary.sort_by(f64::total_cmp);
    let middle = real.len() / 2;
    let median = |values: &[f64]| {
        if values.len() % 2 == 1 {
            values[middle]
        } else {
            0.5 * (values[middle - 1] + values[middle])
        }
    };
    ComplexGain {
        re: median(&real),
        im: median(&imaginary),
    }
}

/// Weighted complex least-squares gain for one segment.
pub fn estimate_gain(points: &[CalibrationPoint]) -> ComplexGain {
    let mut numerator = Complex64::new(0.0, 0.0);
    let mut denominator = 0.0;
    for point in points {
        let weight = point.weight.max(0.0);
        numerator += weight * point.observed * point.model.conj();
        denominator += weight * point.model.norm_sqr();
    }
    if denominator <= f64::MIN_POSITIVE {
        ComplexGain::default()
    } else {
        (numerator / denominator).into()
    }
}

/// Residual sum of squares for a fixed gain.
pub fn gain_rss(points: &[CalibrationPoint], gain: ComplexGain) -> f64 {
    let gain = gain.as_complex();
    points
        .iter()
        .map(|point| point.weight.max(0.0) * (point.observed - gain * point.model).norm_sqr())
        .sum()
}

/// Segment cost with the optimal gain, from the prefix sums.
fn segment_cost(syy: f64, szz: f64, szy: Complex64) -> f64 {
    if szz <= f64::MIN_POSITIVE {
        syy
    } else {
        (syy - szy.norm_sqr() / szz).max(0.0)
    }
}

/// Dynamic-programming segmentation for fixed weights.
#[allow(clippy::needless_range_loop)] // the DP indexes dp, start and cost together
fn segment_once(points: &[CalibrationPoint], config: &CalibrationConfig) -> GainCalibration {
    let n = points.len();
    if n == 0 {
        return GainCalibration {
            segments: Vec::new(),
            rss: 0.0,
            baseline_rss: 0.0,
            bic: 0.0,
            iterations: 0,
        };
    }
    // Prefix sums over [0, j): syy, szz, szy.
    let mut syy = vec![0.0; n + 1];
    let mut szz = vec![0.0; n + 1];
    let mut szy = vec![Complex64::new(0.0, 0.0); n + 1];
    for (index, point) in points.iter().enumerate() {
        let weight = point.weight.max(0.0);
        syy[index + 1] = syy[index] + weight * point.observed.norm_sqr();
        szz[index + 1] = szz[index] + weight * point.model.norm_sqr();
        szy[index + 1] = szy[index] + weight * point.observed * point.model.conj();
    }
    let cost = |first: usize, last: usize| {
        let y = syy[last + 1] - syy[first];
        let z = szz[last + 1] - szz[first];
        let yz = szy[last + 1] - szy[first];
        segment_cost(y, z, yz)
    };
    let max_segments = config.max_segments.max(1).min(n);
    // dp[m][j]: best cost for the first j points with m segments; j is 1..=n.
    let mut dp = vec![vec![f64::INFINITY; n + 1]; max_segments + 1];
    let mut start = vec![vec![0usize; n + 1]; max_segments + 1];
    for j in 1..=n {
        dp[1][j] = cost(0, j - 1);
        start[1][j] = 0;
    }
    for m in 2..=max_segments {
        for j in 1..=n {
            if j < m {
                continue;
            }
            let mut best = f64::INFINITY;
            let mut best_start = 0;
            for i in (m - 1)..j {
                let candidate = dp[m - 1][i] + cost(i, j - 1);
                if candidate < best {
                    best = candidate;
                    best_start = i;
                }
            }
            dp[m][j] = best;
            start[m][j] = best_start;
        }
    }
    // Choose the number of segments by penalised cost. The first segment has
    // no change-point penalty; every additional segment costs `segment_penalty`.
    let penalty = config.segment_penalty.max(0.0);
    let mut best_m = 1;
    let mut best_cost = dp[1][n];
    for m in 2..=max_segments {
        let penalised = dp[m][n] + penalty * (m - 1) as f64;
        if penalised < best_cost {
            best_cost = penalised;
            best_m = m;
        }
    }
    // Reconstruct.
    let mut segments = Vec::with_capacity(best_m);
    let mut end = n;
    for m in (1..=best_m).rev() {
        let first = start[m][end];
        let slice = &points[first..end];
        segments.push(GainSegment {
            first,
            last: end - 1,
            gain: estimate_gain(slice),
        });
        end = first;
    }
    segments.reverse();
    let rss = dp[best_m][n];
    let baseline_rss = gain_rss(points, ComplexGain { re: 1.0, im: 0.0 });
    let bic = rss.max(f64::MIN_POSITIVE).ln() * n as f64 + 2.0 * best_m as f64 * (n as f64).ln();
    GainCalibration {
        segments,
        rss,
        baseline_rss,
        bic,
        iterations: 0,
    }
}

/// Segmented complex-gain calibration with optional Huber reweighting.
pub fn calibrate(points: &[CalibrationPoint], config: &CalibrationConfig) -> GainCalibration {
    let mut effective = *config;
    if effective.auto_penalty && effective.max_segments > 1 {
        // The raw RSS is on the scale of the weights. The BIC penalty for a
        // change point must scale with the residual variance, not with 1:
        // `2 sigma^2 ln(n)`, with `sigma^2` estimated from a one-segment fit.
        let baseline = segment_once(
            points,
            &CalibrationConfig {
                max_segments: 1,
                segment_penalty: 0.0,
                auto_penalty: false,
                ..*config
            },
        );
        let n = points.len().max(1) as f64;
        let sigma2 = (baseline.rss / n).max(1e-30);
        effective.segment_penalty = 2.0 * sigma2 * n.ln();
    }
    let Some(delta) = effective.huber_delta.filter(|delta| *delta > 0.0) else {
        return segment_once(points, &effective);
    };
    // Start from the median ratio, not from the least-squares gain: a single
    // gross outlier can otherwise drag the first IRLS step away from the bulk.
    let initial = median_gain(points).as_complex();
    let mut weighted = points.to_vec();
    let mut current = {
        reweight(
            &mut weighted,
            points,
            initial,
            delta,
            effective.reject_above,
        );
        segment_once(&weighted, &effective)
    };
    current.iterations = 1;
    for iteration in 2..=effective.robust_iterations.max(1) {
        let gain = |index: usize| {
            current
                .gain_at(index)
                .unwrap_or(ComplexGain { re: 1.0, im: 0.0 })
                .as_complex()
        };
        for (index, point) in points.iter().enumerate() {
            let relative = (point.observed - gain(index) * point.model).norm()
                / point.model.norm().max(f64::MIN_POSITIVE);
            let weight = weight_for(relative, delta, effective.reject_above);
            weighted[index].weight = point.weight.max(0.0) * weight;
        }
        let next = segment_once(&weighted, &effective);
        let converged = next.segments == current.segments;
        current = next;
        current.iterations = iteration;
        if converged {
            break;
        }
    }
    current
}

/// Huber weight with optional hard rejection.
fn weight_for(relative: f64, delta: f64, reject_above: Option<f64>) -> f64 {
    if reject_above.is_some_and(|limit| relative > limit) {
        0.0
    } else if relative <= delta {
        1.0
    } else {
        (delta / relative).sqrt()
    }
}

/// Sets the Huber weights of `target` from a fixed gain.
fn reweight(
    target: &mut [CalibrationPoint],
    source: &[CalibrationPoint],
    gain: Complex64,
    delta: f64,
    reject_above: Option<f64>,
) {
    for (target, point) in target.iter_mut().zip(source) {
        let relative = (point.observed - gain * point.model).norm()
            / point.model.norm().max(f64::MIN_POSITIVE);
        target.weight = point.weight.max(0.0) * weight_for(relative, delta, reject_above);
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn point(frequency_hz: f64, observed: Complex64, model: Complex64) -> CalibrationPoint {
        CalibrationPoint {
            frequency_hz,
            observed,
            model,
            weight: 1.0,
        }
    }

    #[test]
    fn constant_gain_is_recovered_exactly() {
        let gain = Complex64::new(1.03, -0.02);
        let points = (0..10)
            .map(|index| {
                let model = Complex64::new(10.0 + index as f64, -2.0 - index as f64);
                point(index as f64, gain * model, model)
            })
            .collect::<Vec<_>>();
        let estimated = estimate_gain(&points);
        assert!((estimated.as_complex() - gain).norm() < 1e-12);
        let calibration = calibrate(&points, &CalibrationConfig::default());
        assert_eq!(calibration.segments.len(), 1);
        assert!(calibration.rss < 1e-12);
        assert!(calibration.improvement() > 0.999);
    }

    #[test]
    fn a_gain_jump_is_found_by_the_dynamic_program() {
        let first_gain = Complex64::new(1.0, 0.0);
        let second_gain = Complex64::new(1.1, 0.03);
        let points = (0..12)
            .map(|index| {
                let model = Complex64::new(100.0 + index as f64, -20.0 - index as f64);
                let gain = if index < 5 { first_gain } else { second_gain };
                point(index as f64, gain * model, model)
            })
            .collect::<Vec<_>>();
        let config = CalibrationConfig {
            max_segments: 4,
            segment_penalty: 0.0,
            auto_penalty: false,
            ..CalibrationConfig::default()
        };
        let calibration = calibrate(&points, &config);
        assert_eq!(calibration.segments.len(), 2);
        assert_eq!(calibration.segments[0].first, 0);
        assert_eq!(calibration.segments[0].last, 4);
        assert_eq!(calibration.segments[1].first, 5);
        assert!((calibration.segments[0].gain.as_complex() - first_gain).norm() < 1e-12);
        assert!((calibration.segments[1].gain.as_complex() - second_gain).norm() < 1e-12);
        assert!(calibration.rss < 1e-18);
    }

    #[test]
    fn a_large_outlier_does_not_move_the_robust_gain() {
        let gain = Complex64::new(1.02, 0.01);
        let mut points = (0..20)
            .map(|index| {
                let model = Complex64::new(50.0 + index as f64, -10.0 - index as f64);
                point(index as f64, gain * model, model)
            })
            .collect::<Vec<_>>();
        points[7].observed = Complex64::new(10_000.0, 5_000.0);
        let plain = calibrate(&points, &CalibrationConfig::default());
        let robust = calibrate(
            &points,
            &CalibrationConfig {
                max_segments: 1,
                segment_penalty: 0.0,
                auto_penalty: false,
                huber_delta: Some(0.01),
                reject_above: Some(0.50),
                robust_iterations: 8,
            },
        );
        let plain_error = (plain.segments[0].gain.as_complex() - gain).norm();
        let robust_error = (robust.segments[0].gain.as_complex() - gain).norm();
        assert!(robust_error < plain_error);
        assert!(robust_error < 1e-3);
    }

    #[test]
    fn an_empty_input_is_a_no_op() {
        let calibration = calibrate(&[], &CalibrationConfig::default());
        assert!(calibration.segments.is_empty());
        assert_eq!(calibration.rss, 0.0);
    }
}
