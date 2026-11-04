<script setup lang="ts">
// Nesting-consistent fitting: a model B that contains A (one edit away) can
// always reproduce A, so RSS_B ≤ RSS_A must hold. When the multistart left B
// in a worse local minimum, B is refitted from the embedding of A's solution
// (the extra element set to its neutral value) by local refinement; a
// surviving inversion is reported as a warning.
const cycle = 10;
const at = (t: number) => (t / cycle).toFixed(3);
const step = (t: number) => ({
  values: "0;0;1;1",
  keyTimes: `0;${at(t)};${at(t + 0.3)};1`,
});
const base = 220;
</script>

<template>
  <svg viewBox="0 0 640 270" role="img" aria-label="Nesting repair">
    <!-- models -->
    <rect
      x="30"
      y="34"
      width="250"
      height="42"
      rx="8"
      class="b"
      stroke-width="2"
    />
    <text x="155" y="54" text-anchor="middle" class="mono">
      A = R0-p(R1,CPE1)
    </text>
    <text x="155" y="69" text-anchor="middle" class="small">
      submodel, 4 parameters
    </text>
    <rect
      x="30"
      y="98"
      width="250"
      height="42"
      rx="8"
      class="c"
      stroke-width="2"
    />
    <text x="155" y="118" text-anchor="middle" class="mono">
      B = R0-p(R1,CPE1)-Wo1
    </text>
    <text x="155" y="133" text-anchor="middle" class="small">
      contains A, 6 parameters
    </text>
    <path d="M155,76 V98" class="ink" stroke-width="1.6" />
    <text x="164" y="91" class="small">one edit: + Wo1</text>

    <!-- embedding arrow -->
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="step(3)"
      />
      <path d="M30,55 C -4,80 -4,100 30,118" class="a" stroke-width="2.4" />
      <path d="M24,110 l7,8 l2,-10" class="a" stroke-width="2.4" />
      <text x="30" y="166" class="small">
        start: θ_A with Wo1 where B reproduces A, plus 3 magnitudes of Wo1
      </text>
    </g>

    <!-- RSS bars -->
    <text x="420" y="34" text-anchor="middle" font-weight="600">
      residual sum of squares
    </text>
    <line x1="340" :y1="base" x2="600" :y2="base" class="muted" />
    <rect x="370" :y="base - 90" width="70" height="90" rx="6" class="fb" />
    <text x="405" :y="base + 18" text-anchor="middle" class="mono">A</text>
    <rect x="470" width="70" rx="6" class="fc">
      <animate
        attributeName="y"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        :values="`${base - 140};${base - 140};${base - 72};${base - 72}`"
        :keyTimes="`0;${at(4)};${at(5.4)};1`"
      />
      <animate
        attributeName="height"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="140;140;72;72"
        :keyTimes="`0;${at(4)};${at(5.4)};1`"
      />
    </rect>
    <text x="505" :y="base + 18" text-anchor="middle" class="mono">B</text>
    <line
      x1="350"
      :y1="base - 90"
      x2="590"
      :y2="base - 90"
      class="b"
      stroke-dasharray="4 4"
    />
    <text x="594" :y="base - 94" text-anchor="end" class="small">RSS_A</text>

    <g opacity="1">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        values="1;1;0;0"
        :keyTimes="`0;${at(4)};${at(4.3)};1`"
      />
      <text x="470" y="62" font-weight="600" style="fill: var(--anim-d)">
        inversion: RSS_B &gt; RSS_A
      </text>
    </g>
    <g opacity="0">
      <animate
        attributeName="opacity"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        v-bind="step(5.6)"
      />
      <text x="470" y="62" font-weight="600" style="fill: var(--anim-a)">
        repaired: RSS_B ≤ RSS_A
      </text>
    </g>
    <text x="30" y="214" class="small">
      one nesting level at a time, local refinement, no random starts;
    </text>
    <text x="30" y="230" class="small">
      passes repeat until no fit improves; the better fit is kept
    </text>
  </svg>
</template>
