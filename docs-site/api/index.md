# API overview

One Rust engine, four ways to call it. The **WebAssembly** module is the
recommended entry point for applications that run in a browser or need a
zero-install fit; the **CLI** and **Python** interfaces run the complete
analysis.

<CardGrid>
  <Card title="WebAssembly" icon="wasm" link="/api/wasm">
    <code>parse_circuit</code> and <code>fit</code>: the circuit language and the production fit, JSON in and out, with a live playground.
  </Card>
  <Card title="Python" icon="python" link="/api/python">
    <code>analyze</code>, <code>analyze_file</code> and a typed <code>Analysis</code> with the Top-5, the decision and an HTML report.
  </Card>
  <Card title="Command line" icon="terminal" link="/api/cli">
    Eight subcommands: analysis, multiseed consensus, diagnostics, benchmarks and a directory watcher.
  </Card>
  <Card title="Rust crates" icon="rust" link="/api/rust/">
    <code>eis-core</code>, <code>eis-fit</code> and <code>eis-pipeline</code>: every public function and type.
  </Card>
  <Card title="Report schema" icon="json" link="/api/report-schema">
    The JSON contracts every interface returns.
  </Card>
</CardGrid>

## What each interface can do

| capability | WebAssembly | Python | CLI | Rust |
| --- | :---: | :---: | :---: | :---: |
| parse and validate a circuit code | ✓ | — | — | ✓ |
| fit one chosen circuit | ✓ | — | ✓ (`--candidates`) | ✓ |
| full analysis (QC, Lin-KK, DRT, library, ranking, decision) | — | ✓ | ✓ | ✓ |
| decision state and reason codes | — | ✓ | ✓ | ✓ |
| predictive split | — | ✓ (`extra_args`) | ✓ | ✓ |
| multiseed consensus | — | — | ✓ | ✓ |
| HTML report | — | ✓ | — | — |
| report artifacts on disk | — | ✓ (binary backend) | ✓ | ✓ |
| runs without installation | ✓ | — | — | — |

## Conventions shared by every interface

- Frequencies in hertz, impedance in ohms, **capacitive arcs with
  `Z'' < 0`**.
- Parameters in the depth-first order of the
  [circuit language](/algorithms/circuit-dsl), named `R0`, `CPE1.Q`,
  `CPE1.n`, `Wo1.R`, `Wo1.tau`, …
- The same seed gives the same result.
- An abstention is a result with a reason, never an exception.
