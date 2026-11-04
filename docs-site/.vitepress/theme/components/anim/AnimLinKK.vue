<script setup lang="ts">
// Lin-KK fits a ladder of RC elements with fixed time constants; the
// residuals are then read twice: their size (relative RMS against 2 % and 5 %)
// and their sign pattern (Wald–Wolfowitz runs test). Phase 1: large but random
// signs, noise → conditional_pass. Phase 2: one long run of each sign →
// structured, Kramers–Kronig inconsistent → fail.
const cycle = 12;
const at = (t: number) => (t / cycle).toFixed(3);
const n = 18;
const pts = Array.from({ length: n }, (_, i) => {
  const a = (Math.PI * (i + 0.5)) / n;
  return {
    x: 120 + 200 - 200 * Math.cos(a) * 0.5 - 100,
    y: 118 - 82 * Math.sin(a),
  };
});
const fit =
  "M" +
  pts.map((p) => `${p.x.toFixed(1)},${(p.y + 1.5).toFixed(1)}`).join(" L");
const noise = [
  0.8, -0.6, 0.9, -1, 0.5, 0.7, -0.9, 0.6, -0.8, 1, -0.5, 0.7, -0.9, -0.6, 0.8,
  -0.7, 0.9, -0.6,
];
const trend = Array.from({ length: n }, (_, i) =>
  i < 9 ? 0.55 + 0.05 * i : -0.95 + 0.04 * (i - 9),
);
const bar = (h: number, i: number) => {
  const x = 372 + i * 13;
  const height = Math.abs(h) * 38;
  return { x, y: h > 0 ? 196 - height : 196, height };
};
// Phase visibility: noise bars 0–5.6 s, structured bars 6–11.6 s.
const phase1 = {
  values: "0;1;1;0;0;0",
  keyTimes: `0;${at(1.4)};${at(5.6)};${at(6)};${at(11.6)};1`,
};
const phase2 = {
  values: "0;0;0;1;1;0",
  keyTimes: `0;${at(1.4)};${at(6)};${at(6.4)};${at(11.6)};1`,
};
</script>

<template>
  <svg
    viewBox="0 0 640 270"
    role="img"
    aria-label="Lin-KK validation and the runs test"
  >
    <text x="30" y="22" font-weight="600">measurement and RC-ladder fit</text>
    <line x1="30" y1="122" x2="330" y2="122" class="muted" />
    <circle
      v-for="(p, i) in pts"
      :key="i"
      :cx="p.x"
      :cy="p.y"
      r="3.6"
      class="fb"
    />
    <path
      :d="fit"
      class="a"
      stroke-width="2.2"
      stroke-dasharray="600"
      stroke-dashoffset="600"
    >
      <animate
        attributeName="stroke-dashoffset"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="600;0;0"
        :keyTimes="`0;${at(1.4)};1`"
      />
    </path>
    <!-- RC ladder icon -->
    <g transform="translate(40 160)">
      <text x="0" y="0" class="small">
        Z_KK(ω) = R₀ + jωL + 1/(jωC) + Σ Rₖ/(1 + jωτₖ), τₖ fixed
      </text>
      <g v-for="k in 6" :key="k" :transform="`translate(${(k - 1) * 46} 20)`">
        <rect x="0" y="0" width="34" height="22" rx="4" class="muted" />
        <text x="17" y="15" text-anchor="middle" class="small">τ{{ k }}</text>
      </g>
      <text x="0" y="70" class="small">
        weighted by 1/|Z|; residual r = |Z − Ẑ| / |Z|
      </text>
    </g>

    <!-- residuals -->
    <text x="372" y="22" font-weight="600">
      residual signs, frequency order
    </text>
    <line x1="366" y1="196" x2="610" y2="196" class="muted" />
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="phase1"
      />
      <rect
        v-for="(h, i) in noise"
        :key="i"
        v-bind="bar(h, i)"
        width="9"
        rx="2"
        :class="h > 0 ? 'fa' : 'fb'"
      />
      <text x="372" y="54">
        relative RMS 0.07 &gt; 0.05, but signs alternate
      </text>
      <text x="372" y="74" class="small">
        runs z = +1.2 &gt; −1.96 → noise-dominated
      </text>
      <text x="372" y="250" font-weight="600">conditional_pass</text>
    </g>
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="phase2"
      />
      <rect
        v-for="(h, i) in trend"
        :key="i"
        v-bind="bar(h, i)"
        width="9"
        rx="2"
        :class="h > 0 ? 'fc' : 'fd'"
      />
      <text x="372" y="54">relative RMS 0.07 &gt; 0.05, two long runs</text>
      <text x="372" y="74" class="small">
        runs z = −3.9 ≤ −1.96 → structured
      </text>
      <text x="372" y="250" font-weight="600">
        fail (Kramers–Kronig inconsistent)
      </text>
    </g>
  </svg>
</template>
