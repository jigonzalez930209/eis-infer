//! Topology-switching bootstrap: synthetic recovery and determinism.

use eis_core::{Circuit, Spectrum};
use eis_fit::fitting::{fit_circuit, FitConfig};
use eis_fit::uncertainty::{
    topology_bootstrap, TopologyBootstrapReport, TopologyCandidate, UncertaintyConfig,
};

fn spectrum() -> Spectrum {
    let circuit: Circuit = "R0-p(R1,CPE1)".parse().unwrap();
    let params = [10.0, 100.0, 1e-3, 0.8];
    let mut points = Vec::new();
    for index in 0..60 {
        let frequency = 10f64.powf(-2.0 + 7.0 * index as f64 / 59.0);
        let z = circuit.impedance(frequency, &params);
        let noise = 0.003 * (index as f64 * 1.7).sin();
        points.push(eis_core::Point {
            frequency_hz: frequency,
            z_re: z.re * (1.0 + noise),
            z_im: z.im * (1.0 - noise),
        });
    }
    Spectrum::new(points).unwrap()
}

fn ranges() -> Vec<(f64, f64)> {
    vec![(1.0, 100.0), (10.0, 1_000.0), (1e-6, 1e-1), (0.5, 1.0)]
}

fn reference() -> (Circuit, Vec<f64>) {
    let spectrum = spectrum();
    let circuit: Circuit = "R0-p(R1,CPE1)".parse().unwrap();
    let fit = fit_circuit(
        &spectrum,
        &circuit,
        &ranges(),
        &FitConfig {
            multistarts: 32,
            ..FitConfig::default()
        },
    )
    .unwrap();
    (
        circuit,
        fit.parameters
            .iter()
            .map(|parameter| parameter.value)
            .collect(),
    )
}

fn config(samples: usize) -> UncertaintyConfig {
    UncertaintyConfig {
        bootstrap_samples: samples,
        profile_points: 0,
        sensitivities: false,
        stability_seeds: 0,
        seed: 7,
        ..UncertaintyConfig::default()
    }
}

#[test]
fn the_true_topology_wins_the_bootstrap_majority() {
    let spectrum = spectrum();
    let (circuit, nominal) = reference();
    let candidates = vec![
        TopologyCandidate {
            name: "true".to_string(),
            circuit,
            ranges: ranges(),
            nominal,
        },
        TopologyCandidate {
            name: "simple".to_string(),
            circuit: "R0-p(R1,C1)".parse().unwrap(),
            ranges: vec![(1.0, 100.0), (10.0, 1_000.0), (1e-5, 1e-1)],
            nominal: vec![10.0, 100.0, 1e-3],
        },
    ];
    let report = topology_bootstrap(&spectrum, &candidates, 0, &config(20)).unwrap();
    assert!(report.successful >= 10, "successful {}", report.successful);
    assert_eq!(report.candidates, vec!["true", "simple"]);
    let true_fraction = report.winner_fractions.get("true").copied().unwrap_or(0.0);
    let simple_fraction = report
        .winner_fractions
        .get("simple")
        .copied()
        .unwrap_or(0.0);
    assert!(
        true_fraction > simple_fraction,
        "{:?}",
        report.winner_fractions
    );
    let total: f64 = report.winner_fractions.values().sum();
    assert!((total - 1.0).abs() < 1e-12);
}

#[test]
fn the_bootstrap_is_deterministic_and_serializes() {
    let spectrum = spectrum();
    let (circuit, nominal) = reference();
    let candidates = vec![TopologyCandidate {
        name: "true".to_string(),
        circuit,
        ranges: ranges(),
        nominal,
    }];
    let first = topology_bootstrap(&spectrum, &candidates, 0, &config(8)).unwrap();
    let second = topology_bootstrap(&spectrum, &candidates, 0, &config(8)).unwrap();
    assert_eq!(first, second);
    let json = serde_json::to_string(&first).unwrap();
    let parsed: TopologyBootstrapReport = serde_json::from_str(&json).unwrap();
    assert_eq!(parsed, first);
}

#[test]
fn empty_candidates_are_rejected() {
    let spectrum = spectrum();
    assert!(topology_bootstrap(&spectrum, &[], 0, &config(4)).is_err());
}
