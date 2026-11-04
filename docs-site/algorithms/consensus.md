# Multiseed consensus

A single seed's answer can be an accident of the starting points. The
multiseed protocol runs the complete analysis over a frozen panel of seeds and
aggregates the results by canonical signature.

<AnimFrame caption="Eleven seeds vote; the modal model is chosen by 8 of 11 (0.73): AmbiguousSelection.">
  <AnimConsensus />
</AnimFrame>

## Protocol

1. Run the analysis with each seed of the panel (standard: 42, 1, …, 10;
   critical: 42, 1, …, 19), each at the full multistart budget.
2. Aggregate the raw Top-K of every seed by canonical signature: per model,
   the seed frequency, top-1 and top-3 counts, mean and median rank, AICc
   statistics, certification and identifiability counts.
3. Classify every pair of consecutive seeds: stable, a change of the
   candidate set, an AICc reorder of the same set, or an unresolved
   transition.
4. Report the modal top-1, its frequency, the pairwise Jaccard overlap of the
   Top-5 sets and Kendall's τ of their orders.

## Reading the frequencies

The frequency of a model is the fraction of seeds whose top-1 it is. It is
**descriptive**: it measures reproducibility under the protocol, not the
probability that the circuit is the true mechanism.

| modal frequency | state |
| --- | --- |
| ≥ 0.80 | `StableSelection` |
| ≥ 0.50, or several structural classes | `AmbiguousSelection` |
| < 0.50 | `NoConsensus` |

## Where instability comes from

Seed-to-seed changes are mostly changes of the **candidate set**: a
neighbour that one seed admits and another does not, because its evidence
over the library sits near the admission threshold. Reorders of an unchanged
set are rare, thanks to the nesting-consistent fitting.

`eis multiseed` · `eis_pipeline::multiseed::{run_multiseed, consensus_from_evidence}` ·
`eis_pipeline::report::model::analysis::AggregatedTop5`
