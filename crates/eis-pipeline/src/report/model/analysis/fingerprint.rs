//! Candidate-set fingerprints for a single run.

use super::super::ResultSchema;
use eis_core::{commutative_signature, Circuit};
use serde::{Deserialize, Serialize};
use sha2::{Digest, Sha256};

/// Stable hashes of the raw and canonical candidate sets.
///
/// The hash is the SHA-256 of the sorted values, each followed by a NUL byte,
/// matching the algorithm used by the the result contract report. `raw_count` counts every
/// ranked candidate (including aliases); `canonical_count` counts the distinct
/// canonical signatures.
#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct CandidateSetFingerprint {
    pub raw_hash: String,
    pub canonical_hash: String,
    pub raw_count: usize,
    pub canonical_count: usize,
}

impl CandidateSetFingerprint {
    /// Builds a fingerprint from candidate circuit spellings.
    ///
    /// The canonical view parses each circuit and uses the commutative
    /// signature. A circuit that does not parse keeps its raw spelling, so the
    /// fingerprint remains defined for malformed historical entries.
    pub fn from_circuits<I, S>(circuits: I) -> Self
    where
        I: IntoIterator<Item = S>,
        S: AsRef<str>,
    {
        let raw = circuits
            .into_iter()
            .map(|value| value.as_ref().to_string())
            .collect::<Vec<_>>();
        let canonical = raw
            .iter()
            .map(|value| canonical_signature(value))
            .collect::<Vec<_>>();
        let canonical_count = canonical
            .iter()
            .collect::<std::collections::BTreeSet<_>>()
            .len();
        Self {
            raw_hash: hash_values(&raw),
            canonical_hash: hash_values(&canonical),
            raw_count: raw.len(),
            canonical_count,
        }
    }

    /// Builds the fingerprint from the ranked candidates of a the result contract report.
    ///
    /// When the ranking is empty (a failed or diagnostic-only run), the
    /// candidate definitions are used instead.
    pub fn from_report(report: &ResultSchema) -> Self {
        let circuits = if report.ranking.entries.is_empty() {
            report
                .candidate
                .definitions
                .iter()
                .map(|definition| definition.circuit.clone())
                .collect::<Vec<_>>()
        } else {
            report
                .ranking
                .entries
                .iter()
                .map(|entry| entry.circuit.clone())
                .collect::<Vec<_>>()
        };
        Self::from_circuits(circuits)
    }
}

/// Canonical commutative signature of a circuit code, falling back to the code.
pub(super) fn canonical_signature(code: &str) -> String {
    code.parse::<Circuit>()
        .map(|circuit| commutative_signature(&circuit.root))
        .unwrap_or_else(|_| code.to_string())
}

fn hash_values(values: &[String]) -> String {
    let mut sorted = values.to_vec();
    sorted.sort();
    let mut hasher = Sha256::new();
    for value in sorted {
        hasher.update(value.as_bytes());
        hasher.update(b"\0");
    }
    format!("{:x}", hasher.finalize())
}
