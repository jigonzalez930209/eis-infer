<script setup lang="ts">
// Evidence-gated neighbourhood search: the one-edit neighbours of the best
// models are fitted warm-started from the parent; a neighbour joins the pool
// only when it beats its parent by ΔAICc ≥ 2 (by more than the parsimony
// window when it adds a diffusion element) and, at the end, the best library
// model by ΔAICc ≥ 2.
const cycle = 11;
const at = (t: number) => (t / cycle).toFixed(3);
const C = { x: 320, y: 140 };
const moves = [
  { edit: "CPE1 → C1", d: +1.4, keep: false },
  { edit: "+ L0 (series)", d: -6.8, keep: true },
  { edit: "Wo1 → Ws1", d: -0.9, keep: false },
  { edit: "− R0", d: +31, keep: false },
  { edit: "+ p(R2,CPE2)", d: -2.6, keep: true },
  { edit: "Wo1 → W1", d: +4.2, keep: false },
];
const pos = moves.map((_, i) => {
  const a = -Math.PI / 2 + (i * 2 * Math.PI) / moves.length;
  return { x: C.x + Math.cos(a) * 225, y: C.y + Math.sin(a) * 90 };
});
const t = (i: number) => 1 + i * 0.9;
</script>

<template>
  <svg
    viewBox="0 0 640 270"
    role="img"
    aria-label="Evidence-gated neighbourhood search"
  >
    <g v-for="(m, i) in moves" :key="m.edit">
      <line
        :x1="C.x"
        :y1="C.y"
        :x2="pos[i].x"
        :y2="pos[i].y"
        class="grid"
        stroke-width="1.6"
      />
      <g opacity="0">
        <animate
          attributeName="opacity"
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          :values="m.keep ? '0;0;1;1' : '0;0;1;1;0.35;0.35'"
          :keyTimes="
            m.keep
              ? `0;${at(t(i))};${at(t(i) + 0.3)};1`
              : `0;${at(t(i))};${at(t(i) + 0.3)};${at(7)};${at(7.4)};1`
          "
        />
        <rect
          :x="pos[i].x - 62"
          :y="pos[i].y - 17"
          width="124"
          height="34"
          rx="17"
          class="fbg"
          :class="m.keep ? 'a' : 'muted'"
          stroke-width="2"
        />
        <text
          :x="pos[i].x"
          :y="pos[i].y - 2"
          text-anchor="middle"
          class="mono"
          style="font-size: 10.5px"
        >
          {{ m.edit }}
        </text>
        <text
          :x="pos[i].x"
          :y="pos[i].y + 11"
          text-anchor="middle"
          class="small"
        >
          ΔAICc {{ m.d > 0 ? "+" : "" }}{{ m.d }}
        </text>
      </g>
    </g>
    <rect
      :x="C.x - 92"
      :y="C.y - 18"
      width="184"
      height="36"
      rx="10"
      class="b fbg"
      stroke-width="2.4"
    />
    <text
      :x="C.x"
      :y="C.y + 5"
      text-anchor="middle"
      class="mono"
      style="font-size: 11px"
    >
      R0-p(R1,CPE1)-Wo1
    </text>
    <text :x="C.x" :y="C.y + 34" text-anchor="middle" class="small">
      leader (parent)
    </text>

    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="0;0;1;1"
        :keyTimes="`0;${at(7.4)};${at(7.8)};1`"
      />
      <text x="320" y="262" text-anchor="middle" class="small">
        kept: ΔAICc ≤ −2 against the parent and the best library model · others
        leave no trace
      </text>
    </g>
  </svg>
</template>
