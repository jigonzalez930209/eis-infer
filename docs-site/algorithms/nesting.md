# Nesting repair

If circuit B contains circuit A (B is A plus one element), B can reproduce A
exactly, so its global optimum fits **at least as well**:
RSS(B) ≤ RSS(A), over the same points with the same weights. A violation
proves that the multistart missed B's optimum.

<AnimFrame caption="B fits worse than its submodel A; refitted from A's embedding, it ends at or below RSS_A.">
  <AnimNesting />
</AnimFrame>

## Why it matters

On real banks about a quarter of the nested library pairs were inverted,
with a median 35–59 % higher RMSE, and those misses drove the seed
instability of the decision. A missed optimum is not evidence against a
model.

## Algorithm

1. **Continuation.** Every model is first continued from its best submodel,
   one nesting level at a time (a model continues from submodels already
   continued). The start is the **embedding**: the submodel's fitted values
   on the shared elements and the added element at the value inside its box
   that makes B reproduce A, plus branches with the added element at three
   magnitudes of its box. The refinement is local, with no random starts, so
   it reaches the same optimum whatever the seed.
2. **Repair.** Every inverted B is refitted from the embedding of its best
   inverted submodels, inside B's boxes widened to contain the embedding.
   The new fit is kept only when it is better.
3. **Passes** repeat until no fit improves: an improved A may expose a new
   inversion above it.
4. **Audit.** Inversions that survive are reported as warnings.

`eis_pipeline::pipeline::nesting_repair` · `--no-nesting-repair` disables it.
