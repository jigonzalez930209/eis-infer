# Introduction

EIS-Infer analyses electrochemical impedance spectra inside a declared library
of equivalent circuits. It fits every candidate thoroughly, ranks them, and
then reports **what the data can and cannot decide**: which circuits compete,
whether the choice survives a different random seed, whether the competitors
predict the same impedance where they were not fitted, and which parameters
are determined.

## Why a model set

Most fitting tools return one circuit. On real spectra that answer is often
not unique:

- several circuits fit within the measurement noise;
- the circuit that wins can change with the optimiser's random seed;
- a well-determined parameter in one circuit can take a different value in an
  equally good circuit;
- the competitors can agree inside the measured band and disagree outside it.

EIS-Infer makes these facts part of the result instead of hiding them behind
a single selection.

<CardGrid>
  <Card title="Candidate set and Top-5" icon="rank">
    The raw AICc order, the production choice and the parsimony window.
  </Card>
  <Card title="Stability" icon="seeds">
    The same analysis over a frozen panel of seeds, with a descriptive consensus.
  </Card>
  <Card title="Identifiability" icon="target">
    Profile-likelihood checks, conditioned on the circuit.
  </Card>
  <Card title="Prediction" icon="envelope">
    Disagreement of the Top-5 on held-out frequencies.
  </Card>
  <Card title="Decision state" icon="decision">
    One of eleven states, with reason codes, including principled abstentions.
  </Card>
  <Card title="Audit trail" icon="report">
    Twelve artifacts per run, a decision trace and a reproducibility manifest.
  </Card>
</CardGrid>

## What it does not claim

- It does not identify a unique physical mechanism from a single spectrum.
- It searches a declared library and its one-edit neighbourhood, not every
  possible circuit.
- Seed frequencies and decision states are descriptive; they are not
  calibrated probabilities.
- It does not produce calibrated predictive intervals.

See [Limitations](./limitations) for the complete boundary.

## The pieces

| piece       | what it is                                                     |
| ----------- | -------------------------------------------------------------- |
| `eis`       | the command-line tool (crate `eis-pipeline`)                   |
| `eis_infer` | the Python package, native extension or binary driver          |
| `eis-wasm`  | the WebAssembly module: circuit parsing and the production fit |
| `eis-core`  | spectra, ingestion, the circuit language, impedance            |
| `eis-fit`   | quality control, Lin-KK, DRT, fitting, ranking, uncertainty    |
| `eis-ml`    | optional candidate proposals from a trained model              |

## Next steps

- [Install](./installation) the interface you need.
- Run the [quick start](./quick-start) on the example spectra.
- Read [the pipeline](/algorithms/) to see what happens to a spectrum.
