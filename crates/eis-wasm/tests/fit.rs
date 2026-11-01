//! Native integration tests of the WASM surface.
//!
//! `wasm-bindgen` compiles to plain functions on the host, so the same
//! `parse_circuit` / `fit` entry points the browser calls can be exercised
//! here with the production fitting path.

use eis_core::Circuit;
use serde_json::Value;

/// A log-spaced frequency grid covering the app's typical band.
fn frequencies(count: usize) -> Vec<f64> {
    (0..count)
        .map(|index| 10f64.powf(-2.0 + 6.0 * index as f64 / (count - 1) as f64))
        .collect()
}

#[test]
fn parse_circuit_reports_parameters_and_signature() {
    let verdict: Value = serde_json::from_str(&eis_wasm::parse_circuit("R0-p(R1,CPE1)")).unwrap();
    assert_eq!(verdict["ok"], true);
    assert_eq!(verdict["parameters"], 4);
    assert!(verdict["signature"].as_str().unwrap().contains("s(R"));

    let broken: Value = serde_json::from_str(&eis_wasm::parse_circuit("R0-p(R1,)")).unwrap();
    assert_eq!(broken["ok"], false);
    assert!(!broken["error"].as_str().unwrap().is_empty());
}

#[test]
fn fit_recovers_a_synthetic_two_arc_spectrum() {
    let circuit: Circuit = "R0-p(R1,CPE1)-p(R2,CPE2)".parse().unwrap();
    let truth = [12.0, 40.0, 2.0e-4, 0.88, 90.0, 5.0e-3, 0.74];
    let grid = frequencies(60);
    let impedance = circuit.simulate(&grid, &truth);

    let request = serde_json::json!({
        "frequencies": grid,
        "z_re": impedance.iter().map(|z| z.re).collect::<Vec<_>>(),
        "z_im": impedance.iter().map(|z| z.im).collect::<Vec<_>>(),
        "circuit": "R0-p(R1,CPE1)-p(R2,CPE2)",
        "multistarts": 16,
        "max_evaluations": 20_000,
    });
    let started = std::time::Instant::now();
    let response: Value = serde_json::from_str(&eis_wasm::fit(&request.to_string())).unwrap();
    let elapsed = started.elapsed();

    assert_eq!(response["ok"], true, "{}", response["error"]);
    let rmse = response["relative_rmse"].as_f64().unwrap();
    assert!(rmse < 1e-6, "relative RMSE {rmse} too high");
    assert!(!response["simulated"].as_array().unwrap().is_empty());
    assert_eq!(response["curve"].as_array().unwrap().len(), 257);
    assert!(elapsed.as_secs_f64() < 30.0, "native fit took {elapsed:?}");
    println!("16-start native fit: {elapsed:?}");
}

#[test]
fn fit_reports_the_startup_error_of_a_bad_circuit() {
    let request = serde_json::json!({
        "frequencies": [1.0, 10.0, 100.0],
        "z_re": [1.0, 1.0, 1.0],
        "z_im": [-1.0, -1.0, -1.0],
        "circuit": "R0-p(",
    });
    let response: Value = serde_json::from_str(&eis_wasm::fit(&request.to_string())).unwrap();
    assert_eq!(response["ok"], false);
}

#[test]
fn the_extended_elements_need_the_flag() {
    let verdict: Value =
        serde_json::from_str(&eis_wasm::parse_circuit("R0-p(R1,CPE1)-Wog1")).unwrap();
    assert_eq!(verdict["ok"], true);
    assert_eq!(verdict["extended"], true);
    let classical: Value = serde_json::from_str(&eis_wasm::parse_circuit("R0-Wo1")).unwrap();
    assert_eq!(classical["extended"], false);

    let circuit: Circuit = "R0-Wog1".parse().unwrap();
    let grid = frequencies(40);
    let impedance = circuit.simulate(&grid, &[5.0, 80.0, 0.1, 0.45]);
    let mut request = serde_json::json!({
        "frequencies": grid,
        "z_re": impedance.iter().map(|z| z.re).collect::<Vec<_>>(),
        "z_im": impedance.iter().map(|z| z.im).collect::<Vec<_>>(),
        "circuit": "R0-Wog1",
        "multistarts": 8,
        "max_evaluations": 5_000,
    });
    let refused: Value = serde_json::from_str(&eis_wasm::fit(&request.to_string())).unwrap();
    assert_eq!(refused["ok"], false);
    assert!(refused["error"].as_str().unwrap().contains("extended"));
    request["extended_diffusion"] = Value::Bool(true);
    let fitted: Value = serde_json::from_str(&eis_wasm::fit(&request.to_string())).unwrap();
    assert_eq!(fitted["ok"], true, "{}", fitted["error"]);
}
