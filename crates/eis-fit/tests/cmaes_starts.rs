//! CMA-ES start strategy: recovery, determinism, fixed coordinates and budget.

use eis_core::{Circuit, ParameterOrder, Spectrum};
use eis_fit::fitting::{fit_circuit, fit_circuit_with_diagnostics, FitConfig, StartStrategy};

fn spectrum() -> Spectrum {
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let mut points = Vec::new();
    for index in 0..50 {
        let frequency = 10f64.powf(-2.0 + 6.0 * index as f64 / 49.0);
        let z = circuit.impedance(frequency, &[10.0, 200.0, 1e-3]);
        points.push(eis_core::Point {
            frequency_hz: frequency,
            z_re: z.re,
            z_im: z.im,
        });
    }
    Spectrum::new(points).unwrap()
}

fn ranges() -> Vec<(f64, f64)> {
    vec![(1.0, 100.0), (10.0, 1_000.0), (1e-5, 1e-1)]
}

fn config() -> FitConfig {
    FitConfig {
        multistarts: 16,
        seed: 11,
        start_strategy: StartStrategy::CmaEs,
        ..FitConfig::default()
    }
}

#[test]
fn cmaes_recovers_the_synthetic_circuit() {
    let spectrum = spectrum();
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let fit = fit_circuit(&spectrum, &circuit, &ranges(), &config()).unwrap();
    assert!(fit.converged, "{:?}", fit.warnings);
    assert!(fit.relative_rmse < 1e-6, "rmse {}", fit.relative_rmse);
}

#[test]
fn cmaes_is_deterministic_and_serializes() {
    let spectrum = spectrum();
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let config = config();
    let first = fit_circuit(&spectrum, &circuit, &ranges(), &config).unwrap();
    let second = fit_circuit(&spectrum, &circuit, &ranges(), &config).unwrap();
    assert_eq!(first.parameters, second.parameters);
    let value = serde_json::to_value(&config).unwrap();
    assert_eq!(value["start_strategy"], "CmaEs");
}

#[test]
fn cmaes_respects_fixed_coordinates_and_the_budget() {
    let spectrum = spectrum();
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let config = FitConfig {
        multistarts: 16,
        seed: 11,
        start_strategy: StartStrategy::CmaEs,
        fixed: ParameterOrder::from_values(vec![None, None, Some(1e-3)]),
        max_evaluations: 20_000,
        ..FitConfig::default()
    };
    let (fit, _) = fit_circuit_with_diagnostics(&spectrum, &circuit, &ranges(), &config).unwrap();
    assert!((fit.parameters[2].value - 1e-3).abs() < 1e-12);
    assert!(fit.evaluations <= config.max_evaluations);
}
