<script setup lang="ts">
// The six deterministic frequency-split schemes on a 30-point sweep. Held-out
// points never enter candidate generation, fitting or selection.
const cycle = 18;
const at = (t: number) => (t / cycle).toFixed(3);
const n = 30;
const x = (i: number) => 40 + i * 19.3;
let seed = 3;
const rand = () => (seed = (seed * 48271) % 2147483647) / 2147483647;
const randomSet = new Set(
  [...Array(n).keys()].sort(() => rand() - 0.5).slice(0, 6),
);
const schemes: [string, string, (i: number) => boolean][] = [
  ["interleaved", "every 1/fraction-th point", (i) => i % 5 === 2],
  ["block", "a contiguous block in the middle", (i) => i >= 12 && i < 18],
  ["high-tail", "the highest frequencies (extrapolation)", (i) => i >= 24],
  ["low-tail", "the lowest frequencies (extrapolation)", (i) => i < 6],
  [
    "random-log-frequency",
    "seeded random draw on the log grid",
    (i) => randomSet.has(i),
  ],
  [
    "leave-one-decade-out",
    "every point of one decade",
    (i) => i >= 10 && i < 15,
  ],
];
const slot = cycle / schemes.length;
const visible = (k: number) => ({
  values: "0;0;1;1;0;0",
  keyTimes: `0;${at(k * slot)};${at(k * slot + 0.2)};${at((k + 1) * slot - 0.2)};${at((k + 1) * slot)};1`,
});
</script>

<template>
  <svg viewBox="0 0 640 170" role="img" aria-label="Frequency split schemes">
    <text x="40" y="128" class="small">low f</text>
    <text x="600" y="128" text-anchor="end" class="small">high f</text>
    <line x1="34" y1="96" x2="606" y2="96" class="grid" />
    <g v-for="(s, k) in schemes" :key="s[0]" opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="visible(k)"
      />
      <text
        x="40"
        y="34"
        class="mono"
        font-weight="600"
        style="font-size: 14px"
      >
        --split-scheme {{ s[0] }}
      </text>
      <text x="40" y="54" class="small">{{ s[1] }} · default fraction 0.2</text>
      <circle
        v-for="i in n"
        :key="i"
        :cx="x(i - 1)"
        cy="96"
        r="6"
        :class="s[2](i - 1) ? 'fbg d' : 'fa'"
        :stroke-width="s[2](i - 1) ? 2.4 : 0"
      />
    </g>
    <text x="40" y="156" class="small">
      ● training (fit and selection) ○ held-out (prediction only)
    </text>
  </svg>
</template>
