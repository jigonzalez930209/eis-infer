//! Native Python extension of the EIS-Infer engine.
//!
//! The module `eis_infer._eis_infer` runs the same pipeline as `eis analyze`
//! in-process and returns the result as one JSON document, so the Python layer
//! has no subprocess, no temporary directory and no second parser.

#![forbid(unsafe_code)]

mod run;

use pyo3::exceptions::{PyRuntimeError, PyValueError};
use pyo3::prelude::*;
use run::Options;

fn options(
    mode: &str,
    multistarts: Option<usize>,
    seed: Option<u64>,
    extended_diffusion: bool,
) -> PyResult<Options> {
    Options::new(mode, multistarts, seed, extended_diffusion)
        .map_err(|error| PyValueError::new_err(error.to_string()))
}

/// Analyses a spectrum given as arrays.
///
/// Frequencies in Hz, impedance in ohms with capacitive arcs at `Z'' < 0`.
/// Returns a JSON string with `report`, `spectrum` and `curves`.
/// `extended_diffusion` enables the extended distributed elements (`Wog`,
/// `Wsg`, `Gf`, `Gs`, `Wsph`).
#[pyfunction]
#[pyo3(signature = (frequency_hz, z_re, z_im, mode = "quick", multistarts = None, seed = None, extended_diffusion = false))]
// The arguments are the Python keyword signature (the public API).
#[allow(clippy::too_many_arguments)]
fn analyze_arrays(
    py: Python<'_>,
    frequency_hz: Vec<f64>,
    z_re: Vec<f64>,
    z_im: Vec<f64>,
    mode: &str,
    multistarts: Option<usize>,
    seed: Option<u64>,
    extended_diffusion: bool,
) -> PyResult<String> {
    let options = options(mode, multistarts, seed, extended_diffusion)?;
    if frequency_hz.len() != z_re.len() || frequency_hz.len() != z_im.len() {
        return Err(PyValueError::new_err(
            "frequency_hz, z_re and z_im must have the same length",
        ));
    }
    py.detach(|| run::from_arrays(&frequency_hz, &z_re, &z_im, &options))
        .map_err(|error| PyRuntimeError::new_err(format!("{error:#}")))
}

/// Analyses a CSV or instrument export. Same return value as `analyze_arrays`.
#[pyfunction]
#[pyo3(signature = (path, mode = "quick", multistarts = None, seed = None, extended_diffusion = false))]
fn analyze_file(
    py: Python<'_>,
    path: &str,
    mode: &str,
    multistarts: Option<usize>,
    seed: Option<u64>,
    extended_diffusion: bool,
) -> PyResult<String> {
    let options = options(mode, multistarts, seed, extended_diffusion)?;
    py.detach(|| run::from_file(path, &options))
        .map_err(|error| PyRuntimeError::new_err(format!("{error:#}")))
}

/// Version of the native engine.
#[pyfunction]
fn engine_version() -> &'static str {
    env!("CARGO_PKG_VERSION")
}

#[pymodule]
fn _eis_infer(module: &Bound<'_, PyModule>) -> PyResult<()> {
    module.add_function(wrap_pyfunction!(analyze_arrays, module)?)?;
    module.add_function(wrap_pyfunction!(analyze_file, module)?)?;
    module.add_function(wrap_pyfunction!(engine_version, module)?)?;
    Ok(())
}
