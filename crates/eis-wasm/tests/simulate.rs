//! Native tests of the forward model exposed to the playground.

use serde_json::Value;

fn call(request: Value) -> Value {
    serde_json::from_str(&eis_wasm::simulate(&request.to_string())).unwrap()
}

#[test]
fn parameter_names_follow_the_value_order() {
    let verdict: Value =
        serde_json::from_str(&eis_wasm::parse_circuit("R0-p(R1,CPE1)-Wo2")).unwrap();
    let names: Vec<&str> = verdict["parameter_names"]
        .as_array()
        .unwrap()
        .iter()
        .map(|name| name.as_str().unwrap())
        .collect();
    assert_eq!(names, ["R0", "R1", "CPE1.Q", "CPE1.n", "Wo2.R", "Wo2.tau"]);
}

#[test]
fn resistor_only_circuit_is_real_at_every_frequency() {
    let response = call(serde_json::json!({
        "circuit": "R0",
        "parameters": [42.0],
        "frequencies": [1.0, 1e3, 1e6],
    }));
    assert_eq!(response["ok"], true);
    for point in response["z"].as_array().unwrap() {
        assert!((point["z_re"].as_f64().unwrap() - 42.0).abs() < 1e-12);
        assert!(point["z_im"].as_f64().unwrap().abs() < 1e-12);
    }
}

#[test]
fn rc_arc_peaks_at_its_time_constant() {
    // R ∥ C with R = 100 Ω and C = 1e-5 F: τ = RC = 1e-3 s, peak at f = 1/(2πτ).
    let f_peak = 1.0 / (std::f64::consts::TAU * 1e-3);
    let response = call(serde_json::json!({
        "circuit": "p(R1,C1)",
        "parameters": [100.0, 1e-5],
        "frequencies": [f_peak],
    }));
    let z = &response["z"][0];
    assert!((z["z_re"].as_f64().unwrap() - 50.0).abs() < 1e-6);
    assert!((z["z_im"].as_f64().unwrap() + 50.0).abs() < 1e-6);
}

#[test]
fn bad_requests_are_reported_not_thrown() {
    let short = call(serde_json::json!({
        "circuit": "R0-p(R1,C1)", "parameters": [1.0], "frequencies": [1.0],
    }));
    assert_eq!(short["ok"], false);
    assert!(short["error"].as_str().unwrap().contains("parameters"));

    let negative = call(serde_json::json!({
        "circuit": "R0", "parameters": [1.0], "frequencies": [-1.0],
    }));
    assert_eq!(negative["ok"], false);

    let garbage: Value = serde_json::from_str(&eis_wasm::simulate("not json")).unwrap();
    assert_eq!(garbage["ok"], false);
}
