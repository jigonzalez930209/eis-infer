# WebAssembly API

The `eis-wasm` crate exposes the engine's circuit language and its
**production fitting path** to JavaScript. Two functions, both JSON in /
JSON out, so the JavaScript side stays thin and the contract is the same in a
browser, a worker and Node.

| function                                | input                      | output                                        |
| --------------------------------------- | -------------------------- | --------------------------------------------- |
| [`parse_circuit(code)`](#parse-circuit) | a circuit code             | a verdict: valid?, parameter count, signature |
| [`fit(request_json)`](#fit)             | a spectrum and one circuit | fitted parameters, curves, residuals          |

::: info What runs in WebAssembly
`fit` performs, for **one circuit you choose**, exactly the computation the
pipeline performs for every candidate: the DRT-derived parameter boxes, the
two-phase multistart (1 024 log-uniform starts by default) and the Levenberg–Marquardt refinement. Candidate generation,
ranking and the decision states run in the [CLI](./cli) and
[Python](./python) interfaces.
:::

## Try it

The playground below loads the real module, checks the circuit with
`parse_circuit` as you type and runs `fit` in a Web Worker on the example
spectrum (`reproduction/data/spectrum-02.csv`). Edit either one.

<ClientOnly>
  <WasmPlayground />
</ClientOnly>

## Build

```bash
rustup target add wasm32-unknown-unknown
cargo install wasm-bindgen-cli --version 0.2.129   # must match Cargo.lock

cargo build --release --target wasm32-unknown-unknown -p eis-wasm
wasm-bindgen --target web --out-dir pkg \
  target/wasm32-unknown-unknown/release/eis_wasm.wasm
```

| `--target` | for                         | load with                        |
| ---------- | --------------------------- | -------------------------------- |
| `web`      | browsers, native ES modules | `await init()` then call         |
| `bundler`  | Vite, webpack, Rollup       | `import { fit } from 'eis-wasm'` |
| `nodejs`   | Node (CommonJS)             | `require('./pkg/eis_wasm.js')`   |

The output is `eis_wasm.js`, `eis_wasm_bg.wasm` (about 1 MB) and the
TypeScript declarations `eis_wasm.d.ts`.

## Loading

::: code-group

```js [Browser (ES module)]
import init, { parse_circuit, fit } from "./pkg/eis_wasm.js";

await init(); // fetches and instantiates eis_wasm_bg.wasm
const verdict = JSON.parse(parse_circuit("R0-p(R1,CPE1)"));
```

```js [Vite / bundler]
// wasm-bindgen --target bundler; Vite needs vite-plugin-wasm
import { parse_circuit, fit } from "./pkg/eis_wasm.js";

const verdict = JSON.parse(parse_circuit("R0-p(R1,CPE1)"));
```

```js [Node]
// wasm-bindgen --target nodejs
const { parse_circuit, fit } = require("./pkg/eis_wasm.js");

const verdict = JSON.parse(parse_circuit("R0-p(R1,CPE1)"));
```

:::

## `parse_circuit` {#parse-circuit}

```ts
function parse_circuit(code: string): string; // JSON CircuitVerdict
```

Parses a code of the [circuit language](/algorithms/circuit-dsl) with the same
grammar and canonical signature as the pipeline. An invalid code is **not an
exception**: it is a verdict with `ok: false`, so an editor can show the error
inline while the user types.

```ts
interface CircuitVerdict {
  ok: boolean;
  error: string | null; // parser message with the position, when !ok
  parameters: number; // depth-first parameter count (0 when !ok)
  signature: string; // physical equivalence signature
  code: string; // canonical code (the parsed node's display form)
  extended: boolean; // uses Wog, Wsg, Gf, Gs or Wsph
}
```

```js
parse_circuit("R0-p(R1,CPE1)-Wo1");
// {"ok":true,"error":null,"parameters":6,"signature":"s(R-p(R,C)-D)",
//  "code":"R0-p(R1,CPE1)-Wo1","extended":false}

parse_circuit("R0-p(R1)");
// {"ok":false,"error":"`p(...)` needs at least two branches (position 9 of 'R0-p(R1)')",
//  "parameters":0,"signature":"","code":"","extended":false}
```

The `signature` is the **structural class**: it ignores element names and
branch order, and maps C and CPE to one class and every diffusion element to
`D`. Two codes with the same signature are variants of one structure (for
example `…-Wo1` and `…-Ws1`), not necessarily the same model. `code` is the display form of the parse, so
it still depends on element names and branch order.

## `fit` {#fit}

```ts
function fit(request_json: string): string; // JSON FitResponse
```

### Request

```ts
interface FitRequest {
  frequencies: number[]; // Hz, > 0, finite
  z_re: number[]; // Ω
  z_im: number[]; // Ω, capacitive arcs negative
  circuit: string; // a valid circuit code
  multistarts?: number; // default 1024
  max_evaluations?: number; // default 100000 (refinement and polish)
  seed?: number; // default 42
  extended_diffusion?: boolean; // default false: allow Wog, Wsg, Gf, Gs, Wsph
}
```

The three arrays must have the same length. Point order is free; the engine
sorts by frequency. A circuit that uses an extended element needs
`extended_diffusion: true`.

### Response

```ts
interface FitResponse {
  ok: boolean;
  error: string | null;
  circuit: string;
  parameters: Parameter[]; // depth-first order of the circuit
  converged: boolean; // the refinement converged
  stalled: boolean; // stationary point the optimiser could not certify
  iterations: number; // LM iterations of the best refinement
  evaluations: number; // objective evaluations of the whole multistart
  relative_rmse: number | null; // RMS of |Z − Ẑ| / |Z|
  rss: number | null; // weighted residual sum of squares
  simulated: CurvePoint[]; // fitted Z at the measured frequencies
  curve: CurvePoint[]; // fitted Z on a dense log grid, for plotting
  residuals: Residual[]; // per measured point
  warnings: string[]; // e.g. "5 parameters are strongly correlated"
  ranges: [number, number][]; // the data-derived box of each parameter
}

interface Parameter {
  name: string; // 'R0', 'CPE1.Q', 'CPE1.n', 'Wo1.R', 'Wo1.tau', …
  value: number;
  std_error: number | null; // from the local covariance
  identifiable: boolean; // relative standard error below 0.5, away from bounds
  at_bound: boolean; // within 0.1 % of its box
}

interface CurvePoint {
  frequency_hz: number;
  z_re: number;
  z_im: number;
}
interface Residual {
  frequency_hz: number;
  relative: number;
}
```

`identifiable` here is the **local** criterion of a single fit. The pipeline's
decision uses the [profile-likelihood](/algorithms/identifiability) check.

### Errors

Every failure returns a response with `ok: false` and an `error` message;
`fit` never throws for bad input. Metrics that do not exist are `null`.

```js
fit("{bad json");
// {"ok":false,"error":"invalid request: key must be a string at line 1 column 2",
//  "circuit":"","parameters":[],"relative_rmse":null, …}
```

| `error` starts with                                            | cause                                                                 |
| -------------------------------------------------------------- | --------------------------------------------------------------------- |
| `invalid request:`                                             | malformed JSON or a missing field                                     |
| `the frequency and impedance arrays must have the same length` | array lengths differ                                                  |
| `the spectrum needs at least three points`                     | fewer than three points                                               |
| `invalid circuit:`                                             | the code does not parse (same message as `parse_circuit`)             |
| `the circuit uses an extended diffusion element`               | `Wog`, `Wsg`, `Gf`, `Gs` or `Wsph` without `extended_diffusion: true` |
| `invalid spectrum:`                                            | a non-finite value or a non-positive frequency                        |
| `the DRT failed:` / `the fit failed:`                          | numerical failure of the auxiliary DRT or the optimiser               |

### Example

```js
const request = {
  frequencies,
  z_re,
  z_im,
  circuit: "R0-p(R1,CPE1)-p(R2,C2)-p(R3,CPE3)",
};
const result = JSON.parse(fit(JSON.stringify(request)));
if (!result.ok) throw new Error(result.error);

result.relative_rmse; // 0.00163
result.parameters[0]; // { name: 'R0', value: 166.0, std_error: 0.51,
//   identifiable: true, at_bound: false }
result.curve.length; // 257 points for the Nyquist and Bode plots
result.warnings; // ['5 parameters are strongly correlated']
```

## Performance

Measured with `reproduction/data/spectrum-02.csv` (36 points, seven-parameter
three-arc circuit) in Node, single thread:

|   `multistarts` |   time | relative RMSE |
| --------------: | -----: | ------------: |
| 1 024 (default) |  3.1 s |   1.63 × 10⁻³ |
|              64 | 0.33 s |   3.12 × 10⁻² |

The 64-start fit is ten times faster and ends in a worse minimum: on circuits
with several arcs, fewer starts can miss the optimum. Use a small budget for
interactive previews and the default for results.

::: warning Run `fit` off the main thread
`fit` is synchronous. A 1 024-start fit blocks the calling thread for
seconds, so in a browser call it from a Web Worker.
:::

### Web Worker

```js
// fit.worker.js
import init, { fit } from "./pkg/eis_wasm.js";

const ready = init();
self.onmessage = async ({ data }) => {
  await ready;
  self.postMessage(JSON.parse(fit(JSON.stringify(data))));
};
```

```js
// main.js
const worker = new Worker(new URL("./fit.worker.js", import.meta.url), {
  type: "module",
});
worker.onmessage = ({ data }) =>
  data.ok ? draw(data.curve) : showError(data.error);
worker.postMessage({ frequencies, z_re, z_im, circuit: "R0-p(R1,CPE1)-Wo1" });
```

## Determinism

The same request (including `seed`) gives the same result on every platform:
the start stream is seeded and the computation has no data-dependent
parallelism in WebAssembly. Change `seed` to check the stability of a fit
across starts.

## Versioning

The JSON contract is the stable interface. Fields may be added; existing
fields keep their meaning. Rebuild the `pkg/` directory after updating the
engine, and keep `wasm-bindgen-cli` at the version of the `wasm-bindgen`
crate in `Cargo.lock`.
