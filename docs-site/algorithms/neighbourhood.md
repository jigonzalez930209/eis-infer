# Neighbourhood search

The library may lack the exact circuit, while a circuit **one edit away**
from a good fit explains the data better. After the library pass, the engine
fits the one-edit neighbours of the best models and keeps only those with
evidence.

<AnimFrame caption="One-edit moves around the leader; teal neighbours earn their place by Akaike evidence, the rest leave no trace.">
  <AnimNeighbourhood />
</AnimFrame>

## Moves

Element substitutions within a class (C ↔ CPE, Wo ↔ Ws ↔ W), additions
(a series L, R or diffusion element, a parallel RC/RCPE block), and
reductions (removing an element). With `--extended-diffusion` the moves
include the generalised elements.

## Search

1. Rank the library fits. The parents are the leader and the runners-up
   among the three best distinct models; the leader contributes every move,
   the others their reductions. The best model with a diffusion element is
   explored with every move, wherever it ranks.
2. Fit each neighbour warm-started from the parent's solution
   (256 random starts plus the warm start), at most 16 per round.
3. A second round runs only around a neighbour that took the lead.
4. A neighbour already in the library is not fitted twice unless its fit is
   out of contention — then it is refitted from the warm start and the better
   fit kept.

## Admission

A neighbour joins the pool only when

- it beats its **parent** by ΔAICc ≥ 2 (a saved parameter alone is worth
  about 2.2, so a reduction that costs no fit qualifies), and by more than the
  parsimony window if it **adds a diffusion element**;
- at the end, it beats the **best library model** by ΔAICc ≥ 2.

A neighbour inside the tie of the library answer would change nothing but the
stability: which equivalent variant the search reaches depends on the seed.

`eis_pipeline::pipeline::neighbourhood` · `--no-neighbours` disables it.
