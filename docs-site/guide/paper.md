# The paper

**Topological instability, predictive disagreement and parameter
identifiability in automated equivalent-circuit analysis of impedance
spectra.** José Iván González, Romina Carballo, María Celina Bonetto, Santiago
Sobral and Eduardo Mayo Yanes. Manuscript submitted to the *Journal of The
Electrochemical Society*.

The paper uses this engine as an instrument to ask whether reporting one
equivalent circuit is justified. Its five propositions:

1. **The winner is more stable than the competition.** In 100 battery spectra
   and 20 seeds, the selected circuit was the same in every seed for 79 spectra,
   the five-model set only for 53.
2. **Candidate discovery dominates the observed instability.** Nearly every
   change between seeds is a candidate that one seed found and another did not.
3. **A stable topology is not an identifiable one.** Stable selections often
   have parameters that the data do not determine.
4. **Predictive disagreement is not predictive error.** Competing circuits can
   disagree where none is wrong, and agree where all are.
5. **Abstention is part of the inference.** In a sealed test, `Resolved` named
   the generating circuit in 59 of 65 synthetic spectra, but measured spectra
   rarely support one circuit.

The limits are reported as results: report coverage on unseen measured spectra
of known banks was 76 %, below a 90 % target, and on public dummy-cell
measurements the default ranking did not recover the schematic network
([Limitations](./limitations)).

## Where everything is

| item | location in the repository |
| --- | --- |
| manuscript and supplementary material | `paper/MANUSCRIPT.pdf`, `paper/SUPPLEMENT.pdf` |
| every published number | `paper/results_registry.json` (index: `paper/FINAL_NUMBERS.md`) |
| tables and figures, regenerated from evidence | `paper/tables/final/`, `paper/figures/final/` |
| sealed-test protocols and opening records | `paper/protocols/`, `paper/manifests/` |
| evaluated spectra, labels and manifests | `datasets/` |
| the complete normalised corpus | [doi:10.5281/zenodo.25241406](https://doi.org/10.5281/zenodo.25241406) |
| the archived repository (software) | [doi:10.5281/zenodo.25250501](https://doi.org/10.5281/zenodo.25250501) |
| reproduction | [Reproducibility](./reproducibility), `make check`, `make smoke` |

## How to cite

See `CITATION.cff` in the repository. Cite the software as
doi:10.5281/zenodo.25250501 and the corpus as doi:10.5281/zenodo.25241406.

## Acknowledgments

The authors thank the Universidad de Buenos Aires and the Consejo Nacional de
Investigaciones Científicas y Técnicas (CONICET).
