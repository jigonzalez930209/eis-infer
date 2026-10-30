//! Deterministic Multiseed Consensus Fit (DMCF).

mod run;
mod types;
pub use run::{consensus_from_evidence, run_multiseed};
pub use types::{
    ConsensusDecision, ConsensusModel, MultiseedConsensus, MultiseedReport, SeedFailure, SeedPanel,
    CRITICAL_SEEDS, PROTOCOL, STANDARD_SEEDS,
};

#[cfg(test)]
mod tests;
