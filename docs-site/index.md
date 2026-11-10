---
layout: home

hero:
  name: EIS-Infer
  text: Equivalent circuits you can audit
  tagline: A multimodel engine for electrochemical impedance spectra. It reports the competing circuits, how stable they are across seeds, where they disagree and which parameters the data actually determine — or why it abstains.
  image:
    src: /logo.svg
    alt: EIS-Infer
  actions:
    - theme: brand
      text: Get started
      link: /guide/
    - theme: alt
      text: Algorithms
      link: /algorithms/
    - theme: alt
      text: WebAssembly API
      link: /api/wasm

features:
  - icon:
      src: /icons/layers.svg
    title: A model set, not a single answer
    details: The raw Top-5 by an effective AICc, the production choice, the support set, and nine validity checks with reason codes — every number with its denominator.
  - icon:
      src: /icons/shield.svg
    title: Data checked before it is fitted
    details: Quality control, Lin-KK and a drift test run on the full spectrum; a runs test flags residuals too correlated for the ranking to name one circuit.
  - icon:
      src: /icons/dice.svg
    title: Thorough, reproducible fitting
    details: 1 024 log-uniform Levenberg–Marquardt starts per candidate, nesting-consistent fits, and the same result for the same seed.
  - icon:
      src: /icons/target.svg
    title: Parameters read inside their circuit
    details: Profile-likelihood identifiability for every supported model, and an explicit flag when the interpretation depends on the topology.
  - icon:
      src: /icons/envelope.svg
    title: Prediction where the model was not fitted
    details: Deterministic frequency splits measure how far the competing circuits disagree on held-out frequencies.
  - icon:
      src: /icons/wasm.svg
    title: Rust core, three front doors
    details: A command-line tool, a Python package and a WebAssembly module — the same engine and the same defaults behind each.
---

<div class="mx-auto max-w-[1152px] px-6 pb-16 sm:px-12 lg:px-16">

## Choose your interface

<CardGrid>
  <Card title="WebAssembly" icon="wasm" link="/api/wasm">
    Parse circuit codes and run the production fit in the browser or in Node. JSON in, JSON out.
  </Card>
  <Card title="Python" icon="python" link="/api/python">
    <code>eis_infer.analyze(f, Z)</code> returns a typed result, a Top-5 and an HTML report.
  </Card>
  <Card title="Command line" icon="terminal" link="/api/cli">
    <code>eis analyze</code>, <code>eis multiseed</code>, <code>eis diagnose</code> and the benchmark tools.
  </Card>
</CardGrid>

## How a spectrum is analysed

<AnimFrame caption="The ten stages of one analysis. Each stage is described in the Algorithms section.">
  <AnimPipeline />
</AnimFrame>

</div>
