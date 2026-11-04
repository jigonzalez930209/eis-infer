# Quick start

The repository ships two small spectra in `reproduction/data/`.
`spectrum-02.csv` is a three-arc measurement (36 points, 10 Hz – 77 kHz);
`spectrum-01.csv` is an abstention example.

## From the command line <Icon name="terminal" />

```bash
eis analyze \
  --input reproduction/data/spectrum-02.csv \
  --output runs/example \
  --mode full
```

A full run takes a few seconds and writes the [twelve artifacts](./outputs)
to `runs/example/`. The human-readable summary is `final_report.md`:

```text
- input: spectrum-02.csv (36 points, 10.000–77426.4 Hz)
- quality: score 0.700; usable for fitting: true
- Lin-KK: pass (relative RMS 0.0014)
- DRT: 1 peak(s); R_pol 342.606 Ω; R0 168.677 Ω
- decision: qualified (metrological alert) — selected struct_3_mixed
  - warning: the AICc winner has non-identifiable parameters; its topology is
    selected, the individual parameter values are unreliable
```

and the ranked candidates (raw Top-5 of `report.json`):

|   # | circuit                               | ΔAICc | rel. RMSE | identifiable |
| --: | ------------------------------------- | ----: | --------: | ------------ |
|   1 | `R0-p(R1,CPE1)-p(R2,C2)-p(R3,CPE3)`   |  0.00 |   1.63e-3 | no           |
|   2 | `R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` |  2.65 |   1.62e-3 | no           |
|   3 | `R0-p(R1,CPE1)-p(R2,CPE2)-Wo1`        | 23.63 |   1.92e-3 | no           |
|   4 | `R0-p(CPE1,R1-p(CPE2,R2-CPE3))`       | 30.04 |   2.00e-3 | no           |
|   5 | `R0-p(R1,CPE1)-p(R2,CPE2)-W1`         | 93.22 |   3.16e-3 | no           |

The decision state is `ParametersNotIdentifiable`: the three-arc topology is
clearly preferred, but the band (it stops at 10 Hz) cannot determine every
parameter. The report says so, and its hints suggest extending the sweep to
lower frequencies.

::: tip Quick mode
`--mode quick` fits fewer candidates with 32 starts each. It is useful for a
first look; use `full` for results you report.
:::

## From Python <Icon name="python" />

```python
import eis_infer

result = eis_infer.analyze_file("reproduction/data/spectrum-02.csv", mode="full")

result.model_set_state          # 'parameters_not_identifiable'
result.decision_status          # 'qualified'
result.selected_circuit         # 'R0-p(R1,CPE1)-p(R2,C2)-p(R3,CPE3)'
for model in result.top5:
    print(model.rank, model.circuit, model.delta_aicc, model.identifiable)

result.write_html("report.html")   # Nyquist, Bode and the Top-5 table
```

From arrays — frequencies in Hz, complex impedance in ohms, capacitive arcs
with `Z'' < 0`:

```python
import numpy as np
f = np.logspace(-2, 5, 50)
z = 10 + 100 / (1 + 1j * 2 * np.pi * f * 100 * 1e-5)
result = eis_infer.analyze(f, z, mode="quick", seed=42)
```

## From WebAssembly <Icon name="wasm" />

The browser module fits a circuit **you choose** with the production fitting
path:

```js
import init, { parse_circuit, fit } from "./pkg/eis_wasm.js";

await init();
JSON.parse(parse_circuit("R0-p(R1,CPE1)-Wo1"));
// { ok: true, parameters: 6, code: 'R0-p(R1,CPE1)-Wo1', ... }

const result = JSON.parse(
  fit(
    JSON.stringify({
      frequencies,
      z_re,
      z_im,
      circuit: "R0-p(R1,CPE1)",
      multistarts: 256,
    }),
  ),
);
result.parameters; // [{ name: 'R0', value: …, std_error: …, identifiable: true }, …]
result.curve; // dense fitted curve for plotting
```

See the [WebAssembly API](/api/wasm) for the full contract.

## What to read next

- [Reading the report](./outputs): every artifact and field.
- [Decision states](./decision-states): what each state means and what to do.
- [Multiseed consensus](./multiseed): stability across seeds.
