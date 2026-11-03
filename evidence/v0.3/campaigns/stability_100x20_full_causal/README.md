# Seed-transition causal taxonomy

> Generated from the full 100 × 20 campaign at paper-evaluation/development/stability_100x20_full; no refit. Each pair of seeds for one
> spectrum receives one cause. The candidate-set hashes are computed
> from the stored `candidates.json`, or from `ranked` when the run did
> not preserve a separate candidate file; the winner chain is read from
> `ranked` and `decision`.

**Spectra:** 100  
**Pairs:** 19000  
**Classified:** 19000 (100.0 %)  
**Unclassified:** 0

| cause | pairs | share |
| --- | ---: | ---: |
| stable | 14491 | 76.3 % |
| candidate_set_change | 4352 | 22.9 % |
| aicc_order_change | 103 | 0.5 % |
| alias_only | 54 | 0.3 % |

## Reading

`alias_only` means the canonical topology did not change. A
`candidate_set_change` means the generator itself changed the pool.
`different_basins` keeps the same pool but reaches a different local
objective. `aicc_order_change` and `parsimony_promotion_change`
separate the statistical ranking from the policy pass. An
`unresolved_multimodel` pair has different canonical topologies with
no single dominant cause in the stored fields; it is a genuine
multimodel case, not a residual bucket to hide.

The taxonomy is diagnostic. It does not promote a selector or change
the production decision.
