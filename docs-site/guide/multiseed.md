# Multiseed consensus

One run answers "which circuit fits best with this seed". A multiseed run
answers "does the answer survive a different seed".

```bash
eis multiseed \
  --input reproduction/data/spectrum-02.csv \
  --output runs/multiseed \
  --panel standard
```

| panel | seeds | use |
| --- | --- | --- |
| `standard` | 11: 42, 1, 2, …, 10 | scientific consensus |
| `critical` | 20: 42, 1, 2, …, 19 | critical audit |

`--seeds 7,8,9` overrides the panel; `--starts` sets the multistart budget
per seed (1 024 by default).

<AnimFrame caption="Each seed runs the whole analysis; the raw top-1 of each seed is counted by canonical signature.">
  <AnimConsensus />
</AnimFrame>

## Output

The run writes one report per seed and `multiseed_consensus.json` / `.md`
(schema `multiseed-consensus.schema.json`): the per-model frequency across
seeds, the modal top-1 and its frequency, and the consensus state.

| modal top-1 frequency | state |
| --- | --- |
| ≥ 0.80 | `StableSelection` |
| 0.50 – 0.80, or several structural classes | `AmbiguousSelection` |
| < 0.50 | `NoConsensus` |

The validity checks of the [decision cascade](./decision-states) apply before
the consensus: a spectrum whose parameters are not identifiable reports that
state, whatever its seed frequency.

::: warning Frequencies are not probabilities
A model chosen by 9 of 11 seeds is reproducible under this protocol. It is
not 82 % likely to be the true mechanism.
:::

## Aggregating stored runs

`eis aggregate-top5 --input DIR --output OUT` reads every `report.json` under
`DIR` and aggregates their Top-5 by canonical signature, offline, without
refitting.
