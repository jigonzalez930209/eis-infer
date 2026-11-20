//! The union of independent search passes.
//!
//! Which neighbour joins the pool, and which optimum a 10–13 parameter model
//! reaches, depend on the seed: a neighbour is admitted against its parent's
//! fit, and a multistart of a large model lands in a different basin from
//! one seed to the next. Voting between whole analyses does not remove
//! either source (the consensus passes, `pipeline::analyze`). The union does:
//! every model any pass reached competes, each with the best fit any pass
//! found for it, so the decision sees the models of all searches and the
//! best optimum of each, not the luck of one.

use eis_core::commutative_signature;
use std::collections::HashMap;

use super::fit_pool::FitPool;

impl FitPool {
    /// Merges the pools of independent passes over the same library (the
    /// first `library` entries of every pool). Entries are identified by
    /// their commutative topology; each keeps the fit with the lowest
    /// weighted RSS over the passes (a failed fit loses), with its own
    /// candidate and diagnostics. The library entries come first, in their
    /// order, so the merged pool keeps a library prefix; its length is
    /// returned beside the pool.
    pub(super) fn union(passes: Vec<FitPool>, library: usize) -> (FitPool, usize) {
        let mut entries = Vec::new();
        let mut warnings = Vec::new();
        for pool in passes {
            debug_assert!(pool.candidates.len() >= library);
            let rows = pool
                .candidates
                .into_iter()
                .zip(pool.fits)
                .zip(pool.diagnostics)
                .enumerate()
                .map(|(index, ((candidate, fit), diagnostics))| {
                    (index >= library, candidate, fit, diagnostics)
                });
            entries.extend(rows);
            for warning in pool.warnings {
                if !warnings.contains(&warning) {
                    warnings.push(warning);
                }
            }
        }
        // Stable: the library prefix first, in pass and index order.
        entries.sort_by_key(|entry| entry.0);
        let mut merged = FitPool {
            warnings,
            ..FitPool::default()
        };
        let mut index_of: HashMap<String, usize> = HashMap::new();
        let mut merged_library = 0;
        for (neighbour, candidate, fit, diagnostics) in entries {
            let signature = commutative_signature(&candidate.circuit.root);
            match index_of.get(&signature) {
                Some(&index) => {
                    let better = fit.as_ref().is_some_and(|fit| {
                        merged.fits[index]
                            .as_ref()
                            .is_none_or(|current| fit.rss < current.rss)
                    });
                    if better {
                        merged.candidates[index] = candidate;
                        merged.fits[index] = fit;
                        merged.diagnostics[index] = diagnostics;
                    }
                }
                None => {
                    merged_library += usize::from(!neighbour);
                    index_of.insert(signature, merged.candidates.len());
                    merged.candidates.push(candidate);
                    merged.fits.push(fit);
                    merged.diagnostics.push(diagnostics);
                }
            }
        }
        (merged, merged_library)
    }
}
