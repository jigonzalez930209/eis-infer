//! Reference-standard fixture calibration.
//!
//! A two-terminal measurement is modelled as a series lead inductance `L`, a
//! shunt stray capacitance `C` and a complex instrument gain `g`:
//!
//! ```text
//! Z_obs(f) = g · (Z_true(f) + jωL) / (1 + jωC (Z_true(f) + jωL)) .
//! ```
//!
//! A precision resistor measured in the same session has a known, essentially
//! frequency-independent `Z_true = R`; fitting the model to one or more
//! standards identifies `g`, `L` and `C` because the standard's frequency
//! dependence is known. The inverse
//!
//! ```text
//! Z_true(f) = 1 / (1 / (Z_obs(f) / g) − jωC) − jωL
//! ```
//!
//! then de-embeds a sample measured with the same fixture. This is the
//! identifiable calibration route; a single unknown sample cannot identify the
//! same parameters (see `docs/ROBUST_ENGINE.md` §4).

use crate::calibration::ComplexGain;
use crate::linalg::lstsq_qr;
use num_complex::Complex64;
use serde::{Deserialize, Serialize};

/// One point of a reference standard with a known resistance. The residual
/// of the fit is already relative to `|observed|`, so a weight of 1 gives
/// every standard the same say whatever its magnitude.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct FixturePoint {
    pub frequency_hz: f64,
    pub observed: Complex64,
    /// Known resistance of the standard at this point.
    pub resistance_ohm: f64,
    /// Non-negative weight in the least-squares objective.
    pub weight: f64,
}

/// Fitted fixture model.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct FixtureModel {
    pub gain: ComplexGain,
    pub inductance_h: f64,
    pub capacitance_f: f64,
    /// Weighted residual sum of squares at the optimum.
    pub rss: f64,
    pub iterations: usize,
}

impl FixtureModel {
    /// Response of a resistor `R` at angular frequency `w` through the fixture.
    pub fn response(&self, resistance_ohm: f64, frequency_hz: f64) -> Complex64 {
        let w = 2.0 * std::f64::consts::PI * frequency_hz;
        let z = Complex64::new(resistance_ohm, w * self.inductance_h);
        self.gain.as_complex() * z / (1.0 + Complex64::new(0.0, w * self.capacitance_f) * z)
    }

    /// Removes the fixture from an observed impedance.
    pub fn deembed(&self, observed: Complex64, frequency_hz: f64) -> Complex64 {
        let w = 2.0 * std::f64::consts::PI * frequency_hz;
        let gain = self.gain.as_complex();
        if gain.norm_sqr() <= f64::MIN_POSITIVE {
            return observed;
        }
        let scaled = observed / gain;
        let admittance = 1.0 / scaled;
        let shifted = admittance - Complex64::new(0.0, w * self.capacitance_f);
        if shifted.norm_sqr() <= f64::MIN_POSITIVE {
            return observed;
        }
        1.0 / shifted - Complex64::new(0.0, w * self.inductance_h)
    }

    /// Relative deviation `|Z_deembedded − R| / R` of each point of a
    /// standard after de-embedding: what the fixture leaves unexplained. Its
    /// maximum over the standards is the chain floor from which an accuracy
    /// can be declared.
    pub fn standard_deviations(&self, points: &[FixturePoint]) -> Vec<f64> {
        points
            .iter()
            .map(|point| {
                let resistance = point.resistance_ohm.max(f64::MIN_POSITIVE);
                (self.deembed(point.observed, point.frequency_hz) - resistance).norm() / resistance
            })
            .collect()
    }
}

fn model(resistance: f64, w: f64, parameters: &[f64; 4]) -> Complex64 {
    let gain = Complex64::new(parameters[0], parameters[1]);
    let inductance = parameters[2].exp();
    let capacitance = parameters[3].exp();
    let z = Complex64::new(resistance, w * inductance);
    gain * z / (1.0 + Complex64::new(0.0, w * capacitance) * z)
}

fn residuals(points: &[FixturePoint], parameters: &[f64; 4]) -> Vec<f64> {
    let mut out = Vec::with_capacity(2 * points.len());
    for point in points {
        let w = 2.0 * std::f64::consts::PI * point.frequency_hz;
        let difference = point.observed - model(point.resistance_ohm, w, parameters);
        let scale = point.observed.norm().max(f64::MIN_POSITIVE);
        let weight = point.weight.max(0.0).sqrt();
        out.push(weight * difference.re / scale);
        out.push(weight * difference.im / scale);
    }
    out
}

fn cost(points: &[FixturePoint], parameters: &[f64; 4]) -> f64 {
    residuals(points, parameters)
        .iter()
        .map(|value| value * value)
        .sum()
}

/// Fits the fixture model to one or more known standards.
///
/// The optimizer is a damped Gauss–Newton with numerical derivatives and a
/// deterministic multi-start over `L` and `C`. It returns `None` for an empty
/// input or when no start improves the initial cost.
pub fn fit_fixture(points: &[FixturePoint]) -> Option<FixtureModel> {
    if points.is_empty() {
        return None;
    }
    let mut best: Option<FixtureModel> = None;
    for log_l in [-18.0, -16.0, -14.0, -12.0, -10.0] {
        for log_c in [-30.0, -28.0, -26.0, -24.0, -22.0] {
            let mut parameters = [1.0, 0.0, log_l, log_c];
            let mut current = cost(points, &parameters);
            let mut iterations = 0;
            for _ in 0..100 {
                iterations += 1;
                let base = residuals(points, &parameters);
                let m = base.len();
                let mut jacobian = vec![vec![0.0; 4]; m];
                for column in 0..4 {
                    let step = 1e-6 * parameters[column].abs().max(1.0);
                    let mut shifted = parameters;
                    shifted[column] += step;
                    let shifted_residuals = residuals(points, &shifted);
                    for row in 0..m {
                        jacobian[row][column] = (shifted_residuals[row] - base[row]) / step;
                    }
                }
                let rhs = base.iter().map(|value| -value).collect::<Vec<_>>();
                let Some(step) = lstsq_qr(jacobian, rhs) else {
                    break;
                };
                let mut alpha = 1.0;
                let mut accepted = false;
                for _ in 0..24 {
                    let mut candidate = parameters;
                    for index in 0..4 {
                        candidate[index] += alpha * step[index];
                    }
                    let candidate_cost = cost(points, &candidate);
                    if candidate_cost < current {
                        parameters = candidate;
                        current = candidate_cost;
                        accepted = true;
                        break;
                    }
                    alpha *= 0.5;
                }
                if !accepted {
                    break;
                }
                if alpha * step.iter().map(|value| value * value).sum::<f64>().sqrt() < 1e-10 {
                    break;
                }
            }
            let candidate = FixtureModel {
                gain: ComplexGain {
                    re: parameters[0],
                    im: parameters[1],
                },
                inductance_h: parameters[2].exp(),
                capacitance_f: parameters[3].exp(),
                rss: current,
                iterations,
            };
            if best
                .as_ref()
                .is_none_or(|current| candidate.rss < current.rss)
            {
                best = Some(candidate);
            }
        }
    }
    best
}

#[cfg(test)]
mod tests {
    use super::*;

    fn standard(gain: ComplexGain, inductance: f64, capacitance: f64) -> Vec<FixturePoint> {
        let model = FixtureModel {
            gain,
            inductance_h: inductance,
            capacitance_f: capacitance,
            rss: 0.0,
            iterations: 0,
        };
        (0..50)
            .map(|index| {
                let frequency = 10f64.powf(-1.0 + 6.0 * index as f64 / 49.0);
                FixturePoint {
                    frequency_hz: frequency,
                    observed: model.response(1_000.0, frequency),
                    resistance_ohm: 1_000.0,
                    weight: 1.0,
                }
            })
            .collect()
    }

    #[test]
    fn a_known_fixture_is_recovered() {
        let truth = ComplexGain { re: 0.98, im: 0.01 };
        let points = standard(truth, 1.2e-6, 3.0e-12);
        let fitted = fit_fixture(&points).expect("fixture fit");
        assert!((fitted.gain.re - truth.re).abs() < 2e-3);
        assert!((fitted.gain.im - truth.im).abs() < 2e-3);
        assert!((fitted.inductance_h / 1.2e-6 - 1.0).abs() < 0.05);
        assert!((fitted.capacitance_f / 3.0e-12 - 1.0).abs() < 0.10);
        assert!(fitted.rss < 1e-6);
    }

    #[test]
    fn deembed_is_the_inverse_of_response() {
        let model = FixtureModel {
            gain: ComplexGain {
                re: 1.03,
                im: -0.02,
            },
            inductance_h: 1.0e-6,
            capacitance_f: 2.0e-12,
            rss: 0.0,
            iterations: 0,
        };
        for frequency in [0.1, 10.0, 1_000.0, 100_000.0] {
            let observed = model.response(470.0, frequency);
            let recovered = model.deembed(observed, frequency);
            assert!((recovered - Complex64::new(470.0, 0.0)).norm() < 1e-9);
        }
    }

    #[test]
    fn standards_of_different_magnitude_weigh_alike() {
        // The same relative error on a 1 kΩ and on a 100 kΩ standard must
        // cost the same: the residual is relative to |Z|.
        let model = FixtureModel {
            gain: ComplexGain { re: 1.0, im: 0.0 },
            inductance_h: 1.0e-6,
            capacitance_f: 2.0e-12,
            rss: 0.0,
            iterations: 0,
        };
        let parameters = [1.0, 0.0, (1.0e-6f64).ln(), (2.0e-12f64).ln()];
        let point = |resistance: f64| FixturePoint {
            frequency_hz: 1_000.0,
            observed: model.response(resistance, 1_000.0) * 1.01,
            resistance_ohm: resistance,
            weight: 1.0,
        };
        let low = cost(&[point(1_000.0)], &parameters);
        let high = cost(&[point(100_000.0)], &parameters);
        assert!((low / high - 1.0).abs() < 1e-6, "{low} vs {high}");
        let deviations = model.standard_deviations(&[point(1_000.0), point(100_000.0)]);
        assert!(deviations.iter().all(|value| (value - 0.01).abs() < 2e-3));
    }

    #[test]
    fn an_empty_standard_returns_none() {
        assert!(fit_fixture(&[]).is_none());
    }
}
