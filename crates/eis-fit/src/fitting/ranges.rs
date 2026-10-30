//! The data-derived parameter boxes of a circuit, from the measurement and
//! the DRT's in-band evidence.
//!
//! The fitting engine needs a box per parameter; the boxes are derived from
//! the spectrum's scales ([`eis_core::DataScale`]) and the relaxation blocks
//! the DRT resolved **inside the measured band**. The function lives here,
//! beside the DRT, because both the production pipeline
//! (`eis-pipeline::candidates`) and the WASM surface (`eis-wasm`) must apply
//! exactly the same heuristic — a second copy would let the app and the
//! engine drift apart.

use crate::drt::DrtReport;
use eis_core::{Circuit, DataScale, Spectrum};

/// The parameter ranges of `circuit` for `spectrum`, in depth-first order.
///
/// The DRT's peaks are taken **inside the band** (a relaxation outside it is
/// the tail the measurement cannot see, the design notes) and turned
/// into `(tau_s, contribution_ohms)`; the scale's unresolved-block seed
/// covers the blocks the DRT did not resolve.
pub fn data_ranges(circuit: &Circuit, spectrum: &Spectrum, drt: &DrtReport) -> Vec<(f64, f64)> {
    let scale = DataScale::from_spectrum(spectrum);
    let mut peaks: Vec<(f64, f64)> = drt
        .in_band_peaks(scale.tau_min, scale.tau_max)
        .into_iter()
        .map(|peak| {
            (
                peak.tau_s,
                (peak.amplitude * peak.width_decades * std::f64::consts::LN_10).max(1e-12),
            )
        })
        .collect();
    peaks.sort_by(|a, b| a.0.total_cmp(&b.0));
    scale.parameter_ranges(circuit, &peaks)
}
