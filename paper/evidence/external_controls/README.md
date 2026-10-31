# External controls

Frozen summaries of the external-tool tracks. These are controls, not a
leaderboard.

| directory | tool | control |
| --- | --- | --- |
| `pyimpspec_same_topology/` | pyimpspec 5.2.0 | equation equivalence and same-topology fitting |
| `pyimpspec_same_topology200/`, `...500/` | pyimpspec | sample-size sensitivity |
| `autoeis_same_topology/` | AutoEIS 0.0.44 | same-topology fitting |
| `autoeis_native/` | AutoEIS 0.0.44 | native workflow, 6 spectra, reduced budget |
| `autoeis_native_default/` | AutoEIS 0.0.44 | one-spectrum default check |
| `impedancepy_same_topology/` | impedance.py 1.7.1 | same-topology fitting, 48 spectra |
| `real_same_topology/` | real spectra | same-topology control |
| `same_topology203/`, `same_topology70/` | workspace oracle | synthetic controls |
| `equal_compute_14/` | AutoEIS vs workspace | equal-CPU subset at 60 CPU-s |

The main-text tracks are A (equation), B (same topology), C (harmonized
ranking), D (native workflow) and E (budget curve). Unsupported families are
reported as unsupported, not failed.
