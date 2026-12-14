//! Descriptive multimodel decision state.

use super::{AggregatedModel, AggregatedTop5, ConfidenceSet, Top5PredictionEnvelope};
use crate::candidates::nesting::extends;
use eis_core::Circuit;
use serde::{Deserialize, Serialize};
use std::borrow::Cow;

/// Largest relative standard error of the primary's parameters at which the
/// data determine it (see the unsupported-extension rule).
pub const DETERMINED_RELATIVE_ERROR: f64 = 0.10;

/// Structural state of the multimodel answer.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum DecisionState {
    StableSelection,
    AmbiguousSelection,
    NoConsensus,
    LibraryInsufficient,
    DataInvalid,
    PredictionUnstable,
    /// Several topologies remain competitive but their responses agree within
    /// the configured spread: keep the model set and do not force a top-1.
    PredictivelyEquivalent,
    ParametersNotIdentifiable,
    /// At least one competitive model is locally identifiable and at least one
    /// is not: the parameter evidence depends on the selected topology, so no
    /// single parameter set is reported.
    TopologyDependent,
    /// The run required a reference-standard calibration but no fixture was
    /// supplied, or the fixture could not identify the chain. The top-5 is
    /// still reported; the state says not to commit to a single circuit.
    CalibrationNotIdentifiable,
    /// The measurement is valid but the training subset left by the frequency
    /// split cannot support a reliable fit (the current contract).
    TrainSubsetInsufficient,
    OptimizationUnresolved,
    /// The residuals are serially correlated: the independent-error model of
    /// the information criterion does not hold, so its ranking cannot single
    /// out one circuit. The model set is still reported.
    NoiseCorrelated,
    /// The measurement drifted during the sweep and was analysed divided by
    /// the fitted linear drift. The circuits fitted to it depend on that drift
    /// model, so no selection state is granted; the model set is reported.
    DriftCorrected,
}

/// Explicit thresholds used by the descriptive state classifier.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct DecisionCriteria {
    /// Minimum modal top-1 frequency for `StableSelection`.
    pub stable_top1_frequency: f64,
    /// Minimum modal top-1 frequency for any consensus.
    pub consensus_frequency: f64,
    /// Maximum envelope relative spread before `PredictionUnstable`.
    pub prediction_spread_limit: Option<f64>,
    /// Maximum unresolved transition rate before `OptimizationUnresolved`.
    pub max_unresolved_rate: f64,
    /// Maximum in-sample relative RMSE for the best model before
    /// `LibraryInsufficient`. `None` disables the absolute-fit clause.
    #[serde(default = "default_absolute_fit_limit")]
    pub absolute_fit_limit: Option<f64>,
    /// Require at least one certified candidate in the aggregate.
    #[serde(default = "default_require_certified_candidate")]
    pub require_certified_candidate: bool,
    /// AICc window (units above the best median AICc) inside which models
    /// compete for the topology-dependence check. Models outside it have
    /// essentially no support and do not make the parameter evidence
    /// topology-dependent. `None` compares every raw Top-K model.
    #[serde(default = "default_topology_support_window")]
    pub topology_support_window: Option<f64>,
    /// The measurement residuals look serially independent. When false, no
    /// selection state is granted (`NoiseCorrelated`).
    #[serde(default = "default_true")]
    pub residuals_independent: bool,
    /// The measurement was corrected for a drift during the sweep. When
    /// true, no selection state is granted (`DriftCorrected`).
    #[serde(default)]
    pub drift_corrected: bool,
    /// The reference-standard calibration is identifiable. When false, the
    /// model-set state is `CalibrationNotIdentifiable` and the top-5 is still
    /// reported. True by default so runs without a calibration request keep
    /// their historical states.
    #[serde(default = "default_true")]
    pub calibration_identifiable: bool,
    /// The model selected at instrument accuracy and the accuracy applied
    /// (`pipeline::accuracy`). When set, that model is the primary, and the
    /// support set holds the models that fit within the accuracy with no more
    /// parameters: structure the instrument cannot vouch for is not a
    /// competing explanation.
    #[serde(default)]
    pub accuracy_primary: Option<(String, f64)>,
}

fn default_true() -> bool {
    true
}

/// AICc window of the support set: the certified models within it of the
/// best compete with the selection.
///
/// Calibrated on the labelled synthetic draw (M7, 2026-11-21), not tied to
/// the parsimony window (8): at 4 the S3 selection states went from 54 to 70
/// (all 16 new ones in-library and correct), the measured ones from 21 to 25
/// (M3) and 23 to 27 (U3), while out-of-library false certainty (E4) rose
/// from 4 to 7 of 78, under its 10 % gate; physical and stability endpoints
/// were unchanged. A model more than 4 units behind carries under 12 % of
/// the leader's Akaike weight.
pub const SUPPORT_WINDOW: f64 = 4.0;

fn default_topology_support_window() -> Option<f64> {
    Some(SUPPORT_WINDOW)
}

fn default_absolute_fit_limit() -> Option<f64> {
    Some(0.1)
}

fn default_require_certified_candidate() -> bool {
    true
}

impl Default for DecisionCriteria {
    fn default() -> Self {
        Self {
            stable_top1_frequency: 0.8,
            consensus_frequency: 0.5,
            prediction_spread_limit: Some(0.2),
            max_unresolved_rate: 0.05,
            absolute_fit_limit: default_absolute_fit_limit(),
            require_certified_candidate: default_require_certified_candidate(),
            topology_support_window: default_topology_support_window(),
            residuals_independent: true,
            drift_corrected: false,
            calibration_identifiable: true,
            accuracy_primary: None,
        }
    }
}

/// Descriptive decision state with reason codes.
///
/// This is not a calibrated abstention policy. The thresholds are explicit and
/// configurable; `calibrated` is always false.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ModelSetDecision {
    pub state: DecisionState,
    pub reason_codes: Vec<String>,
    pub primary_model: Option<String>,
    pub alternatives: Vec<String>,
    pub confidence_set_size: usize,
    pub calibrated: bool,
    pub note: String,
}

impl ModelSetDecision {
    /// Classifies the aggregate into one structural state.
    ///
    /// The order is deliberate: invalid data and an insufficient training
    /// subset dominate; an empty library dominates; optimization and prediction
    /// instability dominate a nominal selection; parameter warnings and mixed
    /// per-model identifiability dominate a topology consensus; no consensus
    /// dominates ambiguity.
    pub fn from_aggregate(
        aggregate: &AggregatedTop5,
        confidence: Option<&ConfidenceSet>,
        support_prediction: Option<&Top5PredictionEnvelope>,
        data_valid: bool,
        train_sufficient: bool,
        criteria: DecisionCriteria,
    ) -> Self {
        let confidence_set_size = confidence.map_or(0, |set| set.members.len());
        let (aggregate, accuracy) = accuracy_ordered(aggregate, &criteria);
        let aggregate = aggregate.as_ref();
        let mut reasons = Vec::new();
        let modal = aggregate.stability.modal_top1_frequency.unwrap_or(0.0);
        if !data_valid {
            reasons.push("data_invalid".to_string());
            return Self::build(
                DecisionState::DataInvalid,
                reasons,
                aggregate,
                confidence_set_size,
            );
        }
        if !train_sufficient {
            reasons.push("train_subset_insufficient".to_string());
            return Self::build(
                DecisionState::TrainSubsetInsufficient,
                reasons,
                aggregate,
                confidence_set_size,
            );
        }
        if aggregate.models.is_empty() {
            reasons.push("library_insufficient".to_string());
            return Self::build(
                DecisionState::LibraryInsufficient,
                reasons,
                aggregate,
                confidence_set_size,
            );
        }
        if criteria.require_certified_candidate
            && !aggregate
                .models
                .iter()
                .any(|model| model.certified_count > 0)
        {
            reasons.push("no_certified_candidate".to_string());
            return Self::build(
                DecisionState::LibraryInsufficient,
                reasons,
                aggregate,
                confidence_set_size,
            );
        }
        if let Some(limit) = criteria.absolute_fit_limit {
            let best_fit = aggregate
                .models
                .iter()
                .filter_map(|model| model.best_fit_relative_rmse)
                .reduce(f64::min);
            if best_fit.is_some_and(|value| value > limit) {
                reasons.push("best_fit_above_absolute_limit".to_string());
                return Self::build(
                    DecisionState::LibraryInsufficient,
                    reasons,
                    aggregate,
                    confidence_set_size,
                );
            }
        }
        if !criteria.calibration_identifiable {
            reasons.push("calibration_not_identifiable".to_string());
            return Self::build(
                DecisionState::CalibrationNotIdentifiable,
                reasons,
                aggregate,
                confidence_set_size,
            );
        }
        if aggregate
            .stability
            .unresolved_rate
            .is_some_and(|rate| rate > criteria.max_unresolved_rate)
        {
            reasons.push("optimization_unresolved".to_string());
            return Self::build(
                DecisionState::OptimizationUnresolved,
                reasons,
                aggregate,
                confidence_set_size,
            );
        }
        // Every competition check below reads the support set (`support_set`).
        let primary = &aggregate.models[0];
        let support = support_set(aggregate, &criteria, accuracy);
        let topologies = support
            .iter()
            .map(|model| model.canonical.as_str())
            .collect::<std::collections::BTreeSet<_>>()
            .len();
        let competing = topologies > 1;
        let spread_above_limit = match (criteria.prediction_spread_limit, support_prediction) {
            (Some(limit), Some(envelope)) => envelope
                .max_relative_spread()
                .is_some_and(|spread| spread > limit),
            _ => false,
        };
        if competing && spread_above_limit {
            reasons.push("prediction_spread_above_limit".to_string());
            return Self::build(
                DecisionState::PredictionUnstable,
                reasons,
                aggregate,
                confidence_set_size,
            );
        }
        if primary.identifiable_count == 0 {
            reasons.push("primary_not_identifiable".to_string());
            return Self::build(
                DecisionState::ParametersNotIdentifiable,
                reasons,
                aggregate,
                confidence_set_size,
            );
        }
        // A model counts as identifiable when at least one stored seed reports
        // it as locally identifiable.
        let identifiable_models = support
            .iter()
            .filter(|model| model.identifiable_count > 0)
            .count();
        if competing && identifiable_models < support.len() {
            reasons.push("topology_dependent_identifiability".to_string());
            return Self::build(
                DecisionState::TopologyDependent,
                reasons,
                aggregate,
                confidence_set_size,
            );
        }
        // Several supported topologies: with held-out evidence their spread
        // is within the limit here. Without it, one run cannot single one
        // out; across several seeds the disagreement is the consensus
        // axis's question, answered below.
        if competing {
            let reason = match support_prediction {
                Some(_) => Some("prediction_spread_within_limit"),
                None if aggregate.seeds <= 1 => Some("competing_topologies_without_holdout"),
                None => None,
            };
            if let Some(reason) = reason {
                reasons.push(reason.to_string());
                return Self::build(
                    DecisionState::PredictivelyEquivalent,
                    reasons,
                    aggregate,
                    confidence_set_size,
                );
            }
        }
        // Every check above passed; what remains would name a selection. The
        // ranking that names it assumes independent errors.
        if !criteria.residuals_independent {
            reasons.push("correlated_residuals".to_string());
            return Self::build(
                DecisionState::NoiseCorrelated,
                reasons,
                aggregate,
                confidence_set_size,
            );
        }
        // A selection on a drift-corrected measurement would rest on the
        // assumed drift model as much as on the cell.
        if criteria.drift_corrected {
            reasons.push("drift_corrected".to_string());
            return Self::build(
                DecisionState::DriftCorrected,
                reasons,
                aggregate,
                confidence_set_size,
            );
        }
        if modal < criteria.consensus_frequency {
            reasons.push("no_modal_consensus".to_string());
            return Self::build(
                DecisionState::NoConsensus,
                reasons,
                aggregate,
                confidence_set_size,
            );
        }
        // At instrument accuracy the models outside the support set are the
        // primary plus structure the instrument cannot vouch for: only the
        // support set's classes count.
        let classes = match accuracy {
            Some(_) => support
                .iter()
                .map(|model| model.class.as_str())
                .collect::<std::collections::BTreeSet<_>>()
                .len(),
            None => aggregate.stability.unique_classes,
        };
        if classes > 1 {
            reasons.push("multiple_structural_classes".to_string());
            return Self::build(
                DecisionState::AmbiguousSelection,
                reasons,
                aggregate,
                confidence_set_size,
            );
        }
        if modal >= criteria.stable_top1_frequency {
            reasons.push("stable_modal_top1".to_string());
            Self::build(
                DecisionState::StableSelection,
                reasons,
                aggregate,
                confidence_set_size,
            )
        } else {
            reasons.push("weak_modal_top1".to_string());
            Self::build(
                DecisionState::AmbiguousSelection,
                reasons,
                aggregate,
                confidence_set_size,
            )
        }
    }

    fn build(
        state: DecisionState,
        reason_codes: Vec<String>,
        aggregate: &AggregatedTop5,
        confidence_set_size: usize,
    ) -> Self {
        let primary_model = match state {
            DecisionState::LibraryInsufficient
            | DecisionState::DataInvalid
            | DecisionState::NoConsensus => None,
            _ => aggregate.models.first().map(|model| model.circuit.clone()),
        };
        let alternatives = aggregate
            .models
            .iter()
            .skip(1)
            .take(4)
            .map(|model| model.circuit.clone())
            .collect();
        Self {
            state,
            reason_codes,
            primary_model,
            alternatives,
            confidence_set_size,
            calibrated: false,
            note: "Descriptive state with explicit thresholds; no calibrated abstention operating point is frozen.".to_string(),
        }
    }
}

/// The aggregate with the model selected at instrument accuracy, when there is
/// one, moved to the front, and the accuracy that applies.
fn accuracy_ordered<'a>(
    aggregate: &'a AggregatedTop5,
    criteria: &DecisionCriteria,
) -> (Cow<'a, AggregatedTop5>, Option<f64>) {
    let accuracy_index = criteria.accuracy_primary.as_ref().and_then(|(circuit, _)| {
        aggregate
            .models
            .iter()
            .position(|model| model.circuit == *circuit)
    });
    let accuracy = accuracy_index.and(criteria.accuracy_primary.as_ref().map(|(_, a)| *a));
    match accuracy_index {
        Some(index) if index > 0 => {
            let mut copy = aggregate.clone();
            let model = copy.models.remove(index);
            copy.models.insert(0, model);
            (Cow::Owned(copy), accuracy)
        }
        _ => (Cow::Borrowed(aggregate), accuracy),
    }
}

/// The support set that every competition check reads: the primary (the
/// first aggregated model) and the certified models within the support
/// window of the best AICc, without the unsupported extensions of a
/// determined primary. A model with essentially no support (a weak fifth
/// model of the Top-5) neither vetoes the selection nor makes it look
/// ambiguous. The aggregate must not be empty.
fn support_set<'a>(
    aggregate: &'a AggregatedTop5,
    criteria: &DecisionCriteria,
    accuracy: Option<f64>,
) -> Vec<&'a AggregatedModel> {
    let best_aicc = aggregate
        .models
        .iter()
        .filter(|model| model.seed_count > 0)
        .filter_map(|model| model.median_aicc)
        .reduce(f64::min);
    let window = criteria.topology_support_window.unwrap_or(f64::INFINITY);
    let primary = &aggregate.models[0];
    // A model that extends the primary (`R0-p(R1,C1)` or `R0-CPE1`
    // beside `R0-C1`), fits worse and whose parameters the data do not
    // identify is the primary plus unsupported structure. It offers no
    // other explanation of the data, so it is not a competing topology.
    // A non-nested model is one, whatever its parameter count. This
    // holds only when the data determine the primary itself: a library
    // circuit that approximates a process outside the library (a
    // distributed or fractal element) fits as well, but loosely, and
    // then its extensions are not safely set aside.
    let primary_circuit = primary
        .median_worst_relative_error
        .is_some_and(|error| error <= DETERMINED_RELATIVE_ERROR)
        .then(|| primary.circuit.parse::<Circuit>().ok())
        .flatten();
    let unsupported_extension = |model: &&AggregatedModel| {
        model.identifiable_count == 0
            && match (model.median_aicc, primary.median_aicc) {
                (Some(aicc), Some(primary)) => aicc > primary,
                _ => false,
            }
            && match (model.circuit.parse::<Circuit>(), &primary_circuit) {
                (Ok(outer), Some(inner)) => extends(&outer, inner),
                _ => false,
            }
    };
    // A boundary solution (every undetermined parameter on its box bound)
    // that fits worse than an identifiable primary is that model with an
    // element degenerated onto the box: a CPE at n = 1 is a capacitor, a
    // parallel resistance at its ceiling is an open branch. It offers no
    // other explanation of the data than a model the box degenerates it
    // into, so it does not compete with the primary. Unlike the unsupported
    // extension, it needs no nesting: its undetermined structure is
    // pinned by the box, not by the data.
    let boundary_solution = |model: &&AggregatedModel| {
        primary.identifiable_count > 0
            && model.identifiable_count == 0
            && model.boundary_count > 0
            && model.boundary_count == model.seed_count
            && match (model.median_aicc, primary.median_aicc) {
                (Some(aicc), Some(primary)) => aicc > primary,
                _ => false,
            }
    };
    aggregate
        .models
        .iter()
        .enumerate()
        .filter(|(index, model)| {
            *index == 0
                || accuracy.is_some_and(|accuracy| {
                    model.seed_count > 0
                        && model.certified_count > 0
                        && model.parameters <= primary.parameters
                        && model
                            .best_fit_relative_rmse
                            .is_some_and(|rmse| rmse <= accuracy)
                })
                || (accuracy.is_none()
                    && model.seed_count > 0
                    && model.certified_count > 0
                    && !unsupported_extension(model)
                    && !boundary_solution(model)
                    && match (model.median_aicc, best_aicc) {
                        (Some(aicc), Some(best)) => aicc - best <= window,
                        _ => false,
                    })
        })
        .map(|(_, model)| model)
        .collect()
}

/// The competition conditions of the cascade, each evaluated on its own.
///
/// The cascade records only the first condition that holds; this block
/// evaluates every one on the same support set, so that their co-occurrence
/// can be counted. Reading it never changes the state.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct CompetitionConditions {
    /// Circuits of the support set, the primary first.
    pub support_members: Vec<String>,
    /// Distinct canonical topologies in the support set.
    pub support_topologies: usize,
    /// More than one supported topology.
    pub competing_topologies: bool,
    /// Several supported topologies whose held-out spread exceeds the limit
    /// (`PredictionUnstable`).
    pub prediction_spread_above_limit: bool,
    /// The primary model is not identifiable (`ParametersNotIdentifiable`).
    pub undetermined_primary: bool,
    /// Several supported topologies, some identifiable and some not
    /// (`TopologyDependent`).
    pub mixed_identifiability: bool,
    /// The residuals are serially correlated (`NoiseCorrelated`).
    pub correlated_residuals: bool,
}

impl ModelSetDecision {
    /// Evaluates every competition condition of the cascade on the same
    /// support set. `None` for an empty aggregate, which the cascade stops
    /// at `LibraryInsufficient` before any competition check.
    pub fn competition_conditions(
        aggregate: &AggregatedTop5,
        support_prediction: Option<&Top5PredictionEnvelope>,
        criteria: &DecisionCriteria,
    ) -> Option<CompetitionConditions> {
        let (aggregate, accuracy) = accuracy_ordered(aggregate, criteria);
        let aggregate = aggregate.as_ref();
        let primary = aggregate.models.first()?;
        let support = support_set(aggregate, criteria, accuracy);
        let support_topologies = support
            .iter()
            .map(|model| model.canonical.as_str())
            .collect::<std::collections::BTreeSet<_>>()
            .len();
        let competing = support_topologies > 1;
        let spread_above_limit = match (criteria.prediction_spread_limit, support_prediction) {
            (Some(limit), Some(envelope)) => envelope
                .max_relative_spread()
                .is_some_and(|spread| spread > limit),
            _ => false,
        };
        let identifiable_models = support
            .iter()
            .filter(|model| model.identifiable_count > 0)
            .count();
        Some(CompetitionConditions {
            support_members: support.iter().map(|model| model.circuit.clone()).collect(),
            support_topologies,
            competing_topologies: competing,
            prediction_spread_above_limit: competing && spread_above_limit,
            undetermined_primary: primary.identifiable_count == 0,
            mixed_identifiability: competing && identifiable_models < support.len(),
            correlated_residuals: !criteria.residuals_independent,
        })
    }
}
