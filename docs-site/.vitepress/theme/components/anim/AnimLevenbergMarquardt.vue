<script setup lang="ts">
// Levenberg–Marquardt in the transformed parameter space: solve
// (JᵀJ + λ·diag JᵀJ) δ = −Jᵀr; accept → λ ÷ 3, reject → λ × 5 and the trust
// region shrinks. In a curved, ill-conditioned valley the damped steps
// first follow the gradient and then turn into Gauss–Newton steps.
const cycle = 11;
const at = (t: number) => (t / cycle).toFixed(3);
const C = { x: 330, y: 150 };
// Iterates, with the rejected trial (if any) tried before each accepted step.
const steps = [
  { from: [90, 60], to: [180, 92], reject: [300, 40] },
  { from: [180, 92], to: [250, 140], reject: null },
  { from: [250, 140], to: [296, 154], reject: [380, 200] },
  { from: [296, 154], to: [322, 151], reject: null },
  { from: [322, 151], to: [330, 150], reject: null },
] as const;
// Schedule: each step takes 1.6 s; a rejected trial shows in its first half.
const t0 = (k: number) => 0.6 + k * 1.6;
const lambdaTrack = (() => {
  let log = -3;
  const values: number[] = [log];
  const times: number[] = [0];
  steps.forEach((s, k) => {
    if (s.reject) {
      log += Math.log10(5);
      values.push(log);
      times.push(t0(k) + 0.6);
    }
    log -= Math.log10(3);
    values.push(log);
    times.push(t0(k) + 1.2);
  });
  values.push(log);
  times.push(cycle);
  const y = (v: number) => (200 - (v + 5) * 40).toFixed(1);
  return {
    values: values.map(y).join(";"),
    keyTimes: times.map((t) => at(t)).join(";"),
  };
})();
</script>

<template>
  <svg
    viewBox="0 0 640 270"
    role="img"
    aria-label="Levenberg–Marquardt iterations"
  >
    <g :transform="`rotate(-14 ${C.x} ${C.y})`">
      <ellipse
        v-for="k in 5"
        :key="k"
        :cx="C.x"
        :cy="C.y"
        :rx="k * 52"
        :ry="k * 13"
        class="grid"
      />
    </g>
    <circle :cx="C.x" :cy="C.y" r="4" class="fink" />
    <text :x="C.x + 10" :y="C.y + 22" class="small">minimum of Σ (w·r)²</text>

    <g v-for="(s, k) in steps" :key="k">
      <line
        v-if="s.reject"
        :x1="s.from[0]"
        :y1="s.from[1]"
        :x2="s.reject[0]"
        :y2="s.reject[1]"
        class="d"
        stroke-width="2"
        stroke-dasharray="4 3"
        opacity="0"
      >
        <animate
          attributeName="opacity"
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          values="0;0;1;1;0.15;0.15"
          :keyTimes="`0;${at(t0(k))};${at(t0(k) + 0.1)};${at(t0(k) + 0.6)};${at(t0(k) + 0.8)};1`"
        />
      </line>
      <line
        :x1="s.from[0]"
        :y1="s.from[1]"
        :x2="s.to[0]"
        :y2="s.to[1]"
        class="a"
        stroke-width="2.6"
        opacity="0"
      >
        <animate
          attributeName="opacity"
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          values="0;0;1;1"
          :keyTimes="`0;${at(t0(k) + 0.8)};${at(t0(k) + 1)};1`"
        />
      </line>
      <circle :cx="s.to[0]" :cy="s.to[1]" r="4" class="fa" opacity="0">
        <animate
          attributeName="opacity"
          :dur="`${cycle}s`"
          repeatCount="indefinite"
          values="0;0;1;1"
          :keyTimes="`0;${at(t0(k) + 1)};${at(t0(k) + 1.1)};1`"
        />
      </circle>
    </g>
    <circle cx="90" cy="60" r="5" class="fc" />
    <text x="96" y="52" class="small">start</text>

    <!-- λ gauge -->
    <text x="560" y="28" class="small">damping λ (log)</text>
    <line
      x1="580"
      y1="40"
      x2="580"
      y2="200"
      class="grid"
      stroke-width="6"
      stroke-linecap="round"
    />
    <text x="596" y="44" class="small">10⁻¹</text>
    <text x="596" y="204" class="small">10⁻⁵</text>
    <circle cx="580" cy="120" r="7" class="fb">
      <animate
        attributeName="cy"
        :dur="`${cycle}s`"
        repeatCount="indefinite"
        :values="lambdaTrack.values"
        :keyTimes="lambdaTrack.keyTimes"
        calcMode="discrete"
      />
    </circle>
    <text x="22" y="248" class="small">
      solid: accepted step, λ ÷ 3 · dashed: rejected trial, λ × 5 and a smaller
      trust region
    </text>
    <text x="22" y="264" class="small">
      (JᵀJ + λ·diag JᵀJ) δ = −Jᵀr, solved by QR in the box-transformed
      parameters
    </text>
  </svg>
</template>
