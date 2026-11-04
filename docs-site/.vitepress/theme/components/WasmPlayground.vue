<script setup lang="ts">
// Live playground of the WebAssembly module: the circuit is validated with
// `parse_circuit` as it is typed, and `fit` runs in a module worker so the
// page stays responsive at the production budget.
import {
  computed,
  onBeforeUnmount,
  onMounted,
  ref,
  shallowRef,
  watch,
} from "vue";
import { withBase } from "vitepress";
import Icon from "./Icon.vue";

type Verdict = {
  ok: boolean;
  error: string | null;
  parameters: number;
  signature: string;
  code: string;
  extended: boolean;
};
type Point = { frequency_hz: number; z_re: number; z_im: number };
type Fit = {
  ok: boolean;
  error: string | null;
  parameters: {
    name: string;
    value: number;
    std_error: number | null;
    identifiable: boolean;
    at_bound: boolean;
  }[];
  relative_rmse: number | null;
  converged: boolean;
  curve: Point[];
  warnings: string[];
  elapsed_ms: number;
};

const csv = ref("");
const circuit = ref("R0-p(R1,CPE1)-p(R2,C2)-p(R3,CPE3)");
const starts = ref(1024);
const status = ref<"loading" | "ready" | "running" | "unavailable">("loading");
const verdict = ref<Verdict | null>(null);
const result = ref<Fit | null>(null);
const parse = shallowRef<((code: string) => string) | null>(null);
let worker: Worker | undefined;

const points = computed<Point[]>(() =>
  csv.value
    .split(/\r?\n/)
    .map((line) => line.split(/[,;\t ]+/).map(Number))
    .filter((row) => row.length >= 3 && row.every(Number.isFinite))
    .map(([frequency_hz, z_re, z_im]) => ({ frequency_hz, z_re, z_im })),
);

function check() {
  if (parse.value) verdict.value = JSON.parse(parse.value(circuit.value));
}
watch([circuit, parse], check);

onMounted(async () => {
  try {
    csv.value = await (
      await fetch(withBase("/wasm/example-spectrum.csv"))
    ).text();
    const module = await import(
      /* @vite-ignore */ withBase("/wasm/eis_wasm.js")
    );
    await module.default();
    parse.value = module.parse_circuit;
    worker = new Worker(withBase("/wasm/fit-worker.js"), { type: "module" });
    worker.onmessage = ({ data }) => {
      result.value = data;
      status.value = "ready";
    };
    status.value = "ready";
  } catch {
    status.value = "unavailable";
  }
});
onBeforeUnmount(() => worker?.terminate());

function run() {
  if (!worker || !verdict.value?.ok || points.value.length < 3) return;
  status.value = "running";
  result.value = null;
  worker.postMessage({
    frequencies: points.value.map((p) => p.frequency_hz),
    z_re: points.value.map((p) => p.z_re),
    z_im: points.value.map((p) => p.z_im),
    circuit: circuit.value,
    multistarts: starts.value,
    extended_diffusion: verdict.value.extended,
  });
}

// Nyquist plot with equal axes (−Z'' up).
const plot = computed(() => {
  const all = [
    ...points.value,
    ...(result.value?.ok ? result.value.curve : []),
  ];
  if (!all.length) return null;
  const xs = all.map((p) => p.z_re);
  const ys = all.map((p) => -p.z_im);
  const x0 = Math.min(...xs);
  const x1 = Math.max(...xs);
  const y0 = Math.min(0, ...ys);
  const y1 = Math.max(...ys);
  const span = Math.max(x1 - x0, y1 - y0) || 1;
  const sx = (v: number) => 40 + ((v - x0) / span) * 520;
  const sy = (v: number) => 250 - ((v - y0) / span) * 520;
  return {
    data: points.value.map((p) => ({ x: sx(p.z_re), y: sy(-p.z_im) })),
    curve: result.value?.ok
      ? "M" +
        result.value.curve
          .map((p) => `${sx(p.z_re).toFixed(1)},${sy(-p.z_im).toFixed(1)}`)
          .join(" L")
      : "",
    height: Math.min(270, 20 + ((y1 - y0) / span) * 520 + 20),
  };
});
const fmt = (v: number | null) =>
  v === null
    ? "—"
    : Math.abs(v) >= 1e4 || Math.abs(v) < 1e-2
      ? v.toExponential(3)
      : v.toPrecision(4);
</script>

<template>
  <div
    class="not-prose my-6 rounded-xl border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg-soft)] p-4"
  >
    <div class="mb-3 flex items-center gap-2 font-semibold">
      <Icon name="wasm" :size="20" /> Playground
      <span class="ml-auto text-xs font-normal text-[var(--vp-c-text-2)]">
        {{
          {
            loading: "loading the module…",
            ready: "module ready",
            running: "fitting in a worker…",
            unavailable: "module not built (npm run wasm)",
          }[status]
        }}
      </span>
    </div>

    <label class="mb-1 block text-sm text-[var(--vp-c-text-2)]">circuit</label>
    <input
      v-model="circuit"
      spellcheck="false"
      class="w-full rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-3 py-2 font-mono text-sm"
    />
    <div
      class="mt-1 min-h-5 text-xs"
      :class="
        verdict?.ok
          ? 'text-[var(--vp-c-text-2)]'
          : 'text-[var(--vp-c-danger-1)]'
      "
    >
      <template v-if="verdict?.ok"
        >{{ verdict.parameters }} parameters · signature
        <code>{{ verdict.signature }}</code></template
      >
      <template v-else-if="verdict">{{ verdict.error }}</template>
    </div>

    <div class="mt-3 grid gap-3 sm:grid-cols-[1fr_auto] sm:items-end">
      <div>
        <label class="mb-1 block text-sm text-[var(--vp-c-text-2)]"
          >spectrum (frequency_hz, z_re, z_im)</label
        >
        <textarea
          v-model="csv"
          rows="4"
          spellcheck="false"
          class="w-full rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-3 py-2 font-mono text-xs"
        />
      </div>
      <div class="flex flex-col gap-2">
        <label class="text-sm text-[var(--vp-c-text-2)]">
          starts
          <select
            v-model.number="starts"
            class="ml-1 rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1"
          >
            <option :value="64">64</option>
            <option :value="256">256</option>
            <option :value="1024">1 024</option>
          </select>
        </label>
        <button
          type="button"
          :disabled="status !== 'ready' || !verdict?.ok"
          class="rounded-md bg-[var(--vp-c-brand-1)] px-4 py-2 text-sm font-semibold text-white disabled:opacity-40"
          @click="run"
        >
          Fit {{ points.length }} points
        </button>
      </div>
    </div>

    <div v-if="plot" class="anim mt-4 rounded-lg bg-[var(--vp-c-bg)] p-2">
      <svg :viewBox="`0 0 600 ${plot.height + 10}`" class="w-full">
        <path
          v-if="plot.curve"
          :d="plot.curve"
          class="a"
          stroke-width="2"
          fill="none"
        />
        <circle
          v-for="(p, i) in plot.data"
          :key="i"
          :cx="p.x"
          :cy="p.y"
          r="3.2"
          class="fb"
        />
      </svg>
    </div>

    <div v-if="result" class="mt-3 text-sm">
      <p v-if="!result.ok" class="text-[var(--vp-c-danger-1)]">
        {{ result.error }}
      </p>
      <template v-else>
        <p class="mb-2 text-[var(--vp-c-text-2)]">
          relative RMSE {{ fmt(result.relative_rmse) }} ·
          {{ result.converged ? "converged" : "not converged" }} ·
          {{ (result.elapsed_ms / 1000).toFixed(2) }} s
          <span v-for="w in result.warnings" :key="w"> · {{ w }}</span>
        </p>
        <table class="w-full text-left text-xs">
          <thead>
            <tr>
              <th>parameter</th>
              <th>value</th>
              <th>std. error</th>
              <th>identifiable</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="p in result.parameters" :key="p.name">
              <td class="font-mono">{{ p.name }}</td>
              <td>{{ fmt(p.value) }}</td>
              <td>{{ fmt(p.std_error) }}</td>
              <td>
                {{ p.at_bound ? "at bound" : p.identifiable ? "yes" : "no" }}
              </td>
            </tr>
          </tbody>
        </table>
      </template>
    </div>
  </div>
</template>
