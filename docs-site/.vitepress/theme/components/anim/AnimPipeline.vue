<script setup lang="ts">
// The ten stages of `eis_pipeline::analyze`, laid out as a snake; a token
// travels the path and each stage lights up while the token is inside it.
const stages = [
  ["Ingest", "normalise, sign"],
  ["Quality", "full spectrum"],
  ["Lin-KK", "runs test"],
  ["DRT", "peaks → boxes"],
  ["Candidates", "library tiers"],
  ["Multistart", "LM, 1 024 starts"],
  ["Nesting", "RSS_B ≤ RSS_A"],
  ["Neighbours", "one-edit, ΔAICc ≥ 2"],
  ["Rank", "AICc, Top-5"],
  ["Decision", "state + reasons"],
];
const W = 104;
const H = 54;
const x = (i: number) => 26 + (i < 5 ? i : 9 - i) * 122;
const y = (i: number) => (i < 5 ? 34 : 172);
const cycle = 11;
// The token visits the box centres, one stage per second, then rests.
const path = stages
  .map((_, i) => `${i ? "L" : "M"}${x(i) + W / 2},${y(i) + H / 2}`)
  .join(" ");
// Cumulative arc length at each centre, so the token reaches stage i at
// time i/11 of the cycle whatever the segment lengths are.
const centres = stages.map((_, i) => [x(i) + W / 2, y(i) + H / 2]);
const lengths = centres.map((_, i) =>
  i === 0
    ? 0
    : Math.hypot(
        centres[i][0] - centres[i - 1][0],
        centres[i][1] - centres[i - 1][1],
      ),
);
const total = lengths.reduce((sum, value) => sum + value, 0);
let run = 0;
const points = lengths.map((value) => ((run += value) / total).toFixed(4));
const keyPoints = [...points, "1"].join(";");
const keyTimes = [...stages.map((_, i) => (i / 11).toFixed(4)), "1"].join(";");
// Stage i glows while the token is within half a step of its centre.
const glow = (i: number) => {
  const a = Math.max(0, (i - 0.45) / 11).toFixed(4);
  const b = ((i + 0.45) / 11).toFixed(4);
  return { values: "0;0;1;1;0;0", keyTimes: `0;${a};${a};${b};${b};1` };
};
</script>

<template>
  <svg
    viewBox="0 0 640 260"
    role="img"
    aria-label="The analysis pipeline, stage by stage"
  >
    <path :d="path" class="grid" stroke-width="3" stroke-dasharray="2 6" />
    <g v-for="(stage, i) in stages" :key="stage[0]">
      <rect
        :x="x(i)"
        :y="y(i)"
        :width="W"
        :height="H"
        rx="10"
        class="muted fbg"
        stroke-width="1.5"
      />
      <rect
        :x="x(i)"
        :y="y(i)"
        :width="W"
        :height="H"
        rx="10"
        class="a"
        stroke-width="2.5"
        opacity="0"
      >
        <animate
          attributeName="opacity"
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          :values="glow(i).values"
          :keyTimes="glow(i).keyTimes"
        />
      </rect>
      <text
        :x="x(i) + W / 2"
        :y="y(i) + 23"
        text-anchor="middle"
        font-weight="600"
      >
        {{ stage[0] }}
      </text>
      <text :x="x(i) + W / 2" :y="y(i) + 40" text-anchor="middle" class="small">
        {{ stage[1] }}
      </text>
      <text :x="x(i) + 8" :y="y(i) - 6" class="small">{{ i + 1 }}</text>
    </g>
    <circle r="7" class="fa">
      <animateMotion
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        :path="path"
        :keyPoints="keyPoints"
        :keyTimes="keyTimes"
        calcMode="linear"
      />
    </circle>
    <text x="320" y="138" text-anchor="middle" class="small">
      a failure at any stage keeps the spectrum in the denominator with a reason
      code
    </text>
  </svg>
</template>
