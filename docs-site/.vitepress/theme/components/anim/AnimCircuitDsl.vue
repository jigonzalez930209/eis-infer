<script setup lang="ts">
// `R0-p(R1,CPE1)-Wo1` is read token by token; each element appears in the
// schematic as it is parsed, and the parameter vector comes out in
// depth-first order at the end.
const cycle = 10;
const show = (t: number) => {
  const a = (t / cycle).toFixed(3);
  const b = ((t + 0.25) / cycle).toFixed(3);
  return { values: "0;0;1;1", keyTimes: `0;${a};${b};1` };
};
const tokens: [string, number][] = [
  ["R0", 0.5],
  ["-", 1.2],
  ["p(", 1.6],
  ["R1", 2.4],
  [",", 3.0],
  ["CPE1", 3.4],
  [")", 4.2],
  ["-", 4.6],
  ["Wo1", 5.2],
];
const charW = 11.4;
let col = 0;
const placed = tokens.map(([text, t]) => {
  const item = { text, t, x: 180 + col * charW };
  col += text.length;
  return item;
});
const zigzag = (x0: number, y: number) =>
  `M${x0},${y} l6,0 l4,-7 l6,14 l6,-14 l6,14 l6,-14 l4,7 l6,0`;
</script>

<template>
  <svg
    viewBox="0 0 640 270"
    role="img"
    aria-label="Parsing a circuit code into a schematic"
  >
    <text x="40" y="44" class="small">code</text>
    <text
      v-for="token in placed"
      :key="token.x"
      :x="token.x"
      y="46"
      class="mono"
      style="font-size: 19px"
      opacity="0.25"
    >
      {{ token.text }}
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="0.25;0.25;1;1"
        :keyTimes="`0;${(token.t / cycle).toFixed(3)};${((token.t + 0.2) / cycle).toFixed(3)};1`"
      />
    </text>
    <line x1="40" y1="70" x2="600" y2="70" class="grid" />

    <!-- Wire spine -->
    <path
      d="M40,160 H96 M160,160 H210 M410,160 H450 M530,160 H600"
      class="ink"
      stroke-width="2"
      opacity="0"
    >
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="show(0.5)"
      />
    </path>
    <!-- R0 -->
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="show(0.5)"
      />
      <path :d="zigzag(96, 160)" class="a" stroke-width="2.2" />
      <text x="128" y="140" text-anchor="middle" class="mono">R0</text>
    </g>
    <!-- parallel rails -->
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="show(1.6)"
      />
      <path d="M210,118 V202 M410,118 V202" class="ink" stroke-width="2" />
      <text x="310" y="100" text-anchor="middle" class="small">
        p( … , … ) parallel
      </text>
    </g>
    <!-- R1 branch -->
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="show(2.4)"
      />
      <path d="M210,118 H278 M342,118 H410" class="ink" stroke-width="2" />
      <path :d="zigzag(278, 118)" class="b" stroke-width="2.2" />
      <text x="310" y="140" text-anchor="middle" class="mono">R1</text>
    </g>
    <!-- CPE1 branch -->
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="show(3.4)"
      />
      <path d="M210,202 H302 M318,202 H410" class="ink" stroke-width="2" />
      <path
        d="M298,188 L306,216 M314,188 L322,216"
        class="b"
        stroke-width="2.6"
      />
      <text x="310" y="236" text-anchor="middle" class="mono">CPE1</text>
    </g>
    <!-- Wo1 -->
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="show(5.2)"
      />
      <rect
        x="450"
        y="144"
        width="80"
        height="32"
        rx="6"
        class="c"
        stroke-width="2.2"
      />
      <text x="490" y="165" text-anchor="middle" class="mono">Wo1</text>
    </g>

    <!-- Parameter vector -->
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="show(6.4)"
      />
      <text x="40" y="262" class="mono" style="font-size: 13px">
        θ = [R0, R1, CPE1.Q, CPE1.n, Wo1.R, Wo1.τ] — depth-first, 6 parameters
      </text>
    </g>
  </svg>
</template>
