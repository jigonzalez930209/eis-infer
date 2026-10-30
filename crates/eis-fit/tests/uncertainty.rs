//! Integration tests of the uncertainty analyses.

use eis_core::{Circuit, Point, Spectrum};
use eis_fit::fitting::FitResult;
use eis_fit::uncertainty::{
    analyze_uncertainty, bootstrap, profile_likelihood, sensitivity, stability, UncertaintyConfig,
};
use eis_fit::{fit_circuit, FitConfig, RobustLoss, Weighting};

fn setup() -> (Spectrum, Circuit, Vec<(f64, f64)>, FitResult) {
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let points = (0..40)
        .map(|k| {
            let f = 10f64.powf(-2.0 + 6.0 * k as f64 / 39.0);
            // Deterministic 0.5 % perturbation so the profile threshold is
            // well above floating-point noise.
            let noise = 1.0 + 0.005 * (((k * 37) % 11) as f64 - 5.0) / 5.0;
            let z = circuit.impedance(f, &[10.0, 200.0, 1e-3]) * noise;
            Point {
                frequency_hz: f,
                z_re: z.re,
                z_im: z.im,
            }
        })
        .collect();
    let spectrum = Spectrum::new(points).unwrap();
    let ranges = vec![(1.0, 1e3), (1.0, 1e5), (1e-9, 1.0)];
    let nominal = fit_circuit(
        &spectrum,
        &circuit,
        &ranges,
        &FitConfig {
            multistarts: 4,
            ..Default::default()
        },
    )
    .unwrap();
    (spectrum, circuit, ranges, nominal)
}

#[test]
fn bootstrap_recovers_parameter_distributions() {
    let (spectrum, circuit, ranges, nominal) = setup();
    let config = UncertaintyConfig {
        bootstrap_samples: 24,
        profile_points: 0,
        sensitivities: false,
        stability_seeds: 0,
        seed: 7,
        ..UncertaintyConfig::default()
    };
    let report = analyze_uncertainty(&spectrum, &circuit, &ranges, &nominal, &config).unwrap();
    let bootstrap = report.bootstrap.expect("bootstrap present");
    assert!(bootstrap.successful >= 12, "{bootstrap:?}");
    assert_eq!(bootstrap.parameters.len(), nominal.parameters.len());
    for distribution in &bootstrap.parameters {
        assert!(distribution.std_error >= 0.0);
        assert!(distribution.samples >= 12);
        let relative = (distribution.mean - distribution.nominal).abs()
            / distribution.nominal.abs().max(f64::MIN_POSITIVE);
        assert!(relative < 0.2, "mean drift: {distribution:?}");
    }
}

#[test]
fn profile_likelihood_brackets_the_nominal() {
    let (spectrum, circuit, ranges, nominal) = setup();
    let config = UncertaintyConfig {
        bootstrap_samples: 0,
        profile_points: 15,
        sensitivities: false,
        stability_seeds: 0,
        seed: 7,
        ..UncertaintyConfig::default()
    };
    let profiles = profile_likelihood(&spectrum, &circuit, &ranges, &nominal, &config).unwrap();
    assert_eq!(profiles.len(), nominal.parameters.len());
    for profile in &profiles {
        assert!(profile.points.len() >= 10, "{profile:?}");
        // The grid must resolve the nominal optimum.
        let nearest = profile
            .points
            .iter()
            .min_by(|a, b| {
                (a.value - profile.nominal)
                    .abs()
                    .total_cmp(&(b.value - profile.nominal).abs())
            })
            .unwrap();
        assert!(
            nearest.rss <= 1.2 * nominal.rss + 1e-30,
            "profile grid missed the nominal minimum: {nearest:?}"
        );
        if let Some((lo, hi)) = profile.ci95 {
            assert!(
                lo <= profile.nominal && profile.nominal <= hi,
                "{profile:?}"
            );
            assert!(hi > lo, "degenerate CI: {profile:?}");
        }
    }
}

#[test]
fn sensitivity_reports_weighting_and_truncation_variants() {
    let (spectrum, circuit, ranges, nominal) = setup();
    let report = sensitivity(
        &spectrum,
        &circuit,
        &ranges,
        &nominal,
        &UncertaintyConfig::default(),
    )
    .unwrap();
    assert!(!report.variants.is_empty());
    assert!(report
        .variants
        .iter()
        .any(|variant| variant.name.contains("weighting")));
    assert!(report
        .variants
        .iter()
        .any(|variant| variant.name.contains("truncated")));
    for variant in &report.variants {
        assert!(variant.max_relative_change.is_finite());
        assert_eq!(variant.parameters.len(), nominal.parameters.len());
    }
}

#[test]
fn stability_is_deterministic_and_bounded() {
    let (spectrum, circuit, ranges, nominal) = setup();
    let config = UncertaintyConfig {
        bootstrap_samples: 0,
        profile_points: 0,
        sensitivities: false,
        stability_seeds: 4,
        seed: 3,
        ..UncertaintyConfig::default()
    };
    let a = stability(&spectrum, &circuit, &ranges, &nominal, &config).unwrap();
    let b = stability(&spectrum, &circuit, &ranges, &nominal, &config).unwrap();
    assert_eq!(a, b);
    assert!(a.near_best_fraction >= 0.0 && a.near_best_fraction <= 1.0);
    assert_eq!(a.parameter_spread.len(), nominal.parameters.len());
    assert!(a.parameter_spread.iter().all(|value| value.is_finite()));
}

#[test]
fn bootstrap_is_deterministic() {
    let (spectrum, circuit, ranges, nominal) = setup();
    let config = UncertaintyConfig {
        bootstrap_samples: 12,
        profile_points: 0,
        sensitivities: false,
        stability_seeds: 0,
        seed: 11,
        ..UncertaintyConfig::default()
    };
    let a = bootstrap(&spectrum, &circuit, &ranges, &nominal, &config).unwrap();
    let b = bootstrap(&spectrum, &circuit, &ranges, &nominal, &config).unwrap();
    assert_eq!(a, b);
}

#[test]
fn mismatched_lengths_are_rejected_before_indexing() {
    let (spectrum, circuit, ranges, nominal) = setup();
    let config = UncertaintyConfig {
        bootstrap_samples: 0,
        profile_points: 7,
        sensitivities: false,
        stability_seeds: 0,
        ..UncertaintyConfig::default()
    };
    // Fewer ranges than circuit parameters.
    assert!(profile_likelihood(&spectrum, &circuit, &ranges[..1], &nominal, &config).is_err());
    assert!(analyze_uncertainty(&spectrum, &circuit, &ranges[..1], &nominal, &config).is_err());
    // Nominal fit inconsistent with the circuit.
    let mut truncated = nominal.clone();
    truncated.parameters.pop();
    assert!(profile_likelihood(&spectrum, &circuit, &ranges, &truncated, &config).is_err());
    assert!(analyze_uncertainty(&spectrum, &circuit, &ranges, &truncated, &config).is_err());
}

#[test]
fn legacy_uncertainty_config_json_uses_refit_defaults() {
    let json = r#"{"bootstrap_samples":0,"profile_points":0,"sensitivities":false,"stability_seeds":0,"seed":1}"#;
    let config: UncertaintyConfig = serde_json::from_str(json).unwrap();
    assert_eq!(config.weighting, Weighting::Modulus);
    assert_eq!(config.robust, RobustLoss::LeastSquares);
}

#[test]
fn unit_weighting_refits_yield_finite_intervals() {
    let (spectrum, circuit, ranges, _) = setup();
    // The nominal fit uses the same objective as the uncertainty refits, so
    // the profile RSS threshold is comparable.
    let nominal = fit_circuit(
        &spectrum,
        &circuit,
        &ranges,
        &FitConfig {
            multistarts: 4,
            weighting: Weighting::Unit,
            ..FitConfig::default()
        },
    )
    .unwrap();
    let config = UncertaintyConfig {
        bootstrap_samples: 0,
        profile_points: 11,
        sensitivities: false,
        stability_seeds: 0,
        weighting: Weighting::Unit,
        robust: RobustLoss::LeastSquares,
        ..UncertaintyConfig::default()
    };
    let report = analyze_uncertainty(&spectrum, &circuit, &ranges, &nominal, &config).unwrap();
    assert!(!report.profiles.is_empty());
    for profile in &report.profiles {
        let (lo, hi) = profile
            .ci95
            .expect("unit-weighted refits must bracket the estimate");
        assert!(lo.is_finite() && hi.is_finite(), "{profile:?}");
        assert!(
            lo <= profile.nominal && profile.nominal <= hi,
            "{profile:?}"
        );
    }
}
