//! Basin diagnostics attached to a multistart fit.

use eis_core::{Circuit, Spectrum};
use eis_fit::fitting::{fit_circuit_with_diagnostics, FitConfig};

fn spectrum() -> Spectrum {
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let mut points = Vec::new();
    for index in 0..40 {
        let frequency = 10f64.powf(-2.0 + 5.0 * index as f64 / 39.0);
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

#[test]
fn multistart_diagnostics_expose_stable_basins() {
    let spectrum = spectrum();
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let config = FitConfig {
        multistarts: 16,
        seed: 11,
        ..FitConfig::default()
    };
    let (fit, diagnostics) =
        fit_circuit_with_diagnostics(&spectrum, &circuit, &ranges(), &config).unwrap();
    assert!(fit.converged);
    assert!(!diagnostics.basins.is_empty());
    assert_eq!(diagnostics.basin_count, diagnostics.basins.len());
    assert_eq!(diagnostics.approximate_basins, diagnostics.unique_solutions);
    assert!(diagnostics.basin_count <= diagnostics.unique_solutions);
    assert!(diagnostics.basin_threshold > 0.0);

    let mut mass = 0.0;
    let mut previous = f64::NEG_INFINITY;
    for basin in &diagnostics.basins {
        assert!(basin.starts > 0);
        assert!(basin.best_cost.is_finite());
        assert!(basin.best_cost >= previous, "basins must be cost-ordered");
        previous = basin.best_cost;
        mass += basin.mass;
    }
    assert!((mass - 1.0).abs() < 1e-9);
    assert!(diagnostics.supported_basins <= diagnostics.basins.len());
}

#[test]
fn basin_diagnostics_are_deterministic() {
    let spectrum = spectrum();
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let config = FitConfig {
        multistarts: 12,
        seed: 5,
        ..FitConfig::default()
    };
    let (_, first) = fit_circuit_with_diagnostics(&spectrum, &circuit, &ranges(), &config).unwrap();
    let (_, second) =
        fit_circuit_with_diagnostics(&spectrum, &circuit, &ranges(), &config).unwrap();
    assert_eq!(first.basins, second.basins);
    assert_eq!(first.multimodal, second.multimodal);
}

#[test]
fn basin_diagnostics_include_the_threshold_sweep() {
    let spectrum = spectrum();
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let config = FitConfig {
        multistarts: 12,
        seed: 3,
        ..FitConfig::default()
    };
    let (_, diagnostics) =
        fit_circuit_with_diagnostics(&spectrum, &circuit, &ranges(), &config).unwrap();
    assert_eq!(diagnostics.basin_sweep.len(), 5);
    assert_eq!(diagnostics.basin_sweep[0].basins, diagnostics.basin_count);
    assert!(diagnostics
        .basin_sweep
        .windows(2)
        .all(|pair| pair[0].basins >= pair[1].basins));
}
