//! Research multistart strategies: determinism, recovery and serialization.

use eis_core::{Circuit, Spectrum};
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

fn config(strategy: StartStrategy) -> FitConfig {
    FitConfig {
        multistarts: 16,
        seed: 7,
        start_strategy: strategy,
        ..FitConfig::default()
    }
}

#[test]
fn quasi_random_strategies_recover_the_synthetic_circuit() {
    let spectrum = spectrum();
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    for strategy in [
        StartStrategy::LatinHypercube,
        StartStrategy::Halton,
        StartStrategy::Sobol,
    ] {
        let fit = fit_circuit(&spectrum, &circuit, &ranges(), &config(strategy)).unwrap();
        assert!(fit.converged, "{strategy:?}: {:?}", fit.warnings);
        assert!(fit.relative_rmse < 1e-6, "{strategy:?}");
    }
}

#[test]
fn the_same_strategy_is_deterministic() {
    let spectrum = spectrum();
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    for strategy in [
        StartStrategy::LogUniform,
        StartStrategy::LatinHypercube,
        StartStrategy::Halton,
        StartStrategy::Sobol,
        StartStrategy::BasinHopping,
    ] {
        let first = fit_circuit(&spectrum, &circuit, &ranges(), &config(strategy)).unwrap();
        let second = fit_circuit(&spectrum, &circuit, &ranges(), &config(strategy)).unwrap();
        assert_eq!(first.parameters, second.parameters, "{strategy:?}");
        assert_eq!(first.rss, second.rss, "{strategy:?}");
    }
}

#[test]
fn the_strategies_produce_different_start_sequences() {
    let spectrum = spectrum();
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let (_, lhs) = fit_circuit_with_diagnostics(
        &spectrum,
        &circuit,
        &ranges(),
        &config(StartStrategy::LatinHypercube),
    )
    .unwrap();
    let (_, halton) = fit_circuit_with_diagnostics(
        &spectrum,
        &circuit,
        &ranges(),
        &config(StartStrategy::Halton),
    )
    .unwrap();
    assert_ne!(
        lhs.starts[0].initial_parameters,
        halton.starts[0].initial_parameters
    );
}

#[test]
fn the_default_configuration_omits_the_strategy() {
    let value = serde_json::to_value(FitConfig::default()).unwrap();
    assert!(value.get("start_strategy").is_none());
    let value = serde_json::to_value(config(StartStrategy::Halton)).unwrap();
    assert_eq!(value["start_strategy"], "Halton");
    let value = serde_json::to_value(config(StartStrategy::Sobol)).unwrap();
    assert_eq!(value["start_strategy"], "Sobol");
}

#[test]
fn differential_evolution_recovers_the_synthetic_circuit() {
    let spectrum = spectrum();
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let fit = fit_circuit(
        &spectrum,
        &circuit,
        &ranges(),
        &config(StartStrategy::DifferentialEvolution),
    )
    .unwrap();
    assert!(fit.converged, "{:?}", fit.warnings);
    assert!(fit.relative_rmse < 1e-6, "rmse {}", fit.relative_rmse);
}

#[test]
fn differential_evolution_is_deterministic_and_serializes() {
    let spectrum = spectrum();
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let config = config(StartStrategy::DifferentialEvolution);
    let first = fit_circuit(&spectrum, &circuit, &ranges(), &config).unwrap();
    let second = fit_circuit(&spectrum, &circuit, &ranges(), &config).unwrap();
    assert_eq!(first.parameters, second.parameters);
    let value = serde_json::to_value(&config).unwrap();
    assert_eq!(value["start_strategy"], "DifferentialEvolution");
}

#[test]
fn basin_hopping_recovers_the_synthetic_circuit_and_serializes() {
    let spectrum = spectrum();
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let config = config(StartStrategy::BasinHopping);
    let first = fit_circuit(&spectrum, &circuit, &ranges(), &config).unwrap();
    let second = fit_circuit(&spectrum, &circuit, &ranges(), &config).unwrap();
    assert!(first.converged, "{:?}", first.warnings);
    assert!(first.relative_rmse < 1e-6, "rmse {}", first.relative_rmse);
    assert_eq!(first.parameters, second.parameters);
    let value = serde_json::to_value(&config).unwrap();
    assert_eq!(value["start_strategy"], "BasinHopping");
}
