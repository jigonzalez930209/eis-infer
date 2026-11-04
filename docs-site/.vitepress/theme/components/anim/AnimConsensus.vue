<script setup lang="ts">
// Multiseed consensus: each seed of the frozen panel (11 standard, 20
// critical) runs the whole analysis; the raw top-1 of each seed is counted by
// canonical signature. The modal frequency is descriptive, not a probability:
// ≥ 0.80 StableSelection, ≥ 0.50 AmbiguousSelection, otherwise NoConsensus.
const cycle = 12;
const at = (t: number) => (t / cycle).toFixed(3);
const bins = [
  { code: "L-R-2ZARC-Wo", fill: "fa" },
  { code: "R-2ZARC-Wo", fill: "fb" },
  { code: "L-R-3ZARC", fill: "fc" },
];
const votes = [0, 0, 1, 0, 0, 2, 0, 0, 1, 0, 0]; // 8 / 11 = 0.73
const count = [0, 0, 0];
const drops = votes.map((b, i) => ({
  b,
  level: count[b]++,
  t: 0.6 + i * 0.6,
  seed: i,
}));
const binX = (b: number) => 330 + b * 96;
const levelY = (l: number) => 228 - l * 18;
</script>

<template>
  <svg viewBox="0 0 640 270" role="img" aria-label="Multiseed consensus">
    <text x="30" y="28" font-weight="600">standard panel: 11 seeds</text>
    <g v-for="d in drops" :key="d.seed">
      <rect
        :x="30 + (d.seed % 6) * 44"
        :y="44 + Math.floor(d.seed / 6) * 40"
        width="36"
        height="28"
        rx="6"
        class="muted fbg"
      />
      <text
        :x="48 + (d.seed % 6) * 44"
        :y="62 + Math.floor(d.seed / 6) * 40"
        text-anchor="middle"
        class="small"
      >
        s{{ d.seed + 1 }}
      </text>
      <circle r="7" :class="bins[d.b].fill" opacity="0">
        <animate
          attributeName="opacity"
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          values="0;0;1;1"
          :keyTimes="`0;${at(d.t)};${at(d.t + 0.05)};1`"
        />
        <animateMotion
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          :path="`M${48 + (d.seed % 6) * 44},${58 + Math.floor(d.seed / 6) * 40} L${binX(d.b)},${levelY(d.level)}`"
          keyPoints="0;0;1;1"
          :keyTimes="`0;${at(d.t)};${at(d.t + 0.5)};1`"
          calcMode="linear"
        />
      </circle>
    </g>
    <g v-for="(bin, b) in bins" :key="bin.code">
      <rect
        :x="binX(b) - 30"
        y="40"
        width="60"
        height="198"
        rx="6"
        class="grid"
      />
      <text
        :x="binX(b)"
        y="256"
        text-anchor="middle"
        class="mono"
        style="font-size: 9.5px"
      >
        {{ bin.code }}
      </text>
    </g>
    <line
      x1="296"
      :y1="levelY(0) - 18 * 8.8 + 9"
      x2="620"
      :y2="levelY(0) - 18 * 8.8 + 9"
      class="a"
      stroke-dasharray="4 3"
    />
    <text x="620" :y="levelY(0) - 18 * 8.8 + 3" text-anchor="end" class="small">
      0.80 · stable
    </text>
    <line
      x1="296"
      :y1="levelY(0) - 18 * 5.5 + 9"
      x2="620"
      :y2="levelY(0) - 18 * 5.5 + 9"
      class="c"
      stroke-dasharray="4 3"
    />
    <text x="620" :y="levelY(0) - 18 * 5.5 + 3" text-anchor="end" class="small">
      0.50 · consensus
    </text>

    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="0;0;1;1"
        :keyTimes="`0;${at(7.8)};${at(8.2)};1`"
      />
      <text x="30" y="160" font-weight="600">modal top-1: 8 / 11 = 0.73</text>
      <text x="30" y="180">→ AmbiguousSelection</text>
      <text x="30" y="200" class="small">
        seed frequencies are descriptive,
      </text>
      <text x="30" y="214" class="small">not probabilities of truth</text>
    </g>
  </svg>
</template>
