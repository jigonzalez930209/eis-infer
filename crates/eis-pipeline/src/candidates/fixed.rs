//! An explicit candidate set, in place of the library.

use super::{data_ranges, Candidate};
use eis_core::{Circuit, Spectrum};
use eis_fit::drt::DrtReport;
use std::collections::HashSet;

/// An explicit candidate set: exactly the circuits in `codes`, with the
/// data-derived boxes, tagged with the `user` source.
///
/// A harmonized comparison with another tool fits the same circuits in
/// both; the engine still ranks them with its own AICc and policy.
/// Duplicates (by topology) keep their first spelling.
///
/// # Errors
///
/// Fails when a code does not parse; an empty list is an error too.
pub fn fixed_candidates(
    codes: &[String],
    spectrum: &Spectrum,
    drt: &DrtReport,
) -> anyhow::Result<Vec<Candidate>> {
    anyhow::ensure!(!codes.is_empty(), "the explicit candidate set is empty");
    let mut seen = HashSet::new();
    let mut candidates = Vec::with_capacity(codes.len());
    for code in codes {
        let circuit: Circuit = code
            .parse()
            .map_err(|error| anyhow::anyhow!("invalid candidate '{code}': {error:#}"))?;
        if !seen.insert(eis_core::commutative_signature(&circuit.root)) {
            continue;
        }
        let ranges = data_ranges(&circuit, spectrum, drt);
        candidates.push(Candidate {
            name: circuit.code.clone(),
            circuit,
            ranges,
            sources: vec!["user".to_string()],
        });
    }
    Ok(candidates)
}
