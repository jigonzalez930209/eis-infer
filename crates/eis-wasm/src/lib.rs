//! The WASM surface of the workspace, for the D4.2 annotation app.
//!
//! Two calls, both JSON in / JSON out so the JavaScript side stays thin:
//!
//! - [`parse_circuit`] — the circuit DSL's verdict (the same grammar and the
//!   same canonical signature the pipeline uses);
//! - [`fit`] — the production fitting path on a measured spectrum: the
//!   data-derived boxes from the DRT (`eis_fit::fitting::data_ranges`), the
//!   two-phase multistart (1 024 starts by default) and the fitted curve.
//!
//! The app never runs the candidate generator: the engine's top-5 comes from
//! a recorded pipeline run supplied by the host application (the expert-annotation
//! benchmark is not part of this repository), so the
//! browser only *fits a circuit the user chose* — the same computation the
//! pipeline performs for every candidate, with the same configuration.
#![forbid(unsafe_code)]

use eis_core::{Circuit, Spectrum};
use eis_fit::drt::{drt, DrtConfig};
use eis_fit::fitting::{data_ranges, fit_circuit, FitConfig};
use serde::{Deserialize, Serialize};
use wasm_bindgen::prelude::*;

/// The production multistart count (`candidates::baseline_fit_config`).
const DEFAULT_MULTISTARTS: usize = 1024;
/// The production evaluation budget (`candidates::baseline_fit_config`).
const DEFAULT_EVALUATIONS: usize = 100_000;
/// The production seed (`FitConfig::default`).
const DEFAULT_SEED: u64 = 42;

fn default_multistarts() -> usize {
    DEFAULT_MULTISTARTS
}
fn default_evaluations() -> usize {
    DEFAULT_EVALUATIONS
}
fn default_seed() -> u64 {
    DEFAULT_SEED
}

/// The circuit DSL's verdict.
#[derive(Serialize)]
struct CircuitVerdict {
    ok: bool,
    error: Option<String>,
    /// The depth-first parameter count (0 when the parse failed).
    parameters: usize,
    /// The physical equivalence signature (`eis_core::equivalence_signature`).
    signature: String,
    /// The canonical code (the parsed node's display form).
    code: String,
    /// The circuit uses an extended distributed element (`Wog`, `Wsg`, `Gf`,
    /// `Gs`, `Wsph`); `fit` needs `extended_diffusion: true` for it.
    extended: bool,
    /// The parameter names in the order `fit` and `simulate` expect them:
    /// `R1`, `CPE1.Q`, `CPE1.n`, ... (empty when the parse failed).
    parameter_names: Vec<String>,
}

/// The parameter names of `circuit`, in the depth-first order of its values:
/// one entry per free parameter, `<element>` for a one-parameter element and
/// `<element>.<suffix>` otherwise.
fn parameter_names(circuit: &Circuit) -> Vec<String> {
    circuit
        .elements()
        .into_iter()
        .flat_map(|element| {
            element
                .kind
                .parameter_suffixes()
                .iter()
                .map(|suffix| {
                    if suffix.is_empty() {
                        element.name.clone()
                    } else {
                        format!("{}.{suffix}", element.name)
                    }
                })
                .collect::<Vec<_>>()
        })
        .collect()
}

/// Parses a circuit code and reports its parameter count and signature.
///
/// Returns a JSON [`CircuitVerdict`]; an invalid code is a verdict with
/// `ok: false`, not a thrown error, so the UI can show it inline.
#[wasm_bindgen]
pub fn parse_circuit(code: &str) -> String {
    let trimmed = code.trim();
    let verdict = match trimmed.parse::<Circuit>() {
        Ok(circuit) => CircuitVerdict {
            ok: true,
            error: None,
            parameters: circuit.param_count(),
            signature: eis_core::equivalence_signature(&circuit.root),
            code: circuit.root.to_string(),
            extended: circuit.uses_extended_elements(),
            parameter_names: parameter_names(&circuit),
        },
        Err(error) => CircuitVerdict {
            ok: false,
            error: Some(format!("{error}")),
            parameters: 0,
            signature: String::new(),
            code: String::new(),
            extended: false,
            parameter_names: Vec::new(),
        },
    };
    serde_json::to_string(&verdict).unwrap_or_else(|_| "{\"ok\":false}".to_string())
}

/// The fit request the app sends.
#[derive(Deserialize)]
struct FitRequest {
    frequencies: Vec<f64>,
    z_re: Vec<f64>,
    z_im: Vec<f64>,
    circuit: String,
    #[serde(default = "default_multistarts")]
    multistarts: usize,
    #[serde(default = "default_evaluations")]
    max_evaluations: usize,
    #[serde(default = "default_seed")]
    seed: u64,
    /// Allow the extended distributed elements (`Wog`, `Wsg`, `Gf`, `Gs`,
    /// `Wsph`); off by default, like the engine.
    #[serde(default)]
    extended_diffusion: bool,
}

/// One fitted parameter.
#[derive(Serialize)]
struct Parameter {
    name: String,
    value: f64,
    std_error: Option<f64>,
    identifiable: bool,
    at_bound: bool,
}

/// The fitted curve at the measured frequencies.
#[derive(Serialize)]
struct CurvePoint {
    frequency_hz: f64,
    z_re: f64,
    z_im: f64,
}

/// One residual of the fit.
#[derive(Serialize)]
struct Residual {
    frequency_hz: f64,
    relative: f64,
}

/// The fit response.
#[derive(Serialize)]
struct FitResponse {
    ok: bool,
    error: Option<String>,
    circuit: String,
    parameters: Vec<Parameter>,
    converged: bool,
    stalled: bool,
    iterations: usize,
    evaluations: usize,
    relative_rmse: f64,
    rss: f64,
    /// The fitted response at the measured frequencies (residuals, tooltips).
    simulated: Vec<CurvePoint>,
    /// The fitted response on a dense log-spaced grid, for drawing the
    /// Nyquist/Bode curves between the measured frequencies.
    curve: Vec<CurvePoint>,
    /// The modulus-relative residual per measured point.
    residuals: Vec<Residual>,
    warnings: Vec<String>,
    /// The data-derived boxes, so the UI can show them.
    ranges: Vec<(f64, f64)>,
}

fn failure(error: String) -> String {
    serde_json::to_string(&FitResponse {
        ok: false,
        error: Some(error),
        circuit: String::new(),
        parameters: Vec::new(),
        converged: false,
        stalled: false,
        iterations: 0,
        evaluations: 0,
        relative_rmse: f64::NAN,
        rss: f64::NAN,
        simulated: Vec::new(),
        curve: Vec::new(),
        residuals: Vec::new(),
        warnings: Vec::new(),
        ranges: Vec::new(),
    })
    .unwrap_or_else(|_| "{\"ok\":false,\"error\":\"serialization failed\"}".to_string())
}

/// The simulate request: a circuit, its parameter values in the order of
/// `parameter_names` and the frequencies to evaluate.
#[derive(Deserialize)]
struct SimulateRequest {
    circuit: String,
    parameters: Vec<f64>,
    frequencies: Vec<f64>,
    #[serde(default)]
    extended_diffusion: bool,
}

/// The simulate response: the impedance at each requested frequency.
#[derive(Serialize)]
struct SimulateResponse {
    ok: bool,
    error: Option<String>,
    parameter_names: Vec<String>,
    z: Vec<CurvePoint>,
}

fn simulate_failure(error: String) -> String {
    serde_json::to_string(&SimulateResponse {
        ok: false,
        error: Some(error),
        parameter_names: Vec::new(),
        z: Vec::new(),
    })
    .unwrap_or_else(|_| "{\"ok\":false,\"error\":\"serialization failed\"}".to_string())
}

/// Evaluates the impedance of `circuit` with the given parameter values at
/// each frequency: the forward model, with no measurement and no delay.
///
/// Parameters are the values of `parameter_names` in order. Frequencies must
/// be finite and positive.
#[wasm_bindgen]
pub fn simulate(request_json: &str) -> String {
    let request: SimulateRequest = match serde_json::from_str(request_json) {
        Ok(request) => request,
        Err(error) => return simulate_failure(format!("invalid request: {error}")),
    };
    let circuit: Circuit = match request.circuit.trim().parse() {
        Ok(circuit) => circuit,
        Err(error) => return simulate_failure(format!("invalid circuit: {error}")),
    };
    if circuit.uses_extended_elements() && !request.extended_diffusion {
        return simulate_failure(
            "the circuit uses an extended diffusion element (Wog, Wsg, Gf, Gs, Wsph); \
             set `extended_diffusion: true`"
                .to_string(),
        );
    }
    if request.parameters.len() != circuit.param_count() {
        return simulate_failure(format!(
            "the circuit has {} parameters, {} values were given",
            circuit.param_count(),
            request.parameters.len()
        ));
    }
    if request.parameters.iter().any(|value| !value.is_finite()) {
        return simulate_failure("every parameter must be a finite number".to_string());
    }
    if request
        .frequencies
        .iter()
        .any(|f| !f.is_finite() || *f <= 0.0)
    {
        return simulate_failure("every frequency must be finite and positive".to_string());
    }
    let z = circuit
        .simulate(&request.frequencies, &request.parameters)
        .into_iter()
        .zip(&request.frequencies)
        .map(|(impedance, &frequency_hz)| CurvePoint {
            frequency_hz,
            z_re: impedance.re,
            z_im: impedance.im,
        })
        .collect();
    serde_json::to_string(&SimulateResponse {
        ok: true,
        error: None,
        parameter_names: parameter_names(&circuit),
        z,
    })
    .unwrap_or_else(|_| simulate_failure("serialization failed".to_string()))
}

/// Fits `circuit` to the measured spectrum and returns the fitted curve.
///
/// The path is the production one: the DRT's in-band peaks derive the
/// parameter boxes, the first guess is the boxes' geometric mean, and the
/// multistart runs the two-phase screening/refinement of the design notes
/// with `multistarts` starts (1 024 by default).
#[wasm_bindgen]
pub fn fit(request_json: &str) -> String {
    let request: FitRequest = match serde_json::from_str(request_json) {
        Ok(request) => request,
        Err(error) => return failure(format!("invalid request: {error}")),
    };
    if request.frequencies.len() != request.z_re.len()
        || request.frequencies.len() != request.z_im.len()
    {
        return failure("the frequency and impedance arrays must have the same length".to_string());
    }
    if request.frequencies.len() < 3 {
        return failure("the spectrum needs at least three points".to_string());
    }
    let circuit: Circuit = match request.circuit.trim().parse() {
        Ok(circuit) => circuit,
        Err(error) => return failure(format!("invalid circuit: {error}")),
    };
    if circuit.uses_extended_elements() && !request.extended_diffusion {
        return failure(
            "the circuit uses an extended diffusion element (Wog, Wsg, Gf, Gs, Wsph); \
             set `extended_diffusion: true`"
                .to_string(),
        );
    }
    let points: Vec<eis_core::Point> = (0..request.frequencies.len())
        .map(|index| eis_core::Point {
            frequency_hz: request.frequencies[index],
            z_re: request.z_re[index],
            z_im: request.z_im[index],
        })
        .collect();
    let spectrum = match Spectrum::new(points) {
        Ok(spectrum) => spectrum,
        Err(error) => return failure(format!("invalid spectrum: {error}")),
    };
    let drt_report = match drt(&spectrum, &DrtConfig::default()) {
        Ok(report) => report,
        Err(error) => return failure(format!("the DRT failed: {error}")),
    };
    let ranges = data_ranges(&circuit, &spectrum, &drt_report);
    if ranges.len() != circuit.param_count() {
        return failure("the circuit's parameter count does not match the boxes".to_string());
    }
    let guess = ranges
        .iter()
        .map(|(lo, hi)| (lo * hi).sqrt())
        .collect::<Vec<_>>();
    let Ok(initial) = eis_core::ParameterOrder::bind(&circuit, guess) else {
        return failure("the initial guess does not bind to the circuit".to_string());
    };
    let config = FitConfig {
        multistarts: request.multistarts.max(1),
        max_evaluations: request.max_evaluations.max(1),
        seed: request.seed,
        initial_guesses: vec![initial],
        ..FitConfig::default()
    };
    let result = match fit_circuit(&spectrum, &circuit, &ranges, &config) {
        Ok(result) => result,
        Err(error) => return failure(format!("the fit failed: {error}")),
    };
    let values = result
        .parameters
        .iter()
        .map(|parameter| parameter.value)
        .collect::<Vec<_>>();
    let frequencies = request.frequencies.clone();
    let simulated = circuit
        .simulate(&frequencies, &values)
        .into_iter()
        .zip(&frequencies)
        .map(|(impedance, &frequency_hz)| CurvePoint {
            frequency_hz,
            z_re: impedance.re,
            z_im: impedance.im,
        })
        .collect();
    // A dense log-spaced grid between the measured ends; 256 segments keep
    // the Nyquist arc smooth without a visible polyline at typical plot sizes.
    let (mut low, mut high) = (f64::INFINITY, 0.0_f64);
    for &frequency in &frequencies {
        low = low.min(frequency);
        high = high.max(frequency);
    }
    let dense: Vec<f64> = if low > 0.0 && high > low {
        (0..=256)
            .map(|step| {
                let t = step as f64 / 256.0;
                (low.ln() + t * (high.ln() - low.ln())).exp()
            })
            .collect()
    } else {
        frequencies.clone()
    };
    let curve = circuit
        .simulate(&dense, &values)
        .into_iter()
        .zip(&dense)
        .map(|(impedance, &frequency_hz)| CurvePoint {
            frequency_hz,
            z_re: impedance.re,
            z_im: impedance.im,
        })
        .collect();
    let residuals = result
        .residuals
        .iter()
        .map(|residual| Residual {
            frequency_hz: residual.frequency_hz,
            relative: residual.relative,
        })
        .collect();
    let response = FitResponse {
        ok: true,
        error: None,
        circuit: result.circuit.clone(),
        parameters: result
            .parameters
            .iter()
            .map(|parameter| Parameter {
                name: parameter.name.clone(),
                value: parameter.value,
                std_error: parameter.std_error,
                identifiable: parameter.identifiable,
                at_bound: parameter.at_bound,
            })
            .collect(),
        converged: result.converged,
        stalled: result.stalled,
        iterations: result.iterations,
        evaluations: result.evaluations,
        relative_rmse: result.relative_rmse,
        rss: result.rss,
        simulated,
        curve,
        residuals,
        warnings: result.warnings.clone(),
        ranges,
    };
    serde_json::to_string(&response).unwrap_or_else(|error| failure(format!("{error}")))
}
