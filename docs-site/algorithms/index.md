# The pipeline

`eis_pipeline::analyze` runs ten stages. Each one either adds evidence to the
report or stops the analysis with a reason code; a stopped spectrum stays in
every denominator.

<AnimFrame caption="The token visits the ten stages; each stage is a page of this section.">
  <AnimPipeline />
</AnimFrame>

| # | stage | question | page |
| ---: | --- | --- | --- |
| 1 | Ingest | what was measured, in which convention? | [Ingestion and quality](./quality) |
| 2 | Quality | is this a valid measurement? | [Ingestion and quality](./quality) |
| 3 | Lin-KK | is it consistent with a causal, linear, stable system? | [Lin-KK](./lin-kk) |
| 4 | DRT | which time constants are present? | [DRT](./drt) |
| 5 | Candidates | which circuits are worth fitting? | [Candidate generation](./candidates) |
| 6 | Multistart | what is each circuit's best fit? | [Multistart](./multistart), [LM](./levenberg-marquardt) |
| 7 | Nesting | does every model fit at least as well as its submodels? | [Nesting repair](./nesting) |
| 8 | Neighbours | is there evidence one edit away? | [Neighbourhood search](./neighbourhood) |
| 9 | Rank | which models compete, in which order? | [Certification and ranking](./ranking) |
| 10 | Decision | what can be concluded? | [Identifiability](./identifiability), [Prediction](./prediction), [Decision](./decision) |

## Principles

- **The measurement is never modified.** Corrections (sign convention,
  duplicates) are recorded transformations; outliers are reported, not removed.
- **Two scopes.** Quality and Lin-KK judge the full measurement; a predictive
  split restricts only the modelling to the training frequencies.
- **Every rate keeps its denominator.** Failures carry a reason code and are
  never silently dropped.
- **Determinism.** Same input, configuration and seed → same report, with any
  number of threads.

## Code map

| stage | crate · module |
| --- | --- |
| ingest, circuit language, impedance | `eis_core::{ingest, circuit, element, canonical}` |
| quality, Lin-KK, DRT | `eis_fit::{quality, kk, drt}` |
| fitting, certification, ranking | `eis_fit::{fitting, stats}` |
| identifiability, uncertainty | `eis_fit::uncertainty` |
| candidates, nesting, neighbours | `eis_pipeline::{candidates, pipeline::nesting_repair, pipeline::neighbourhood}` |
| decision states, envelope | `eis_pipeline::report::model::analysis` |
