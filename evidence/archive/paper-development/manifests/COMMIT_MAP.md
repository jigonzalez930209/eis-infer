# Commit identifiers before 2026-11-10

On 2026-11-10 the history of `main` was rewritten once to edit commit
messages. No file changed: every rewritten commit keeps its tree, its author,
its dates and its subject, so the content that each sealed record points to is
the same. Only the commit identifiers changed.

The protocols, manifests, opening records, evidence summaries and the results
registry keep the identifiers they recorded at the time; they are records and
are not edited. `commit-map.tsv` maps each earlier identifier of the published
history to the current one (old, new, subject), for example:

| recorded | current | role |
| --- | --- | --- |
| `f848220` | `0393674` | the released engine (sealed test and physical-circuit test) |
| `fec2c6f` | `e7e6566` | the later build of the instrument-accuracy re-evaluation |
| `88b1225` | `d727dc9` | binding commit of the sealed test |
| `8a1b7f5` | `526ae56` | binding commit of the physical-circuit test |

To check a record, look up its identifier in `commit-map.tsv` and compare the
tree: `git rev-parse <current>^{tree}` is the tree that the recorded commit had.

**Binary hashes.** The evaluation build (`scripts/build-eval.sh`) embeds the
commit identifier in the binary through `EIS_GIT_COMMIT`. To reproduce a
recorded binary hash, such as `79d228d6…` of the released engine, check out the
current commit and set `EIS_GIT_COMMIT` to the identifier recorded in the
manifest before building.
