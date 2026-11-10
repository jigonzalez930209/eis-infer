<script setup lang="ts">
// The decision cascade: the rules are tried in order and the first that
// matches names the state. Rules 1–9 are the validity axis (a run that passes
// them is Resolved); 10–12 are the consensus axis. Three example spectra fall
// through it.
const cycle = 15;
const at = (t: number) => (t / cycle).toFixed(4);
const gates = [
  ["DataInvalid", "QC, Lin-KK or drift fails"],
  ["TrainSubsetInsufficient", "split left too little"],
  ["LibraryInsufficient", "no certified fit ≤ 0.10"],
  ["OptimizationUnresolved", "seeds disagree > 5 %"],
  ["PredictionUnstable", "|ΔZ|/|Z| > 0.20"],
  ["ParametersNotIdentifiable", "primary not identifiable"],
  ["TopologyDependent", "mixed inside ΔAICc ≤ 8"],
  ["PredictivelyEquivalent", "competitors agree"],
  ["NoiseCorrelated", "residuals correlated"],
  ["NoConsensus", "modal top-1 < 0.50"],
  ["AmbiguousSelection", "modal top-1 < 0.80"],
  ["StableSelection", "modal top-1 ≥ 0.80"],
];
const rowY = (i: number) => 22 + i * 21.5;
const examples = [
  { stop: 0, facts: ["Lin-KK: drift during the sweep", "F = 41 > 15"] },
  { stop: 6, facts: ["Top-1 identifiable", "a supported rival is not"] },
  { stop: 11, facts: ["every check passed", "modal top-1 = 0.91"] },
];
const slot = cycle / examples.length;
const track = (() => {
  const values: string[] = [];
  const times: string[] = [];
  examples.forEach((ex, k) => {
    const t0 = k * slot;
    values.push(
      `${rowY(0) - 22}`,
      `${rowY(0) - 22}`,
      `${rowY(ex.stop)}`,
      `${rowY(ex.stop)}`,
    );
    times.push(
      at(t0),
      at(t0 + 0.4),
      at(t0 + 0.4 + 0.25 * (ex.stop + 1)),
      at(t0 + slot - 0.05),
    );
  });
  values.push(`${rowY(0) - 22}`);
  times.push("1");
  return { values: values.join(";"), keyTimes: times.join(";") };
})();
const highlight = (k: number) => {
  const t0 = k * slot;
  const a = t0 + 0.4 + 0.25 * (examples[k].stop + 1);
  return {
    values: "0;0;1;1;0;0",
    keyTimes: `0;${at(a)};${at(a + 0.15)};${at(t0 + slot - 0.2)};${at(t0 + slot - 0.05)};1`,
  };
};
</script>

<template>
  <svg viewBox="0 0 640 270" role="img" aria-label="The decision cascade">
    <g v-for="(g, i) in gates" :key="g[0]">
      <rect
        x="40"
        :y="rowY(i) - 9"
        width="330"
        height="18"
        rx="5"
        class="grid"
      />
      <text x="50" :y="rowY(i) + 4" class="mono" style="font-size: 10.5px">
        {{ i + 1 }}. {{ g[0] }}
      </text>
      <text x="362" :y="rowY(i) + 4" text-anchor="end" class="small">
        {{ g[1] }}
      </text>
    </g>
    <g v-for="(ex, k) in examples" :key="k" opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="highlight(k)"
      />
      <rect
        x="40"
        :y="rowY(ex.stop) - 9"
        width="330"
        height="18"
        rx="5"
        class="a"
        stroke-width="2.4"
      />
      <text x="400" y="110" font-weight="600">
        spectrum {{ ["A", "B", "C"][k] }} → {{ gates[ex.stop][0] }}
      </text>
      <text x="400" y="130" class="small">{{ ex.facts[0] }}</text>
      <text x="400" y="146" class="small">{{ ex.facts[1] }}</text>
    </g>
    <circle cx="28" r="7" class="fc">
      <animate
        attributeName="cy"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        :values="track.values"
        :keyTimes="track.keyTimes"
      />
    </circle>
    <text x="400" y="40" class="small">first matching rule wins;</text>
    <text x="400" y="54" class="small">rules 10–12 need several seeds</text>
    <text x="400" y="68" class="small">
      (the consensus axis, eis multiseed)
    </text>
  </svg>
</template>
