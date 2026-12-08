//! Individual uncertainty methods, parallelized with Rayon.

use super::{
    BootstrapReport, ParameterDistribution, ProfilePoint, ProfileReport, SensitivityReport,
    SensitivityVariant, StabilityReport, UncertaintyConfig,
};
use crate::fitting::{fit_circuit, FitConfig, FitResult, RobustLoss};
use crate::weighting::Weighting;
use eis_core::{Circuit, ParameterOrder, Point, Spectrum};
use rand::{Rng, SeedableRng};
use rand_chacha::ChaCha8Rng;
use rayon::prelude::*;

/// Residual bootstrap: resamples the fit residuals and refits each synthetic
/// spectrum from the nominal solution. Samples are independent and run in
/// parallel; the output order is deterministic.
pub fn bootstrap(
    spectrum: &Spectrum,
    circuit: &Circuit,
    ranges: &[(f64, f64)],
    nominal: &FitResult,
    config: &UncertaintyConfig,
) -> anyhow::Result<BootstrapReport> {
    let mut points = spectrum.points.clone();
    points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    let params = nominal_values(nominal);
    let fitted = points
        .iter()
        .map(|point| circuit.impedance(point.frequency_hz, &params))
        .collect::<Vec<_>>();
    let residuals = points
        .iter()
        .zip(&fitted)
        .map(|(point, fit)| point.z() - fit)
        .collect::<Vec<_>>();
    let n = points.len();
    let samples = (0..config.bootstrap_samples)
        .into_par_iter()
        .filter_map(|sample| {
            let mut rng = ChaCha8Rng::seed_from_u64(
                config.seed ^ (sample as u64).wrapping_mul(0x9e37_79b9_7f4a_7c15),
            );
            let resampled = (0..n)
                .map(|index| {
                    let donor = rng.gen_range(0..n);
                    let z = fitted[index] + residuals[donor];
                    Point {
                        frequency_hz: points[index].frequency_hz,
                        z_re: z.re,
                        z_im: z.im,
                    }
                })
                .collect::<Vec<_>>();
            let synthetic = Spectrum::new(resampled).ok()?;
            let fit_config = FitConfig {
                multistarts: 1,
                initial_guesses: vec![ParameterOrder::from_values(params.clone())],
                seed: rng.gen(),
                max_evaluations: 20_000,
                weighting: config.weighting,
                modulus_floor_ohm: config.modulus_floor_ohm,
                robust: config.robust,
                ..FitConfig::default()
            };
            fit_circuit(&synthetic, circuit, ranges, &fit_config)
                .ok()
                .filter(|fit| fit.converged)
                .map(|fit| nominal_values(&fit))
        })
        .collect::<Vec<_>>();
    let mut warnings = Vec::new();
    if samples.len() * 2 < config.bootstrap_samples {
        warnings.push(format!(
            "only {} of {} bootstrap samples converged",
            samples.len(),
            config.bootstrap_samples
        ));
    }
    let k = params.len();
    let mut distributions = Vec::with_capacity(k);
    for index in 0..k {
        let values = samples
            .iter()
            .map(|sample| sample[index])
            .collect::<Vec<_>>();
        let count = values.len().max(1) as f64;
        let mean = values.iter().sum::<f64>() / count;
        let variance = values
            .iter()
            .map(|value| (value - mean).powi(2))
            .sum::<f64>()
            / count;
        let mut sorted = values.clone();
        sorted.sort_by(f64::total_cmp);
        let ci95 = if sorted.len() >= 20 {
            Some((percentile(&sorted, 0.025), percentile(&sorted, 0.975)))
        } else {
            None
        };
        distributions.push(ParameterDistribution {
            name: nominal.parameters[index].name.clone(),
            nominal: params[index],
            mean,
            std_error: variance.sqrt(),
            ci95,
            samples: values.len(),
        });
    }
    Ok(BootstrapReport {
        requested: config.bootstrap_samples,
        successful: samples.len(),
        parameters: distributions,
        warnings,
    })
}

/// Profile likelihood: each parameter is fixed over a local grid while the
/// rest are re-optimized. Grid points are independent and run in parallel.
///
/// # Errors
///
/// Fails when `ranges` or the nominal parameters do not match
/// `circuit.param_count()`.
pub fn profile_likelihood(
    spectrum: &Spectrum,
    circuit: &Circuit,
    ranges: &[(f64, f64)],
    nominal: &FitResult,
    config: &UncertaintyConfig,
) -> anyhow::Result<Vec<ProfileReport>> {
    anyhow::ensure!(
        ranges.len() == circuit.param_count(),
        "ranges length {} does not match circuit {} parameter count {}",
        ranges.len(),
        circuit.code,
        circuit.param_count()
    );
    anyhow::ensure!(
        nominal.parameters.len() == circuit.param_count(),
        "nominal fit has {} parameters but circuit {} has {}",
        nominal.parameters.len(),
        circuit.code,
        circuit.param_count()
    );
    let params = nominal_values(nominal);
    let k = params.len();
    let n_scalar = 2 * spectrum.points.len();
    let sigma2 = nominal.rss / (n_scalar.saturating_sub(k)).max(1) as f64;
    let threshold = nominal.rss + 3.84 * sigma2;
    let grids = (0..k)
        .map(|index| {
            profile_grid(
                params[index],
                nominal.parameters[index].std_error,
                ranges[index].0,
                ranges[index].1,
                config.profile_points,
            )
        })
        .collect::<Vec<_>>();
    let jobs = grids
        .iter()
        .enumerate()
        .flat_map(|(index, values)| values.iter().map(move |value| (index, *value)))
        .collect::<Vec<_>>();
    let results = jobs
        .par_iter()
        .filter_map(|(index, value)| {
            let mut fixed = vec![None; k];
            fixed[*index] = Some(*value);
            let fit_config = FitConfig {
                multistarts: 1,
                initial_guesses: vec![ParameterOrder::from_values(params.clone())],
                fixed: ParameterOrder::from_values(fixed),
                seed: config.seed,
                max_evaluations: 20_000,
                weighting: config.weighting,
                modulus_floor_ohm: config.modulus_floor_ohm,
                robust: config.robust,
                ..FitConfig::default()
            };
            fit_circuit(spectrum, circuit, ranges, &fit_config)
                .ok()
                .map(|fit| {
                    (
                        *index,
                        ProfilePoint {
                            value: *value,
                            rss: fit.rss,
                        },
                    )
                })
        })
        .collect::<Vec<_>>();
    let mut points_per_parameter = vec![Vec::new(); k];
    for (index, point) in results {
        points_per_parameter[index].push(point);
    }
    let mut reports = Vec::with_capacity(k);
    for (index, points) in points_per_parameter.into_iter().enumerate() {
        // The CI is the widest interval around the nominal whose points stay
        // below the threshold: the smallest value on the left and the largest
        // on the right.
        let left = points
            .iter()
            .filter(|point| point.value <= params[index] && point.rss <= threshold)
            .map(|point| point.value)
            .fold(f64::INFINITY, f64::min);
        let right = points
            .iter()
            .filter(|point| point.value >= params[index] && point.rss <= threshold)
            .map(|point| point.value)
            .fold(f64::NEG_INFINITY, f64::max);
        let ci95 = if left.is_finite() && right.is_finite() {
            Some((left, right))
        } else {
            None
        };
        reports.push(ProfileReport {
            name: nominal.parameters[index].name.clone(),
            nominal: params[index],
            points,
            threshold,
            ci95,
        });
    }
    Ok(reports)
}

/// Sensitivity to weighting, frequency truncation and the robust loss. The
/// variants are independent and run in parallel.
pub fn sensitivity(
    spectrum: &Spectrum,
    circuit: &Circuit,
    ranges: &[(f64, f64)],
    nominal: &FitResult,
    config: &UncertaintyConfig,
) -> anyhow::Result<SensitivityReport> {
    let params = nominal_values(nominal);
    let mut sorted = spectrum.points.clone();
    sorted.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    let drop = (sorted.len() / 10).max(1);
    let base = FitConfig {
        multistarts: 1,
        initial_guesses: vec![ParameterOrder::from_values(params.clone())],
        seed: config.seed,
        max_evaluations: 20_000,
        weighting: config.weighting,
        modulus_floor_ohm: config.modulus_floor_ohm,
        robust: config.robust,
        ..FitConfig::default()
    };
    let alternative_weighting = match base.weighting {
        Weighting::Unit => Weighting::Modulus,
        Weighting::Modulus => Weighting::Unit,
    };
    let mut variants: Vec<(String, Spectrum, FitConfig)> = Vec::new();
    let mut weighting_config = base.clone();
    weighting_config.weighting = alternative_weighting;
    variants.push((
        "alternative_weighting".to_string(),
        spectrum.clone(),
        weighting_config,
    ));
    if sorted.len() > 2 * drop + 4 {
        variants.push((
            "truncated_low_frequency".to_string(),
            Spectrum::new(sorted[drop..].to_vec())?,
            base.clone(),
        ));
        variants.push((
            "truncated_high_frequency".to_string(),
            Spectrum::new(sorted[..sorted.len() - drop].to_vec())?,
            base.clone(),
        ));
    }
    if base.robust == RobustLoss::LeastSquares {
        let mut robust_config = base.clone();
        robust_config.robust = RobustLoss::Huber(0.05);
        variants.push(("huber_loss".to_string(), spectrum.clone(), robust_config));
    }

    let variants = variants
        .par_iter()
        .filter_map(|(name, variant, fit_config)| {
            let fit = fit_circuit(variant, circuit, ranges, fit_config).ok()?;
            let parameters = nominal_values(&fit);
            let relative_change = parameters
                .iter()
                .zip(&params)
                .map(|(value, base)| (value - base).abs() / base.abs().max(f64::MIN_POSITIVE))
                .collect::<Vec<_>>();
            let max_relative_change = relative_change.iter().copied().fold(0.0, f64::max);
            Some(SensitivityVariant {
                name: name.clone(),
                parameters,
                relative_change,
                max_relative_change,
            })
        })
        .collect::<Vec<_>>();
    Ok(SensitivityReport {
        baseline: params,
        variants,
    })
}

/// Stability across independent multistart runs (parallel).
pub fn stability(
    spectrum: &Spectrum,
    circuit: &Circuit,
    ranges: &[(f64, f64)],
    nominal: &FitResult,
    config: &UncertaintyConfig,
) -> anyhow::Result<StabilityReport> {
    let params = nominal_values(nominal);
    let fits = (0..config.stability_seeds)
        .into_par_iter()
        .filter_map(|run| {
            let fit_config = FitConfig {
                seed: config.seed ^ (run as u64).wrapping_mul(0x517c_c1b7_2722_0a95),
                multistarts: 4,
                weighting: config.weighting,
                modulus_floor_ohm: config.modulus_floor_ohm,
                robust: config.robust,
                ..FitConfig::default()
            };
            fit_circuit(spectrum, circuit, ranges, &fit_config).ok()
        })
        .collect::<Vec<_>>();
    let best = fits.iter().map(|fit| fit.rss).fold(f64::INFINITY, f64::min);
    let near_best = fits
        .iter()
        .filter(|fit| fit.rss <= 1.01 * best)
        .collect::<Vec<_>>();
    let k = params.len();
    let mut spread = vec![0.0f64; k];
    for index in 0..k {
        let values = near_best
            .iter()
            .map(|fit| fit.parameters[index].value)
            .collect::<Vec<_>>();
        let count = values.len().max(1) as f64;
        let mean = values.iter().sum::<f64>() / count;
        let variance = values
            .iter()
            .map(|value| (value - mean).powi(2))
            .sum::<f64>()
            / count;
        spread[index] = variance.sqrt() / params[index].abs().max(f64::MIN_POSITIVE);
    }
    Ok(StabilityReport {
        runs: fits.len(),
        converged: fits.iter().filter(|fit| fit.converged).count(),
        near_best_fraction: near_best.len() as f64 / fits.len().max(1) as f64,
        parameter_spread: spread,
    })
}

fn nominal_values(fit: &FitResult) -> Vec<f64> {
    fit.parameters
        .iter()
        .map(|parameter| parameter.value)
        .collect()
}

fn percentile(sorted: &[f64], quantile: f64) -> f64 {
    if sorted.is_empty() {
        return f64::NAN;
    }
    let position = quantile * (sorted.len() - 1) as f64;
    let lower = position.floor() as usize;
    let upper = position.ceil() as usize;
    let weight = position - lower as f64;
    sorted[lower] * (1.0 - weight) + sorted[upper.min(sorted.len() - 1)] * weight
}

/// Local profile grid centered on the nominal value.
///
/// The half-width is `5 · standard_error` when available (falling back to
/// ±50 % of the nominal) so that tightly determined parameters are resolved;
/// the grid is clamped to the declared range and the central point is exactly
/// the nominal value.
fn profile_grid(nominal: f64, std_error: Option<f64>, lo: f64, hi: f64, points: usize) -> Vec<f64> {
    let points = points.max(3);
    let half = std_error
        .filter(|error| error.is_finite() && *error > 0.0)
        .map_or(0.5 * nominal, |error| 5.0 * error)
        .min(0.9 * nominal);
    let center = nominal.ln();
    let half_ln = ((nominal + half) / (nominal - half).max(f64::MIN_POSITIVE)).ln() * 0.5;
    let lo_ln = (center - half_ln).max(lo.ln());
    let hi_ln = (center + half_ln).min(hi.ln());
    let step = (hi_ln - lo_ln) / (points - 1) as f64;
    let mut values = (0..points)
        .map(|index| (lo_ln + step * index as f64).exp())
        .collect::<Vec<_>>();
    values[points / 2] = nominal;
    values
}

/// Factor of the profile check: a parameter is determined when the profile
/// likelihood leaves the 95 % region both at half and at twice its value.
const PROFILE_FACTOR: f64 = 2.0;
/// Starts of each constrained refit (the warm start plus random starts), so a
/// rise of the profile is not a local minimum of a single descent.
const PROFILE_STARTS: usize = 4;

/// Profile-likelihood identifiability of every parameter of one fit.
///
/// For each parameter the circuit is refitted with that parameter fixed at
/// `value / 2` and at `2 * value` (clamped to its box), the others free and
/// warm-started from the nominal solution. The parameter is identifiable when
/// both refits exceed the 95 % likelihood-ratio threshold
/// `RSS + 3.84 * RSS / (2N - k)`: the data then determine it within a factor
/// of two. A side that the box clamps onto the nominal value, or a refit that
/// fails, counts as not determined. With `base.profile_overdispersion` the
/// `3.84 · σ²` term is multiplied by `ĉ = 1 / nominal.effective_fraction`, the
/// overdispersion factor the ranking already applies. `base` supplies the weighting, the noise
/// floor, the robust loss and the seed of the nominal fit.
///
/// Unlike the local relative standard error, the check sees the curvature of
/// the objective beyond the quadratic approximation, so a flat or one-sided
/// valley is not reported as identifiable.
pub fn profile_identifiability(
    spectrum: &Spectrum,
    circuit: &Circuit,
    ranges: &[(f64, f64)],
    nominal: &FitResult,
    base: &FitConfig,
) -> Vec<bool> {
    let params = nominal_values(nominal);
    let k = params.len();
    if ranges.len() != k || k != circuit.param_count() || !nominal.rss.is_finite() {
        return vec![false; k];
    }
    let n_scalar = 2 * spectrum.points.len();
    let sigma2 = nominal.rss / (n_scalar.saturating_sub(k)).max(1) as f64;
    let c_hat = if base.profile_overdispersion {
        1.0 / nominal.effective_fraction.clamp(f64::MIN_POSITIVE, 1.0)
    } else {
        1.0
    };
    let threshold = nominal.rss + 3.84 * c_hat * sigma2;
    let exponents = circuit
        .elements()
        .iter()
        .flat_map(|element| element.kind.parameter_suffixes().iter())
        .map(|suffix| *suffix == "n")
        .collect::<Vec<_>>();
    if exponents.len() != k {
        return vec![false; k];
    }
    let jobs = (0..k)
        .flat_map(|index| [(index, 1.0 / PROFILE_FACTOR), (index, PROFILE_FACTOR)])
        .collect::<Vec<_>>();
    let rises = jobs
        .par_iter()
        .map(|&(index, factor)| {
            let (lo, hi) = ranges[index];
            let target = params[index] * factor;
            let value = target.clamp(lo, hi);
            if (value - params[index]).abs() <= 1e-12 * params[index].abs().max(1e-300) {
                return false;
            }
            // A CPE exponent lives in a fixed box ([0.4, 1]) much narrower
            // than a factor of two around most values: n / 2 or 2 n falls
            // outside it, and a side tested at the box edge would ask for a
            // determination within a few hundredths instead of the factor
            // of two. The admissible values on that side lie within the
            // factor of two by construction, so the side is determined.
            if value != target && exponents[index] {
                return true;
            }
            let mut fixed = vec![None; k];
            fixed[index] = Some(value);
            let config = FitConfig {
                multistarts: PROFILE_STARTS,
                initial_guesses: vec![ParameterOrder::from_values(params.clone())],
                fixed: ParameterOrder::from_values(fixed),
                seed: base.seed,
                max_evaluations: 20_000,
                weighting: base.weighting,
                modulus_floor_ohm: base.modulus_floor_ohm,
                robust: base.robust,
                ..FitConfig::default()
            };
            fit_circuit(spectrum, circuit, ranges, &config)
                .is_ok_and(|fit| fit.rss.is_finite() && fit.rss > threshold)
        })
        .collect::<Vec<_>>();
    rises
        .chunks(2)
        .map(|sides| sides.iter().all(|rise| *rise))
        .collect()
}
