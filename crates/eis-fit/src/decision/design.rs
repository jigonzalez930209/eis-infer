//! Active experimental design for indistinguishable hypotheses (gate D3.2):
//! the ΔAICc evidence band, the maximum-discrepancy frequency and the
//! re-measurement directive.

use super::{Candidate, DecisionConfig, RankedCandidate};
use eis_core::Circuit;
use serde::{Deserialize, Serialize};

/// ΔAICc evidence band between the leading hypotheses (gate D3.2).
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub enum EvidenceBand {
    /// `delta AICc >= resolved_delta_aicc`: one hypothesis is accepted
    /// unambiguously (`w_1 > 0.95`).
    Resolved,
    /// `min_delta_aicc <= delta AICc < resolved_delta_aicc`: weak evidence.
    Weak,
    /// `delta AICc < min_delta_aicc`: statistically ambiguous.
    Ambiguous,
}

/// Position of the maximum-discrepancy frequency relative to the measured
/// window (gate D3.2).
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub enum DiscrepancyLocation {
    /// Below the measured window: extend the sweep toward low frequency.
    BelowWindow,
    /// Inside the window: increase the point density in the critical band.
    InsideWindow,
    /// Above the measured window: extend high frequency or check inductance.
    AboveWindow,
}

/// Active measurement directive for ambiguous hypotheses (gate D3.2).
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct FrequencyDirective {
    /// ΔAICc between the two leading usable candidates.
    pub delta_aicc: f64,
    /// Frequency of maximum complex discrepancy (Hz).
    pub frequency_hz: f64,
    /// Position of that frequency relative to the measured window.
    pub location: DiscrepancyLocation,
    /// Operator-facing directive.
    pub message: String,
}

/// Simulated responses of the top two usable, identifiable candidates over
/// the given frequencies (empty when fewer than two qualify).
fn top_two_responses(
    candidates: &[Candidate<'_>],
    ranked: &[RankedCandidate],
    frequencies: &[f64],
) -> Vec<Vec<num_complex::Complex64>> {
    ranked
        .iter()
        .filter(|entry| entry.discarded.is_none() && entry.identifiable)
        .take(2)
        .filter_map(|entry| {
            let candidate = candidates.iter().find(|c| c.name == entry.name)?;
            let circuit = entry.circuit.parse::<Circuit>().ok()?;
            let parameters = candidate
                .fit
                .parameters
                .iter()
                .map(|estimate| estimate.value)
                .collect::<Vec<_>>();
            let values = frequencies
                .iter()
                .map(|frequency| circuit.impedance(*frequency, &parameters))
                .collect::<Vec<_>>();
            Some(values)
        })
        .collect()
}

/// Frequencies where the two leading valid, identifiable hypotheses differ
/// most, sorted by decreasing impedance difference.
///
/// The candidates are simulated with their fitted parameters at every
/// measured frequency; a candidate that cannot be parsed or simulated is
/// skipped. Returns an empty vector when fewer than two usable candidates
/// exist or the frequency list is empty.
pub fn active_frequencies(
    candidates: &[Candidate<'_>],
    ranked: &[RankedCandidate],
    frequencies: &[f64],
    count: usize,
) -> Vec<f64> {
    if count == 0 || frequencies.is_empty() {
        return Vec::new();
    }
    let usable = top_two_responses(candidates, ranked, frequencies);
    if usable.len() < 2 {
        return Vec::new();
    }
    let mut differences = frequencies
        .iter()
        .enumerate()
        .map(|(index, frequency)| {
            let difference = (usable[0][index] - usable[1][index]).norm();
            (*frequency, difference)
        })
        .collect::<Vec<_>>();
    differences.sort_by(|a, b| b.1.total_cmp(&a.1));
    differences
        .into_iter()
        .take(count)
        .map(|(frequency, _)| frequency)
        .collect()
}

/// ΔAICc between the two leading usable, identifiable candidates.
pub fn top_delta_aicc(ranked: &[RankedCandidate]) -> Option<f64> {
    let usable = ranked
        .iter()
        .filter(|entry| entry.discarded.is_none() && entry.identifiable)
        .take(2)
        .collect::<Vec<_>>();
    if usable.len() < 2 {
        return None;
    }
    Some((usable[0].statistics.aicc - usable[1].statistics.aicc).abs())
}

/// Evidence band of a ΔAICc value (gate D3.2).
pub fn evidence_band(delta_aicc: f64, config: &DecisionConfig) -> EvidenceBand {
    if delta_aicc >= config.resolved_delta_aicc {
        EvidenceBand::Resolved
    } else if delta_aicc >= config.min_delta_aicc {
        EvidenceBand::Weak
    } else {
        EvidenceBand::Ambiguous
    }
}

/// Directs the next measurement when the leading hypotheses are ambiguous.
///
/// Returns `None` when fewer than two usable identifiable candidates exist or
/// the evidence is not ambiguous (`delta AICc < min_delta_aicc`). Otherwise it
/// computes the maximum complex discrepancy frequency `omega*` over the
/// measured window **extended by two decades on each side** (so a discrepancy
/// peak outside the window is detected instead of being clipped to the edge)
/// and classifies its position into the gate D3.2 directive.
pub fn frequency_directive(
    candidates: &[Candidate<'_>],
    ranked: &[RankedCandidate],
    frequencies: &[f64],
    config: &DecisionConfig,
) -> Option<FrequencyDirective> {
    let delta_aicc = top_delta_aicc(ranked)?;
    if evidence_band(delta_aicc, config) != EvidenceBand::Ambiguous || frequencies.is_empty() {
        return None;
    }
    let f_min = frequencies.iter().copied().fold(f64::INFINITY, f64::min);
    let f_max = frequencies.iter().copied().fold(0.0f64, f64::max);
    let mut grid = Vec::with_capacity(frequencies.len() + 40);
    for step in (1..=20).rev() {
        grid.push(f_min * 10f64.powf(-0.1 * step as f64));
    }
    grid.extend_from_slice(frequencies);
    for step in 1..=20 {
        grid.push(f_max * 10f64.powf(0.1 * step as f64));
    }
    let usable = top_two_responses(candidates, ranked, &grid);
    if usable.len() < 2 {
        return None;
    }
    let (frequency_hz, _) = grid
        .iter()
        .enumerate()
        .map(|(index, frequency)| (*frequency, (usable[0][index] - usable[1][index]).norm()))
        .max_by(|left, right| left.1.total_cmp(&right.1))?;
    let location = if frequency_hz < f_min {
        DiscrepancyLocation::BelowWindow
    } else if frequency_hz > f_max {
        DiscrepancyLocation::AboveWindow
    } else {
        DiscrepancyLocation::InsideWindow
    };
    let message = match location {
        DiscrepancyLocation::BelowWindow => format!(
            "the leading hypotheses are indistinguishable in the measured window; extend the measurement toward low frequency down to f = {frequency_hz:.3e} Hz"
        ),
        DiscrepancyLocation::InsideWindow => format!(
            "increase the point density to >= 15 pts/dec in the critical sub-band around f = {frequency_hz:.3e} Hz"
        ),
        DiscrepancyLocation::AboveWindow => format!(
            "extend the measurement toward high frequency or verify parasitic inductive effects (discrepancy above f = {frequency_hz:.3e} Hz)"
        ),
    };
    Some(FrequencyDirective {
        delta_aicc,
        frequency_hz,
        location,
        message,
    })
}
