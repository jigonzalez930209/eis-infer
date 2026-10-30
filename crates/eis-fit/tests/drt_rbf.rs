//! TR-RBF DRT: synthetic single-arc recovery and method serialization.

use eis_core::{Circuit, Spectrum};
use eis_fit::drt::{drt, DrtConfig, DrtMethod};

fn spectrum() -> Spectrum {
    let circuit: Circuit = "R0-p(R1,C1)".parse().unwrap();
    let params = [10.0, 100.0, 1e-3];
    let mut points = Vec::new();
    for index in 0..60 {
        let frequency = 10f64.powf(-2.0 + 6.0 * index as f64 / 59.0);
        let z = circuit.impedance(frequency, &params);
        points.push(eis_core::Point {
            frequency_hz: frequency,
            z_re: z.re,
            z_im: z.im,
        });
    }
    Spectrum::new(points).unwrap()
}

#[test]
fn the_rbf_solver_recovers_the_rc_time_constant() {
    let report = drt(
        &spectrum(),
        &DrtConfig {
            method: DrtMethod::TrRbf,
            terms_per_decade: 10,
            max_terms: 100,
            ..DrtConfig::default()
        },
    )
    .unwrap();
    assert_eq!(report.method, DrtMethod::TrRbf);
    assert!(
        report.residual_rms < 0.05,
        "residual {}",
        report.residual_rms
    );
    let dominant = report
        .peaks
        .iter()
        .max_by(|left, right| left.amplitude.total_cmp(&right.amplitude))
        .expect("a peak");
    // R1 * C1 = 100 Ω * 1e-3 F = 0.1 s.
    let decades = (dominant.tau_s / 0.1).log10().abs();
    assert!(decades < 0.35, "dominant tau {} s", dominant.tau_s);
}

#[test]
fn the_method_round_trips_through_serde() {
    let config = DrtConfig {
        method: DrtMethod::TrRbf,
        ..DrtConfig::default()
    };
    let value = serde_json::to_value(&config).unwrap();
    assert_eq!(value["method"], "TrRbf");
    let parsed: DrtConfig = serde_json::from_value(value).unwrap();
    assert_eq!(parsed.method, DrtMethod::TrRbf);
}
