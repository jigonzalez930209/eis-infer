<script setup lang="ts">
// Simulator tab: a circuit drawn in velo-circuit, its parameters, and a
// virtual impedance analyser. The forward model is the engine's own
// (eis-wasm `simulate`), so the curves are the ones the fits use.
import { computed, onBeforeUnmount, onMounted, ref, shallowRef, watch } from "vue";
import { useData } from "vitepress";
import { createEditor, resolvePlugins, ElementKind, type EditorInstance } from "velo-circuit";
import { loadEngine, type Engine, type Verdict, type Impedance } from "../../lab/engine";
import {
  toEngineCode,
  toEditorDsl,
  defaultValue,
  keepValues,
  sliderRange,
} from "../../lab/circuit";
import { shared } from "../../lab/store";
import Plot, { type PlotSeries } from "./Plot.vue";
import BodePlot, { type BodeCurve } from "./BodePlot.vue";
import Icon from "../Icon.vue";
import { PRESETS, presetById } from "../../lab/presets";
import { citationLabel } from "../../lab/refs";

const { isDark } = useData();

const DEFAULT_DSL = "R0-p(R1,Q1)-p(R2,C2)-p(R3,Q3)";
const engine = shallowRef<Engine | null>(null);
const engineError = ref("");
const host = ref<HTMLElement | null>(null);
let editor: EditorInstance | undefined;
// Element palette: every kind the editor draws. The engine implements all but
// Pdw, CC and HN; those stay visible, disabled, with the reason.
const NOT_IN_ENGINE = new Set<string>([ElementKind.ParallelDiffusionWarburg, ElementKind.ColeCole, ElementKind.HavriliakNegami]);
const PALETTE = [
  { kind: ElementKind.Resistor, label: "R", name: "resistor" },
  { kind: ElementKind.Capacitor, label: "C", name: "capacitor" },
  { kind: ElementKind.Inductor, label: "L", name: "inductor" },
  { kind: ElementKind.Cpe, label: "Q", name: "constant-phase element (CPE)" },
  { kind: ElementKind.WarburgInfinite, label: "W", name: "Warburg, semi-infinite" },
  { kind: ElementKind.WarburgShort, label: "Ws", name: "Warburg, short (bounded)" },
  { kind: ElementKind.WarburgOpen, label: "Wo", name: "Warburg, open (finite)" },
  { kind: ElementKind.Gerischer, label: "G", name: "Gerischer" },
  { kind: ElementKind.ParallelDiffusionWarburg, label: "Pdw", name: "parallel diffusion Warburg" },
  { kind: ElementKind.ColeCole, label: "CC", name: "Cole–Cole" },
  { kind: ElementKind.HavriliakNegami, label: "HN", name: "Havriliak–Negami" },
];
const insertMode = ref<"series" | "parallel">("series");
const presetId = ref(PRESETS[0].id);
const preset = computed(() => presetById(presetId.value));
function applyPreset(id: string) {
  const next = presetById(id);
  if (!next) return;
  presetId.value = id;
  dsl.value = next.dsl;
  editor?.setValue(next.dsl);
}
function insert(kind: string) {
  editor?.insertElement(kind as ElementKind, insertMode.value);
}
const undo = () => editor?.undo();
const redo = () => editor?.redo();
const dsl = ref(DEFAULT_DSL);

// The circuit, in the engine's dialect, and its parameter names.
const engineCode = computed(() => {
  const r = toEngineCode(dsl.value);
  return r.ok ? r.code : "";
});
const circuitError = computed(() => {
  const r = toEngineCode(dsl.value);
  if (!r.ok) return r.error;
  if (!engine.value) return "";
  const verdict = engine.value.parse(r.code);
  return verdict.ok ? "" : verdict.error ?? "invalid circuit";
});
const verdict = computed<Verdict | null>(() =>
  engine.value && engineCode.value && !circuitError.value
    ? engine.value.parse(engineCode.value)
    : null,
);

// Parameter values by engine name; kept across edits of the circuit.
const params = ref<Record<string, number>>({});
watch(verdict, (v) => {
  if (v?.ok) params.value = keepValues(v.parameter_names, params.value);
});
function setParam(name: string, value: number) {
  if (Number.isFinite(value)) params.value = { ...params.value, [name]: value };
}
/** A slider reads the exponent on a log axis, or the value on a linear one. */
function onSlider(name: string, event: Event) {
  const raw = Number((event.target as HTMLInputElement).value);
  setParam(name, sliderRange(name).linear ? raw : 10 ** raw);
}
function onNumber(name: string, event: Event) {
  setParam(name, Number((event.target as HTMLInputElement).value));
}
const sliderValue = (name: string) => {
  const v = params.value[name] ?? defaultValue(name);
  return sliderRange(name).linear ? v : Math.log10(v);
};

// The virtual instrument: a log grid, proportional noise, a settling time.
const fmin = ref(-2);
const fmax = ref(6);
const perDecade = ref(10);
const noisePct = ref(0);
const seed = ref(1);
const cycles = ref(5);
const settle = ref(0.2);

const frequencies = computed(() => {
  const out: number[] = [];
  const n = Math.max(1, Math.round((fmax.value - fmin.value) * perDecade.value));
  for (let i = 0; i <= n; i++) out.push(10 ** (fmin.value + ((fmax.value - fmin.value) * i) / n));
  return out;
});

// Box–Muller over a seeded generator, so a seed always gives the same noise.
function gaussians(count: number, s: number): number[] {
  let state = s >>> 0;
  const uniform = () => {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  const out: number[] = [];
  while (out.length < count) {
    const u = Math.max(uniform(), 1e-12);
    const r = Math.sqrt(-2 * Math.log(u));
    out.push(r * Math.cos(2 * Math.PI * uniform()));
    out.push(r * Math.sin(2 * Math.PI * uniform()));
  }
  return out.slice(0, count);
}

const simulated = ref<{ ideal: Impedance[]; measured: Impedance[] } | null>(null);
const simError = ref("");
const runMs = ref(0);

function simulate() {
  if (!engine.value || !verdict.value?.ok) return;
  const start = performance.now();
  const names = verdict.value.parameter_names;
  const values = names.map((n) => params.value[n] ?? defaultValue(n));
  const request = (frequencies_hz: number[]) =>
    engine.value!.simulate({
      circuit: engineCode.value,
      parameters: values,
      frequencies: frequencies_hz,
      extended_diffusion: verdict.value!.extended,
    });
  // The ideal curve on a dense grid; the measurement on the instrument grid.
  const dense = Array.from({ length: 240 }, (_, i) =>
    10 ** (fmin.value + ((fmax.value - fmin.value) * i) / 239),
  );
  const idealResp = request(dense);
  const measuredResp = request(frequencies.value);
  if (!idealResp.ok || !measuredResp.ok) {
    simError.value = idealResp.error ?? measuredResp.error ?? "simulation failed";
    simulated.value = null;
    return;
  }
  simError.value = "";
  const g = gaussians(measuredResp.z.length * 2, seed.value);
  const sigma = noisePct.value / 100;
  const measured = measuredResp.z.map((p, i) => {
    const mag = Math.hypot(p.z_re, p.z_im);
    return {
      frequency_hz: p.frequency_hz,
      z_re: p.z_re + sigma * mag * g[2 * i],
      z_im: p.z_im + sigma * mag * g[2 * i + 1],
    };
  });
  simulated.value = { ideal: idealResp.z, measured };
  runMs.value = performance.now() - start;
  sweepDone.value = frequencies.value.length;
}

// Re-simulate whenever the circuit, a value or an instrument setting changes.
watch(
  [verdict, params, fmin, fmax, perDecade, noisePct, seed],
  () => simulate(),
  { deep: true },
);

// What a real analyser would take: each point needs `cycles` periods plus a
// settling time, so a low frequency costs seconds. An estimate, not a claim.
const instrumentSeconds = computed(() =>
  frequencies.value.reduce((t, f) => t + cycles.value / f + settle.value, 0),
);
function duration(seconds: number): string {
  if (seconds < 1) return `${(seconds * 1000).toFixed(0)} ms`;
  if (seconds < 120) return `${seconds.toFixed(1)} s`;
  if (seconds < 7200) return `${Math.floor(seconds / 60)} min ${Math.round(seconds % 60)} s`;
  return `${(seconds / 3600).toFixed(1)} h`;
}

// Replay of a sweep: the points appear from high to low frequency, the way
// the instrument walks the band. It plays in 3 s, whatever the estimate.
const sweepDone = ref(0);
const sweeping = ref(false);
let frame = 0;
function sweep() {
  if (!simulated.value) return;
  cancelAnimationFrame(frame);
  sweeping.value = true;
  sweepDone.value = 0;
  const total = frequencies.value.length;
  const started = performance.now();
  const step = (now: number) => {
    sweepDone.value = Math.min(total, Math.floor(((now - started) / 3000) * total));
    if (sweepDone.value < total) frame = requestAnimationFrame(step);
    else sweeping.value = false;
  };
  frame = requestAnimationFrame(step);
}

const measuredDescending = computed(() =>
  simulated.value ? [...simulated.value.measured].reverse() : [],
);
const shown = computed(() => measuredDescending.value.slice(0, sweepDone.value));
const current = computed(() => {
  const p = shown.value[shown.value.length - 1];
  return p ? { ...p, mag: Math.hypot(p.z_re, p.z_im), phase: (Math.atan2(p.z_im, p.z_re) * 180) / Math.PI } : null;
});
const elapsedInstrument = computed(() =>
  shown.value.reduce((t, p) => t + cycles.value / p.frequency_hz + settle.value, 0),
);

const nyquist = computed<PlotSeries[]>(() => {
  if (!simulated.value) return [];
  return [
    {
      name: "model",
      color: "var(--vp-c-brand-1)",
      line: true,
      points: simulated.value.ideal.map((p) => ({ x: p.z_re, y: -p.z_im })),
    },
    {
      name: "instrument",
      color: "var(--vp-c-text-1)",
      points: shown.value.map((p) => ({ x: p.z_re, y: -p.z_im })),
    },
  ];
});
const bodeCurves = computed<BodeCurve[]>(() =>
  simulated.value
    ? [
        { name: "model", color: "var(--vp-c-brand-1)", line: true, points: simulated.value.ideal },
        { name: "instrument", color: "var(--vp-c-text-1)", points: shown.value },
      ]
    : [],
);

// Export and hand-over to the analysis tab.
function csvText(points: Impedance[]) {
  return ["frequency_hz,z_re,z_im", ...points.map((p) => `${p.frequency_hz},${p.z_re},${p.z_im}`)].join("\n") + "\n";
}
function download() {
  if (!simulated.value) return;
  const url = URL.createObjectURL(new Blob([csvText(simulated.value.measured)], { type: "text/csv" }));
  const a = document.createElement("a");
  a.href = url;
  a.download = "simulated-spectrum.csv";
  a.click();
  URL.revokeObjectURL(url);
}
function sendToAnalysis() {
  if (!simulated.value) return;
  shared.spectrum = {
    label: `simulated ${engineCode.value}`,
    points: simulated.value.measured.map((p) => ({ ...p })),
  };
  shared.circuit = engineCode.value;
  shared.tab = "analysis";
}

// Editor: mounted in the browser only, remounted when the theme changes.
function mountEditor() {
  if (!host.value) return;
  editor?.destroy();
  editor = createEditor({ plugins: resolvePlugins("lite") });
  editor.mount(host.value, {
    initialDsl: dsl.value,
    width: Math.max(320, host.value.clientWidth),
    height: 320,
    themeMode: isDark.value ? "dark" : "light",
  });
  // Every edit, from the canvas or the palette, reaches the engine here.
  editor.on("ast-changed", () => {
    dsl.value = editor!.getValue();
  });
}

let resizeTimer: ReturnType<typeof setTimeout> | undefined;
let lastWidth = 0;
let observer: ResizeObserver | undefined;

onMounted(async () => {
  mountEditor();
  lastWidth = host.value?.clientWidth ?? 0;
  // The editor is sized at mount; remount when its column changes width.
  observer = new ResizeObserver(() => {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(() => {
      const w = host.value?.clientWidth ?? 0;
      if (Math.abs(w - lastWidth) > 16) {
        lastWidth = w;
        mountEditor();
      }
    }, 200);
  });
  if (host.value) observer.observe(host.value);
  try {
    engine.value = await loadEngine();
  } catch (error) {
    engineError.value = (error as Error).message;
  }
});
watch(isDark, () => {
  dsl.value = editor?.getValue() ?? dsl.value;
  mountEditor();
});
onBeforeUnmount(() => {
  cancelAnimationFrame(frame);
  clearTimeout(resizeTimer);
  observer?.disconnect();
  editor?.destroy();
});

const outOfSweep = computed(() => sweepDone.value >= frequencies.value.length);
</script>

<template>
  <div class="grid gap-6 lg:grid-cols-[minmax(0,1fr)_minmax(0,2fr)]">
    <!-- Left third: circuit, parameters, virtual analyser -->
    <aside class="min-w-0 space-y-6">
      <section class="space-y-2">
        <h3 class="flex items-center gap-2 text-sm font-semibold">
          <Icon name="circuit" :size="18" /> Circuit
        </h3>
        <label class="flex flex-col gap-1 text-xs text-[var(--vp-c-text-2)]">
          start from a preset
          <select
            :value="presetId"
            class="rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1.5 text-sm text-[var(--vp-c-text-1)]"
            @change="applyPreset(($event.target as HTMLSelectElement).value)"
          >
            <option v-for="p in PRESETS" :key="p.id" :value="p.id">{{ p.name }}</option>
          </select>
        </label>
        <p v-if="preset" class="text-xs leading-relaxed text-[var(--vp-c-text-2)]">
          {{ preset.note }}
          <cite class="not-italic">{{ preset.refs.map((k) => citationLabel(k)).join("; ") }}</cite>
        </p>
        <div class="flex flex-wrap items-center gap-1.5">
          <button
            v-for="item in PALETTE"
            :key="item.label"
            type="button"
            :title="NOT_IN_ENGINE.has(item.kind) ? `${item.name}: not implemented by the engine` : `add a ${item.name}`"
            :disabled="NOT_IN_ENGINE.has(item.kind)"
            class="min-w-10 rounded-md border border-[var(--vp-c-divider)] px-2 py-1 font-mono text-xs hover:border-[var(--vp-c-brand-1)] disabled:cursor-not-allowed disabled:opacity-35"
            @click="insert(item.kind)"
          >
            {{ item.label }}
          </button>
          <span class="ml-auto inline-flex items-center gap-2 text-xs">
            <label class="inline-flex items-center gap-1"><input v-model="insertMode" type="radio" value="series" /> series</label>
            <label class="inline-flex items-center gap-1"><input v-model="insertMode" type="radio" value="parallel" /> parallel</label>
          </span>
        </div>
        <div class="flex items-center gap-2 text-xs">
          <button type="button" class="rounded-md border border-[var(--vp-c-divider)] px-2 py-1" @click="undo">undo</button>
          <button type="button" class="rounded-md border border-[var(--vp-c-divider)] px-2 py-1" @click="redo">redo</button>
          <span class="text-[var(--vp-c-text-2)]">drag on the canvas to rearrange</span>
        </div>
        <div
          ref="host"
          class="lab-editor overflow-hidden rounded-lg border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)]"
          style="height: 320px"
        />
        <p class="text-xs leading-relaxed" :class="circuitError ? 'text-[var(--vp-c-danger-1)]' : 'text-[var(--vp-c-text-2)]'">
          <template v-if="engineError">{{ engineError }}</template>
          <template v-else-if="circuitError">{{ circuitError }}</template>
          <template v-else-if="verdict">
            engine code <code>{{ engineCode }}</code><br />
            {{ verdict.parameters }} parameters
          </template>
          <template v-else>loading the engine…</template>
        </p>
      </section>

      <section v-if="verdict?.ok" class="space-y-1">
        <h3 class="mb-2 text-sm font-semibold">Parameters</h3>
        <div
          v-for="name in verdict.parameter_names"
          :key="name"
          class="grid grid-cols-[5rem_minmax(0,1fr)_6.5rem] items-center gap-3 border-b border-[var(--vp-c-divider)] py-2 last:border-0"
        >
          <label class="truncate font-mono text-xs" :for="'p-' + name">{{ name }}</label>
          <input
            :id="'p-' + name"
            type="range"
            :min="sliderRange(name).linear ? 0.1 : -9"
            :max="sliderRange(name).linear ? 1 : 7"
            step="0.01"
            :value="sliderValue(name)"
            class="w-full accent-[var(--vp-c-brand-1)]"
            @input="onSlider(name, $event)"
          />
          <input
            type="number"
            :aria-label="name + ' value'"
            :value="params[name]"
            step="any"
            class="w-full rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1 font-mono text-xs"
            @change="onNumber(name, $event)"
          />
        </div>
      </section>

      <section class="space-y-1">
        <h3 class="mb-2 text-sm font-semibold">Virtual analyser</h3>
        <div class="grid grid-cols-[minmax(0,1fr)_auto] items-center gap-x-3 gap-y-3 text-sm">
          <span>start frequency</span>
          <span class="font-mono text-xs">10^{{ fmin }} Hz</span>
          <input v-model.number="fmin" type="range" min="-4" max="5" step="0.5" class="col-span-2 accent-[var(--vp-c-brand-1)]" />
          <span>end frequency</span>
          <span class="font-mono text-xs">10^{{ fmax }} Hz</span>
          <input v-model.number="fmax" type="range" min="0" max="7" step="0.5" class="col-span-2 accent-[var(--vp-c-brand-1)]" />
          <span>points per decade</span>
          <input v-model.number="perDecade" type="number" min="2" max="40" class="w-20 rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1 text-right font-mono text-xs" />
          <span>noise, % of |Z|</span>
          <span class="font-mono text-xs">{{ noisePct.toFixed(1) }}</span>
          <input v-model.number="noisePct" type="range" min="0" max="5" step="0.1" class="col-span-2 accent-[var(--vp-c-brand-1)]" />
          <span>noise seed</span>
          <input v-model.number="seed" type="number" min="1" class="w-20 rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1 text-right font-mono text-xs" />
          <span>cycles per point</span>
          <input v-model.number="cycles" type="number" min="1" class="w-20 rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1 text-right font-mono text-xs" />
          <span>settling time, s</span>
          <input v-model.number="settle" type="number" min="0" step="0.1" class="w-20 rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1 text-right font-mono text-xs" />
        </div>
      </section>
    </aside>

    <!-- Right two thirds: summary, spectra -->
    <section class="min-w-0 space-y-4">
      <div class="grid gap-3 sm:grid-cols-2">
        <div class="rounded-lg border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] p-4">
          <div class="text-xs text-[var(--vp-c-text-2)]">a real analyser would take</div>
          <div class="text-lg font-semibold">≈ {{ duration(instrumentSeconds) }}</div>
          <div class="text-xs text-[var(--vp-c-text-2)]">{{ frequencies.length }} points × ({{ cycles }} cycles / f + {{ settle }} s)</div>
        </div>
        <div class="rounded-lg border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] p-4">
          <div class="text-xs text-[var(--vp-c-text-2)]">this simulation</div>
          <div class="text-lg font-semibold">{{ runMs.toFixed(1) }} ms</div>
          <div class="text-xs text-[var(--vp-c-text-2)]">the engine's forward model, in the page</div>
        </div>
      </div>

      <div class="flex flex-wrap items-center gap-2">
        <button
          type="button"
          class="inline-flex items-center gap-1.5 rounded-md bg-[var(--vp-c-brand-1)] px-3 py-1.5 text-sm font-semibold text-white disabled:opacity-40"
          :disabled="!simulated"
          @click="sweep"
        >
          <Icon name="repro" :size="14" /> replay the sweep
        </button>
        <button type="button" class="rounded-md border border-[var(--vp-c-divider)] px-3 py-1.5 text-sm disabled:opacity-40" :disabled="!simulated" @click="download">
          download CSV
        </button>
        <button type="button" class="rounded-md border border-[var(--vp-c-divider)] px-3 py-1.5 text-sm disabled:opacity-40" :disabled="!simulated" @click="sendToAnalysis">
          analyse this spectrum →
        </button>
      </div>

      <p v-if="simError" class="text-sm text-[var(--vp-c-danger-1)]">{{ simError }}</p>
      <p v-if="simulated" class="font-mono text-xs text-[var(--vp-c-text-2)]">
        <template v-if="current">
          point {{ shown.length }}/{{ frequencies.length }} · f = {{ current.frequency_hz.toPrecision(3) }} Hz ·
          |Z| = {{ current.mag.toPrecision(4) }} Ω · φ = {{ current.phase.toFixed(1) }}° ·
          instrument time {{ duration(elapsedInstrument) }}
        </template>
        <template v-if="outOfSweep && !sweeping"> · sweep complete</template>
      </p>

      <Plot
        :series="nyquist"
        x-label="Z′ (Ω)"
        y-label="−Z″ (Ω)"
        equal
        label="Nyquist plot of the simulated spectrum"
      />
      <BodePlot :curves="bodeCurves" label="Bode plot: modulus and phase of the simulated spectrum" />
    </section>
  </div>
</template>
