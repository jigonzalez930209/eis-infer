<script setup lang="ts">
// Candidate generation: each tier of the library contributes circuits to one
// pool; circuits with the same canonical signature are merged, and every
// survivor receives data-derived parameter boxes (DRT peaks, data scale).
const cycle = 11;
const at = (t: number) => (t / cycle).toFixed(3);
const tiers = [
  ["literature", "published circuits, always"],
  ["heuristic", "two-arc and series families"],
  ["DRT structural", "one arc per in-band peak"],
  ["data-gated", "inductive, blocking, LF loop"],
  ["ML (optional)", "top-k of a trained model"],
];
type Card = { tier: number; slot: number; t: number; dup: boolean };
const cards: Card[] = [];
let slot = 0;
tiers.forEach((_, tier) => {
  for (let k = 0; k < 3; k++) {
    cards.push({
      tier,
      slot: slot++,
      t: 0.6 + tier * 1.1 + k * 0.3,
      dup: (tier === 2 && k === 2) || (tier === 4 && k === 1),
    });
  }
});
const sx = (s: number) => 400 + (s % 5) * 44;
const sy = (s: number) => 62 + Math.floor(s / 5) * 40;
const ty = (i: number) => 40 + i * 46;
const motion = (c: Card) =>
  `M0,0 L${sx(c.slot) - 214},${sy(c.slot) - ty(c.tier) - 6}`;
</script>

<template>
  <svg
    viewBox="0 0 640 270"
    role="img"
    aria-label="Candidate generation from the library tiers"
  >
    <g v-for="(tier, i) in tiers" :key="tier[0]">
      <rect
        x="24"
        :y="ty(i) - 16"
        width="190"
        height="36"
        rx="8"
        class="muted fbg"
      />
      <text x="36" :y="ty(i)" font-weight="600">{{ tier[0] }}</text>
      <text x="36" :y="ty(i) + 13" class="small">{{ tier[1] }}</text>
    </g>

    <rect
      x="384"
      y="40"
      width="236"
      height="140"
      rx="12"
      class="a"
      stroke-dasharray="4 4"
    />
    <text x="502" y="30" text-anchor="middle" font-weight="600">
      candidate pool
    </text>

    <g
      v-for="(c, i) in cards"
      :key="i"
      :transform="`translate(214 ${ty(c.tier) - 6})`"
      opacity="0"
    >
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        :values="c.dup ? '0;0;1;1;0;0' : '0;0;1;1'"
        :keyTimes="
          c.dup
            ? `0;${at(c.t)};${at(c.t + 0.1)};${at(7.6)};${at(8.1)};1`
            : `0;${at(c.t)};${at(c.t + 0.1)};1`
        "
      />
      <animateMotion
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        :path="motion(c)"
        keyPoints="0;0;1;1"
        :keyTimes="`0;${at(c.t)};${at(c.t + 0.8)};1`"
        calcMode="linear"
      />
      <rect
        x="0"
        y="0"
        width="36"
        height="24"
        rx="5"
        :class="c.dup ? 'fd' : ['fa', 'fb', 'fc', 'fa', 'fb'][c.tier]"
        opacity="0.85"
      />
    </g>

    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="0;0;1;1;0;0"
        :keyTimes="`0;${at(7)};${at(7.3)};${at(8.4)};${at(8.6)};1`"
      />
      <text x="502" y="206" text-anchor="middle" class="small">
        same canonical signature → merged
      </text>
    </g>
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="0;0;1;1"
        :keyTimes="`0;${at(8.6)};${at(9)};1`"
      />
      <text x="502" y="206" text-anchor="middle" font-weight="600">
        13 candidates
      </text>
      <text x="502" y="224" text-anchor="middle" class="small">
        each with parameter boxes from the DRT and the data scale
      </text>
    </g>
  </svg>
</template>
