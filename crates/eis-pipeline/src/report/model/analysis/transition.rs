//! Winner-chain transitions and their causal taxonomy.

use super::fingerprint::canonical_signature;
use super::SeedEvidence;
use crate::report::model::RankingResult;
use serde::{Deserialize, Serialize};

/// Cause assigned to a change between two seed runs or ranking stages.
///
/// The variants mirror the roadmap taxonomy. `Unresolved` is an explicit
/// outcome: it is never silently replaced by a guess.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum TransitionCause {
    /// The canonical candidate set is identical; only spellings changed.
    AliasOnly,
    /// The candidate generation produced a different canonical set.
    CandidateGenerationDifference,
    /// The same candidates converged to different basins.
    SameCandidatesDifferentBasins,
    /// Two solutions are numerically indistinguishable.
    NumericalTie,
    /// The objective winner changed before any information criterion.
    ObjectiveReorder,
    /// AICc/BIC reordered the same fitted candidates.
    InformationCriterionReorder,
    /// The parsimony/decision policy changed the winner.
    PolicyPromotion,
    /// The certification status changed.
    CertificationChange,
    /// The returned decision changed without a policy change.
    GateChange,
    /// Several model classes remain competitive.
    MultimodelCompetition,
    /// No stored field changed; the pair is not a transition.
    NoChange,
    /// The available fields do not identify the cause.
    Unresolved,
}

impl TransitionCause {
    /// Stable snake-case label used in reports and counters.
    pub fn as_str(self) -> &'static str {
        match self {
            Self::AliasOnly => "alias_only",
            Self::CandidateGenerationDifference => "candidate_generation_difference",
            Self::SameCandidatesDifferentBasins => "same_candidates_different_basins",
            Self::NumericalTie => "numerical_tie",
            Self::ObjectiveReorder => "objective_reorder",
            Self::InformationCriterionReorder => "information_criterion_reorder",
            Self::PolicyPromotion => "policy_promotion",
            Self::CertificationChange => "certification_change",
            Self::GateChange => "gate_change",
            Self::MultimodelCompetition => "multimodel_competition",
            Self::NoChange => "no_change",
            Self::Unresolved => "unresolved",
        }
    }
}

/// Winners at the four ranking stages of one run.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct WinnerChain {
    /// Winner label as stored in the report (name or circuit code).
    pub raw_objective: Option<String>,
    /// Circuit code resolved from the objective winner.
    pub raw_objective_circuit: Option<String>,
    /// Winner label as stored in the report.
    pub raw_aicc: Option<String>,
    /// Circuit code resolved from the AICc winner.
    pub raw_aicc_circuit: Option<String>,
    /// AICc value of the raw AICc winner, when the ranking preserved it.
    pub raw_aicc_value: Option<f64>,
    /// Winner label as stored in the report.
    pub post_parsimony: Option<String>,
    /// Circuit code resolved from the post-parsimony winner.
    pub post_parsimony_circuit: Option<String>,
    /// AICc value of the post-parsimony winner, when available.
    pub post_parsimony_value: Option<f64>,
    /// Returned decision as stored in the report.
    pub returned: Option<String>,
    /// Circuit code resolved from the returned decision.
    pub returned_circuit: Option<String>,
}

impl WinnerChain {
    /// Builds the chain from the ranking and returned decision of a report.
    pub fn from_ranking(ranking: &RankingResult) -> Self {
        let raw_aicc_value = winner_value(&ranking.raw_aicc_winner, ranking);
        let post_parsimony_value = winner_value(&ranking.post_parsimony_winner, ranking);
        Self {
            raw_objective: ranking.raw_objective_winner.clone(),
            raw_objective_circuit: resolve(&ranking.raw_objective_winner, ranking),
            raw_aicc: ranking.raw_aicc_winner.clone(),
            raw_aicc_circuit: resolve(&ranking.raw_aicc_winner, ranking),
            raw_aicc_value,
            post_parsimony: ranking.post_parsimony_winner.clone(),
            post_parsimony_circuit: resolve(&ranking.post_parsimony_winner, ranking),
            post_parsimony_value,
            returned: ranking.returned_decision.clone(),
            returned_circuit: resolve(&ranking.returned_decision, ranking),
        }
    }

    /// Transitions between consecutive stages that actually changed.
    ///
    /// A stage pair whose winners are canonically identical is omitted; a
    /// different spelling of the same circuit is reported as `AliasOnly`.
    pub fn transitions(&self) -> Vec<WinnerTransition> {
        let mut transitions = Vec::new();
        push_transition(
            &mut transitions,
            "objective_to_aicc",
            &self.raw_objective_circuit,
            &self.raw_aicc_circuit,
            self.raw_aicc_value,
            TransitionCause::InformationCriterionReorder,
        );
        push_transition(
            &mut transitions,
            "aicc_to_policy",
            &self.raw_aicc_circuit,
            &self.post_parsimony_circuit,
            self.post_parsimony_value,
            TransitionCause::PolicyPromotion,
        );
        push_transition(
            &mut transitions,
            "policy_to_returned",
            &self.post_parsimony_circuit,
            &self.returned_circuit,
            None,
            TransitionCause::GateChange,
        );
        transitions
    }
}

/// One recorded change between two ranking stages.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct WinnerTransition {
    pub stage: String,
    pub from: Option<String>,
    pub to: Option<String>,
    pub cause: TransitionCause,
}

/// Classifies the difference between two seed runs.
///
/// Precedence is deliberate: an alias-only change is not an instability, and a
/// different candidate set is not attributed to the optimizer. The function
/// returns `Unresolved` when the stored fields cannot distinguish the cause.
pub fn classify_transition(before: &SeedEvidence, after: &SeedEvidence) -> TransitionCause {
    if let Some(cause) = classify_winner(before, after) {
        return cause;
    }
    if before.fingerprint.canonical_hash != after.fingerprint.canonical_hash {
        return TransitionCause::CandidateGenerationDifference;
    }
    if before.fingerprint.raw_hash != after.fingerprint.raw_hash {
        return TransitionCause::AliasOnly;
    }
    if !same_order(before, after) {
        return TransitionCause::InformationCriterionReorder;
    }
    if before.certified_top5 != after.certified_top5 {
        return TransitionCause::CertificationChange;
    }
    if before.approximate_basins != after.approximate_basins {
        return TransitionCause::SameCandidatesDifferentBasins;
    }
    if identical(before, after) {
        TransitionCause::NoChange
    } else {
        TransitionCause::Unresolved
    }
}

fn identical(before: &SeedEvidence, after: &SeedEvidence) -> bool {
    let left = &before.winner_chain;
    let right = &after.winner_chain;
    before.fingerprint == after.fingerprint
        && before.certified_top5 == after.certified_top5
        && same_canonical(&left.raw_objective_circuit, &right.raw_objective_circuit)
        && same_canonical(&left.raw_aicc_circuit, &right.raw_aicc_circuit)
        && same_canonical(&left.post_parsimony_circuit, &right.post_parsimony_circuit)
        && same_canonical(&left.returned_circuit, &right.returned_circuit)
        && same_order(before, after)
}

fn classify_winner(before: &SeedEvidence, after: &SeedEvidence) -> Option<TransitionCause> {
    let left = &before.winner_chain;
    let right = &after.winner_chain;
    if before.fingerprint.canonical_hash != after.fingerprint.canonical_hash {
        // A different candidate set only explains the change when one of the
        // winners is absent from the other run's competitive set.
        let left_winner = winner_circuit(left);
        let right_winner = winner_circuit(right);
        let absent = match (&left_winner, &right_winner) {
            (Some(left), Some(right)) => !contains(before, right) || !contains(after, left),
            _ => true,
        };
        if absent {
            return Some(TransitionCause::CandidateGenerationDifference);
        }
    }
    if !same_canonical(&left.raw_objective_circuit, &right.raw_objective_circuit) {
        return Some(winning_cause(
            &left.raw_objective_circuit,
            &right.raw_objective_circuit,
            TransitionCause::ObjectiveReorder,
        ));
    }
    if !same_canonical(&left.raw_aicc_circuit, &right.raw_aicc_circuit) {
        if close(left.raw_aicc_value, right.raw_aicc_value) {
            return Some(TransitionCause::NumericalTie);
        }
        if competitive(before, after) {
            return Some(TransitionCause::MultimodelCompetition);
        }
        return Some(winning_cause(
            &left.raw_aicc_circuit,
            &right.raw_aicc_circuit,
            TransitionCause::InformationCriterionReorder,
        ));
    }
    if !same_canonical(&left.post_parsimony_circuit, &right.post_parsimony_circuit) {
        return Some(winning_cause(
            &left.post_parsimony_circuit,
            &right.post_parsimony_circuit,
            TransitionCause::PolicyPromotion,
        ));
    }
    if !same_canonical(&left.returned_circuit, &right.returned_circuit) {
        return Some(winning_cause(
            &left.returned_circuit,
            &right.returned_circuit,
            TransitionCause::GateChange,
        ));
    }
    None
}

fn same_order(before: &SeedEvidence, after: &SeedEvidence) -> bool {
    let left = before
        .raw_top5
        .models
        .iter()
        .map(|model| model.canonical.clone())
        .collect::<Vec<_>>();
    let right = after
        .raw_top5
        .models
        .iter()
        .map(|model| model.canonical.clone())
        .collect::<Vec<_>>();
    left == right
}

fn winner_circuit(chain: &WinnerChain) -> Option<String> {
    chain
        .returned_circuit
        .clone()
        .or_else(|| chain.post_parsimony_circuit.clone())
        .or_else(|| chain.raw_aicc_circuit.clone())
        .or_else(|| chain.raw_objective_circuit.clone())
}

fn contains(evidence: &SeedEvidence, circuit: &str) -> bool {
    let target = canonical_signature(circuit);
    evidence
        .raw_top5
        .models
        .iter()
        .any(|model| model.canonical == target)
}

fn winning_cause(
    left: &Option<String>,
    right: &Option<String>,
    changed: TransitionCause,
) -> TransitionCause {
    if same_canonical(left, right) {
        TransitionCause::AliasOnly
    } else {
        changed
    }
}

fn same_canonical(left: &Option<String>, right: &Option<String>) -> bool {
    match (left, right) {
        (None, None) => true,
        (Some(left), Some(right)) => canonical_signature(left) == canonical_signature(right),
        _ => false,
    }
}

fn push_transition(
    transitions: &mut Vec<WinnerTransition>,
    stage: &str,
    from: &Option<String>,
    to: &Option<String>,
    comparable_value: Option<f64>,
    changed_cause: TransitionCause,
) {
    if same(from, to) {
        return;
    }
    let cause = if both_present(from, to) && canonical(from) == canonical(to) {
        TransitionCause::AliasOnly
    } else if from.is_none() || to.is_none() {
        TransitionCause::GateChange
    } else if comparable_value.is_some_and(|value| value.abs() <= 1e-9) {
        TransitionCause::NumericalTie
    } else {
        changed_cause
    };
    transitions.push(WinnerTransition {
        stage: stage.to_string(),
        from: from.clone(),
        to: to.clone(),
        cause,
    });
}

fn resolve(winner: &Option<String>, ranking: &RankingResult) -> Option<String> {
    let winner = winner.as_deref()?;
    ranking
        .entries
        .iter()
        .find(|entry| entry.name == winner || entry.circuit == winner)
        .map(|entry| entry.circuit.clone())
        .or_else(|| Some(winner.to_string()))
}

fn winner_value(winner: &Option<String>, ranking: &RankingResult) -> Option<f64> {
    let winner = winner.as_deref()?;
    ranking
        .entries
        .iter()
        .find(|entry| entry.name == winner || entry.circuit == winner)
        .and_then(|entry| entry.aicc)
        .filter(|value| value.is_finite())
}

fn same(left: &Option<String>, right: &Option<String>) -> bool {
    match (left, right) {
        (None, None) => true,
        (Some(left), Some(right)) => left == right,
        _ => false,
    }
}

fn both_present(left: &Option<String>, right: &Option<String>) -> bool {
    left.is_some() && right.is_some()
}

fn canonical(value: &Option<String>) -> Option<String> {
    value
        .as_deref()
        .map(canonical_signature)
        .filter(|value| !value.is_empty())
}

fn close(left: Option<f64>, right: Option<f64>) -> bool {
    matches!((left, right), (Some(left), Some(right)) if (left - right).abs() <= 1e-9)
}

fn competitive(before: &SeedEvidence, after: &SeedEvidence) -> bool {
    let classes = |evidence: &SeedEvidence| {
        evidence
            .raw_top5
            .models
            .iter()
            .map(|model| model.class.clone())
            .collect::<std::collections::BTreeSet<_>>()
    };
    classes(before).len() > 1 && classes(after).len() > 1
}
