//! Graduated decision rules based on the ranked candidates.
//!
//! Instead of the binary `selected`/`abstain` outcome, the analysis reports a
//! [`DecisionStatus`]: `Valid` (excellent fit, identifiable parameters and
//! separation), `Qualified` (the model captures the shape but explicit
//! warnings are reported, for example statistically tied hypotheses) or
//! `Rejected` (severe fit or identifiability failure). When the evidence is
//! tied, [`active_frequencies`] proposes the measurement frequencies where the
//! two leading hypotheses differ most.

use crate::stats::{Candidate, RankedCandidate};
use eis_core::Circuit;
use serde::{Deserialize, Serialize};

/// Decision thresholds.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct DecisionConfig {
    /// Minimum AICc difference between the best two candidates.
    pub min_delta_aicc: f64,
    /// AICc difference above which the leading hypothesis is accepted
    /// unambiguously (gate D3.2: `delta AICc >= 6.0`, `w_1 > 0.95`).
    #[serde(default = "default_resolved_delta_aicc")]
    pub resolved_delta_aicc: f64,
    /// Maximum relative RMSE accepted for the best candidate.
    pub max_relative_rmse: f64,
    /// Relative RMSE above which a selected candidate is reported as marginal.
    #[serde(default = "default_warn_relative_rmse")]
    pub warn_relative_rmse: f64,
    /// Factor of the spectrum's noise scale within which a fit is acceptable
    /// even above `max_relative_rmse`.
    #[serde(default = "default_noise_factor")]
    pub noise_factor: f64,
    /// ΔAICc window of the parsimony tie-break: within it, the *simplest*
    /// candidate is promoted over the AICc winner.
    ///
    /// The window is the **selection policy** in one number: it says how
    /// much fit improvement a richer topology must earn to become the
    /// answer. The Akaike convention (2.0) treats models within two AICc
    /// units as indistinguishable; the shipped value is 8.0, measured on the
    /// development banks. A wider window answers with the most parsimonious
    /// model the measurement cannot separate from the best one.
    #[serde(default = "default_parsimony_delta_aicc")]
    pub parsimony_delta_aicc: f64,
}

fn default_noise_factor() -> f64 {
    1.3
}

/// Default ΔAICc window of the parsimony tie-break.
///
/// The Akaike convention (2.0) says that two models within two units of
/// each other are not separated by the evidence. The shipped value of 8.0
/// comes from the retired D4.2 proxy campaign (2026-10-20), whose functional
/// recall was 41.0 % at a window of 0, 43.0 % at 2 and 48.0 % at 8; the
/// "8–16 plateau" in that record was an extrapolation, not a measured
/// production curve. On the 2,969 production reports the functional rate
/// falls monotonically with the window (98.1 % at 0, 96.7 % at 8, 92.6 % at
/// 16) and there is no plateau. The value stays at 8.0 because it is the
/// shipped policy; the curve is reported in `paper/tables/final/` and in
/// the supplement (S7), not hidden behind this comment.
fn default_parsimony_delta_aicc() -> f64 {
    DEFAULT_PARSIMONY_DELTA_AICC
}

/// The shipped ΔAICc window of the parsimony tie-break.
pub const DEFAULT_PARSIMONY_DELTA_AICC: f64 = 8.0;

fn default_resolved_delta_aicc() -> f64 {
    6.0
}

fn default_warn_relative_rmse() -> f64 {
    0.05
}

impl Default for DecisionConfig {
    fn default() -> Self {
        Self {
            min_delta_aicc: 2.0,
            resolved_delta_aicc: default_resolved_delta_aicc(),
            max_relative_rmse: 0.1,
            warn_relative_rmse: default_warn_relative_rmse(),
            noise_factor: default_noise_factor(),
            parsimony_delta_aicc: default_parsimony_delta_aicc(),
        }
    }
}

/// The maximum relative RMSE a selection may have and still be acceptable.
///
/// A fit within `noise_factor × noise_scale` of the measurement's noise
/// level is acceptable even above `max_relative_rmse`; the allowance only
/// ever *raises* the threshold. Without a usable noise scale the fixed
/// threshold stands.
///
/// The function is the single source of the threshold: the decision and the
/// hypothesis table must agree on what "inside the noise" means, or the
/// physical non-inferiority rule would apply a
/// different bar than the decision it qualifies.
pub fn effective_max_relative_rmse(config: &DecisionConfig, noise_scale: Option<f64>) -> f64 {
    match noise_scale {
        Some(noise) if noise.is_finite() && noise > 0.0 => {
            config.max_relative_rmse.max(config.noise_factor * noise)
        }
        _ => config.max_relative_rmse,
    }
}

/// Graduated decision status.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub enum DecisionStatus {
    /// Excellent fit, fully identifiable parameters and separated hypotheses.
    Valid,
    /// The model captures the spectrum shape but explicit warnings are
    /// reported (marginal fit, tied hypotheses, skipped AICc winner).
    Qualified,
    /// Severe failure: no convergent, identifiable candidate with an
    /// acceptable fit.
    Rejected,
}

/// Outcome of the abstention analysis.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Decision {
    /// Graduated status.
    pub status: DecisionStatus,
    /// Legacy binary flag: `true` exactly when the status is `Rejected`.
    pub abstain: bool,
    pub reason: Option<String>,
    /// Name of the selected candidate when the system does not abstain.
    pub selected: Option<String>,
    /// Circuit code of the selected candidate.
    ///
    /// Names are not unique in the candidate pool (the ML taxonomy and the
    /// heuristics share names), so the pipeline resolves the selected
    /// *model* by its circuit code: without it, the report could announce
    /// one model and the uncertainty analysis could run on another.
    #[serde(default)]
    pub selected_circuit: Option<String>,
    pub recommended_actions: Vec<String>,
    /// Explicit metrological warnings of a `Qualified` decision.
    #[serde(default)]
    pub warnings: Vec<String>,
    /// Shortlist members that are structural variants of the selected
    /// candidate (same [`eis_core::equivalence_signature`]: `C`/`CPE`
    /// capacitive, `W`/`Wo`/`Ws`/`Gerischer` diffusion). The ranking stays
    /// fit-quality-first; this field tells the reader that the top-1 label
    /// is one member of a class the data cannot separate
    /// (`docs/DATA.md`).
    #[serde(default)]
    pub equivalent_variants: Vec<String>,
    /// Frequencies (Hz) where the two leading hypotheses differ most; filled
    /// for tied evidence (`Qualified`).
    #[serde(default)]
    pub active_frequencies: Vec<f64>,
    /// Evidence band of the top ΔAICc (gate D3.2), when two usable
    /// identifiable candidates exist.
    #[serde(default)]
    pub evidence_band: Option<EvidenceBand>,
    /// Next-measurement directive when the two leading hypotheses are
    /// statistically indistinguishable (gate D3.2).
    #[serde(default)]
    pub frequency_directive: Option<FrequencyDirective>,
    /// The hypothesis table: every fitted candidate with its evidence
    /// (ΔAICc, Akaike weight, identifiability and the impedance discrepancy
    /// against the selected model). A candidate whose discrepancy stays below
    /// the selection's own residual is *indistinguishable* — the measurement
    /// cannot separate the two, so the choice between them is a convention.
    #[serde(default)]
    pub hypotheses: Vec<Hypothesis>,
}

/// Applies the graduated decision rules to a ranking.
///
/// Rules: no valid candidate, all candidates non-identifiable or a best
/// identifiable fit too poor produce `Rejected`; a fit within the acceptance
/// threshold but with marginal quality, a skipped non-identifiable AICc
/// winner or statistically tied hypotheses produces `Qualified`; otherwise
/// `Valid`. Non-identifiable candidates are skipped when an identifiable one
/// exists; external evidence (quality control, Lin-KK, OOD) must be combined
/// by the caller.
pub fn decide(ranked: &[RankedCandidate], config: &DecisionConfig) -> Decision {
    decide_with_noise(ranked, config, None)
}

/// Like [`decide`] with the spectrum's noise scale (the Lin-KK high-band
/// residual, in the same modulus-relative units as `relative_rmse`).
///
/// A fit within `noise_factor × noise_scale` of the best identifiable
/// candidate is acceptable even above `max_relative_rmse`: the residual is
/// at the measurement's noise level, which the fixed threshold misreads on
/// absolute-noise banks. The allowance only ever
/// *raises* the threshold.
pub fn decide_with_noise(
    ranked: &[RankedCandidate],
    config: &DecisionConfig,
    noise_scale: Option<f64>,
) -> Decision {
    let effective_max = effective_max_relative_rmse(config, noise_scale);
    let valid = ranked
        .iter()
        .filter(|candidate| candidate.discarded.is_none())
        .collect::<Vec<_>>();
    if valid.is_empty() {
        return rejected(
            "no convergent candidate",
            &[
                "review data quality and consistency",
                "extend the frequency range",
                "collect replicates",
            ],
        );
    }
    let identifiable = valid
        .iter()
        .copied()
        .filter(|candidate| candidate.identifiable)
        .collect::<Vec<_>>();
    if identifiable.is_empty() {
        // All candidates have non-identifiable parameters. The *topology*
        // can still be the best explanation when the fit is at the noise
        // level: report it as `Qualified` with the explicit caveat instead
        // of abstaining. A fit above the
        // effective threshold keeps the rejection.
        let best = valid[0];
        if best.relative_rmse <= effective_max {
            let mut warnings = vec![format!(
                "all candidates have non-identifiable parameters; the topology '{}' is selected, the individual parameter values are unreliable",
                best.name
            )];
            if best.relative_rmse > config.max_relative_rmse {
                warnings.push(format!(
                    "fit at the measurement noise level (relative RMSE {:.3}, threshold {:.3})",
                    best.relative_rmse, effective_max
                ));
            }
            return Decision {
                status: DecisionStatus::Qualified,
                abstain: false,
                reason: Some("qualified decision with non-identifiable parameters".to_string()),
                selected: Some(best.name.clone()),
                selected_circuit: Some(best.circuit.clone()),
                recommended_actions: vec![
                    "extend the frequency range to constrain the parameters".to_string(),
                    "collect replicates".to_string(),
                    "review the parameter bounds".to_string(),
                ],
                warnings,
                equivalent_variants: equivalence_variants(&valid, best),
                active_frequencies: Vec::new(),
                evidence_band: None,
                frequency_directive: None,
                hypotheses: Vec::new(),
            };
        }
        return rejected(
            "all candidates have non-identifiable parameters",
            &[
                "extend the frequency range to constrain the parameters",
                "collect replicates",
                "review the parameter bounds",
            ],
        );
    }
    let winner = valid[0];
    // Adequacy before parsimony: the parsimony tie-break may rank a simpler
    // identifiable model first even when it fits above the acceptance limit
    // and a larger identifiable one within reach fits below it (zhu-zenodo,
    // U3: `R0-p(R1,W1)` at 0.110 ahead of `R0-p(R1,CPE1)-W1` at 0.095, which
    // is also the AICc best). An inadequate model is not a parsimonious
    // explanation, so the first identifiable candidate that fits is chosen.
    let preferred_identifiable = identifiable[0];
    let best_identifiable = identifiable
        .iter()
        .copied()
        .find(|candidate| candidate.relative_rmse <= effective_max)
        .unwrap_or(preferred_identifiable);
    // the winner's *topology* is the answer when its fit is
    // acceptable, even when its parameters are not identifiable. The
    // topology is the scientific claim; the parameter values are the
    // metrological part, and the report says which is which. Before this
    // rule the decision silently downgraded to a measurably worse model
    // (galeotti: the published topology fits 262 AICc better and is
    // dropped; nrel: the selection's RMSE is 35 % worse).
    let winner_acceptable = winner.relative_rmse <= effective_max;
    let selection = if !winner.identifiable && winner_acceptable {
        winner
    } else {
        best_identifiable
    };
    // The best model by AICc may be non-identifiable while a worse, simpler
    // candidate is identifiable: report the informative reason.
    if !winner.identifiable && !winner_acceptable && selection.relative_rmse > effective_max {
        return rejected(
            &format!(
                "best candidate '{}' has non-identifiable parameters",
                winner.name
            ),
            &[
                "extend the frequency range to constrain the parameters",
                "collect replicates",
                "review the parameter bounds",
            ],
        );
    }
    if selection.relative_rmse > effective_max {
        return rejected(
            &format!(
                "best identifiable candidate fit is poor (relative RMSE {:.3})",
                selection.relative_rmse
            ),
            &[
                "review the equivalent-circuit taxonomy",
                "review weighting and data quality",
            ],
        );
    }

    let mut warnings = Vec::new();
    if selection.relative_rmse > config.max_relative_rmse
        && selection.relative_rmse <= effective_max
    {
        warnings.push(format!(
            "fit at the measurement noise level (relative RMSE {:.3}, threshold {:.3})",
            selection.relative_rmse, effective_max
        ));
    }
    if selection.name == best_identifiable.name
        && best_identifiable.name != preferred_identifiable.name
    {
        warnings.push(format!(
            "the preferred identifiable candidate '{}' fits above the acceptance limit (relative RMSE {:.3}, threshold {:.3}); selected the first identifiable candidate that fits, '{}'",
            preferred_identifiable.name,
            preferred_identifiable.relative_rmse,
            effective_max,
            best_identifiable.name
        ));
    }
    if !winner.identifiable {
        if selection.name == winner.name {
            warnings.push(format!(
                "the AICc winner '{}' has non-identifiable parameters; its topology is selected, the individual parameter values are unreliable; the best identifiable candidate '{}' fits with a relative RMSE of {:.3}",
                winner.name, best_identifiable.name, best_identifiable.relative_rmse
            ));
        } else {
            warnings.push(format!(
                "AICc winner '{}' has non-identifiable parameters; selected the best identifiable candidate '{}'",
                winner.name, selection.name
            ));
        }
    }
    if selection.relative_rmse > config.warn_relative_rmse {
        warnings.push(format!(
            "marginal fit quality (relative RMSE {:.3})",
            selection.relative_rmse
        ));
    }
    let mut tied = false;
    // The statistically tied hypothesis is the next usable candidate after
    // the selection in the ranking.
    let tied_with = valid
        .iter()
        .position(|candidate| candidate.name == selection.name)
        .and_then(|index| valid.get(index + 1))
        .filter(|candidate| candidate.identifiable);
    if let Some(tied_with) = tied_with {
        let delta = tied_with.statistics.aicc - selection.statistics.aicc;
        if delta < config.min_delta_aicc {
            tied = true;
            warnings.push(format!(
                "statistically tied hypotheses: '{}' and '{}' (ΔAICc {delta:.2})",
                selection.name, tied_with.name
            ));
        }
    }
    let equivalent_variants = equivalence_variants(&valid, selection);

    if warnings.is_empty() {
        Decision {
            status: DecisionStatus::Valid,
            abstain: false,
            reason: None,
            selected: Some(selection.name.clone()),
            selected_circuit: Some(selection.circuit.clone()),
            recommended_actions: Vec::new(),
            warnings,
            equivalent_variants,
            active_frequencies: Vec::new(),
            evidence_band: None,
            frequency_directive: None,
            hypotheses: Vec::new(),
        }
    } else {
        let mut actions = Vec::new();
        if tied {
            actions.push(
                "measure the suggested active frequencies to separate the hypotheses".to_string(),
            );
        }
        if selection.relative_rmse > config.warn_relative_rmse {
            actions.push("review weighting and data quality".to_string());
        }
        if !winner.identifiable && selection.name == winner.name {
            // The parameters of the selected topology cannot be quoted; the
            // operator is told what would constrain them.
            actions.push("extend the frequency range to constrain the parameters".to_string());
            actions.push("collect replicates".to_string());
        }
        Decision {
            status: DecisionStatus::Qualified,
            abstain: false,
            reason: Some(format!(
                "qualified decision with {} warning(s)",
                warnings.len()
            )),
            selected: Some(selection.name.clone()),
            selected_circuit: Some(selection.circuit.clone()),
            recommended_actions: actions,
            warnings,
            equivalent_variants,
            active_frequencies: Vec::new(),
            evidence_band: None,
            frequency_directive: None,
            hypotheses: Vec::new(),
        }
    }
}

/// Names of the non-discarded shortlist members (top five) whose structural
/// equivalence class matches the selected candidate's; empty when the
/// candidate stands alone. Non-identifiable members are listed too: the note
/// describes the label class, and the report keeps each candidate's
/// identifiability. See [`eis_core::equivalence_signature`].
fn equivalence_variants(valid: &[&RankedCandidate], best: &RankedCandidate) -> Vec<String> {
    let Some(class) = equivalence_class(best) else {
        return Vec::new();
    };
    let variants = valid
        .iter()
        .take(5)
        .filter(|candidate| equivalence_class(candidate).as_deref() == Some(class.as_str()))
        .map(|candidate| candidate.name.clone())
        .collect::<Vec<_>>();
    if variants.len() >= 2 {
        variants
    } else {
        Vec::new()
    }
}

/// Structural equivalence class of a ranked candidate, or `None` when its
/// code does not parse.
fn equivalence_class(candidate: &RankedCandidate) -> Option<String> {
    let circuit: Circuit = candidate.circuit.parse().ok()?;
    Some(eis_core::equivalence_signature(&circuit.root))
}

fn rejected(reason: &str, actions: &[&str]) -> Decision {
    Decision {
        status: DecisionStatus::Rejected,
        abstain: true,
        reason: Some(reason.to_string()),
        selected: None,
        selected_circuit: None,
        recommended_actions: actions.iter().map(|action| (*action).to_string()).collect(),
        warnings: Vec::new(),
        equivalent_variants: Vec::new(),
        active_frequencies: Vec::new(),
        evidence_band: None,
        frequency_directive: None,
        hypotheses: Vec::new(),
    }
}

mod design;
mod hypotheses;
pub use design::{
    active_frequencies, evidence_band, frequency_directive, top_delta_aicc, DiscrepancyLocation,
    EvidenceBand, FrequencyDirective,
};
pub use hypotheses::{hypothesis_table, Comparison, Hypothesis, NonInferiority};
