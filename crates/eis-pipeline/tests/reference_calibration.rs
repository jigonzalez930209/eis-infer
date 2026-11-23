//! Integration tests for the reference-standard calibration state.

use eis_pipeline::report::model::analysis::DecisionState;
use eis_pipeline::{analyze_path, AnalysisConfig, AnalysisMode};
use std::path::PathBuf;

fn spectrum() -> PathBuf {
    PathBuf::from(env!("CARGO_MANIFEST_DIR")).join("../../reproduction/data/spectrum-02.csv")
}

#[test]
fn a_required_calibration_without_a_fixture_is_not_identifiable() {
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    config.require_calibration = true;
    let report = analyze_path(spectrum(), &config).expect("analysis");
    let calibration = report.calibration.as_ref().expect("calibration evidence");
    assert!(!calibration.identifiable);
    assert_eq!(calibration.reason, "no_fixture");
    assert_eq!(
        report
            .schema()
            .model_set_decision
            .expect("model-set decision")
            .state,
        DecisionState::CalibrationNotIdentifiable
    );
}

#[test]
fn a_fixture_is_applied_and_the_state_is_not_calibration_blocked() {
    let mut config = AnalysisConfig::for_mode(AnalysisMode::Quick);
    let fixture = std::env::temp_dir().join(format!("eis-fixture-{}.json", std::process::id()));
    std::fs::write(
        &fixture,
        r#"{"gain_re":1.0,"gain_im":0.0,"inductance_h":0.0,"capacitance_f":0.0}"#,
    )
    .expect("fixture");
    config.calibration = Some(fixture.clone());
    config.require_calibration = true;
    let report = analyze_path(spectrum(), &config).expect("analysis");
    let calibration = report.calibration.as_ref().expect("calibration evidence");
    assert!(calibration.identifiable);
    assert_eq!(calibration.reason, "applied");
    assert_eq!(calibration.gain_re, Some(1.0));
    assert_ne!(
        report
            .schema()
            .model_set_decision
            .expect("model-set decision")
            .state,
        DecisionState::CalibrationNotIdentifiable
    );
    let _ = std::fs::remove_file(fixture);
}
