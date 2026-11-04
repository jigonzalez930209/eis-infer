<script setup lang="ts">
// Analysis tab: load a measured spectrum, check what the loader decided, pick
// a circuit and fit it with the engine's production path (in a worker).
import { computed, onBeforeUnmount, onMounted, reactive, ref, shallowRef, watch } from "vue";
import { withBase } from "vitepress";
import { loadEngine, createFitWorker, type Engine, type FitResponse, type Verdict } from "../../lab/engine";
import { loadSpectrum, type LoadOptions, type Point } from "../../lab/spectrum";
import { shared } from "../../lab/store";
import Plot, { type PlotSeries } from "./Plot.vue";
import BodePlot, { type BodeCurve } from "./BodePlot.vue";
import Icon from "../Icon.vue";
import { PRESETS, presetById } from "../../lab/presets";
import { toEngineCode } from "../../lab/circuit";

const EXAMPLE_CIRCUIT = "R0-p(R1,CPE1)-p(R2,C2)-p(R3,CPE3)";
const engine = shallowRef<Engine | null>(null);
const engineError = ref("");

// --- source ----------------------------------------------------------------
const text = ref("");
const sourceLabel = ref("");
const dragging = ref(false);

function fromPoints(points: Point[]) {
  return ["frequency_hz,z_re,z_im", ...points.map((p) => `${p.frequency_hz},${p.z_re},${p.z_im}`)].join("\n");
}
async function readFile(file: File) {
  text.value = await file.text();
  sourceLabel.value = file.name;
}
function onPick(event: Event) {
  const file = (event.target as HTMLInputElement).files?.[0];
  if (file) readFile(file);
}
function onDrop(event: DragEvent) {
  dragging.value = false;
  const file = event.dataTransfer?.files?.[0];
  if (file) readFile(file);
}
async function loadExample() {
  text.value = await (await fetch(withBase("/wasm/example-spectrum.csv"))).text();
  sourceLabel.value = "example-spectrum.csv";
}
function useSimulated() {
  if (!shared.spectrum) return;
  text.value = fromPoints(shared.spectrum.points);
  sourceLabel.value = shared.spectrum.label;
  if (shared.circuit) circuit.value = shared.circuit;
}

// --- loader decisions (auto unless the user overrides them) ----------------
const overrideAll = ref(false);
const choice = reactive({
  delimiter: "auto" as "auto" | "\t" | ";" | "," | " ",
  header: "auto" as "auto" | "yes" | "no",
  layout: "cartesian" as "cartesian" | "polar",
  frequency: 0,
  a: 1,
  b: 2,
  imagSign: "auto" as "auto" | "as-is" | "flip",
  phaseUnit: "auto" as "auto" | "deg" | "rad",
});

const options = computed<LoadOptions>(() => {
  if (!overrideAll.value) return {};
  const o: LoadOptions = {
    imagSign: choice.imagSign,
    phaseUnit: choice.phaseUnit,
  };
  if (choice.delimiter !== "auto") o.delimiter = choice.delimiter;
  if (choice.header !== "auto") o.header = choice.header === "yes";
  o.mapping = choice.layout === "cartesian"
    ? { kind: "cartesian", frequency: choice.frequency, re: choice.a, im: choice.b }
    : { kind: "polar", frequency: choice.frequency, modulus: choice.a, phase: choice.b };
  return o;
});

const result = computed(() => loadSpectrum(text.value, options.value));
const columnCount = computed(() =>
  Math.max(0, ...result.value.preview.map((row) => row.length)),
);
const columnNames = computed(() => {
  const names = result.value.report.header
    ? result.value.report.headerNames
    : [];
  return Array.from({ length: columnCount.value }, (_, i) => names[i] || `column ${i + 1}`);
});

// Seed the manual controls from the automatic decision when the user opens them.
watch(overrideAll, (on) => {
  if (!on) return;
  const m = result.value.report.mapping;
  choice.layout = m.kind;
  choice.frequency = m.frequency;
  choice.a = m.kind === "cartesian" ? m.re : m.modulus;
  choice.b = m.kind === "cartesian" ? m.im : m.phase;
  choice.delimiter = result.value.report.delimiter;
  choice.header = result.value.report.header ? "yes" : "no";
});

// --- circuit and fit -------------------------------------------------------
const circuit = ref(EXAMPLE_CIRCUIT);
const verdict = computed<Verdict | null>(() =>
  engine.value && circuit.value.trim() ? engine.value.parse(circuit.value) : null,
);
/** A preset is written in the editor's dialect; the engine gets its code. */
function applyPreset(id: string) {
  const next = presetById(id);
  if (!next) return;
  const r = toEngineCode(next.dsl);
  if (r.ok) circuit.value = r.code;
}
const starts = ref(256);
const running = ref(false);
const fit = ref<FitResponse | null>(null);
const fitError = ref("");
const startedAt = ref(0);
let worker: Worker | undefined;

function runFit() {
  const points = result.value.points;
  if (!verdict.value?.ok || points.length < 3 || running.value) return;
  worker?.terminate();
  running.value = true;
  fit.value = null;
  fitError.value = "";
  startedAt.value = performance.now();
  worker = createFitWorker();
  worker.onmessage = ({ data }) => {
    running.value = false;
    if (data.ok) fit.value = data;
    else fitError.value = data.error ?? "the fit failed";
    worker?.terminate();
    worker = undefined;
  };
  worker.onerror = (event) => {
    running.value = false;
    fitError.value = event.message || "the fit worker failed";
    worker?.terminate();
    worker = undefined;
  };
  worker.postMessage({
    frequencies: points.map((p) => p.frequency_hz),
    z_re: points.map((p) => p.z_re),
    z_im: points.map((p) => p.z_im),
    circuit: circuit.value,
    multistarts: starts.value,
    extended_diffusion: verdict.value.extended,
  });
}
const elapsed = computed(() => (fit.value?.elapsed_ms ?? 0) / 1000);

// --- plots -----------------------------------------------------------------
const dataSeries = computed<PlotSeries[]>(() => {
  const pts = result.value.points;
  const out: PlotSeries[] = [
    { name: "measured", color: "var(--vp-c-text-1)", points: pts.map((p) => ({ x: p.z_re, y: -p.z_im })) },
  ];
  if (fit.value?.ok) {
    out.push({
      name: "fit",
      color: "var(--vp-c-brand-1)",
      line: true,
      points: fit.value.curve.map((p) => ({ x: p.z_re, y: -p.z_im })),
    });
  }
  return out;
});
const bodeCurves = computed<BodeCurve[]>(() => {
  const out: BodeCurve[] = [
    { name: "measured", color: "var(--vp-c-text-1)", points: result.value.points },
  ];
  if (fit.value?.ok) out.push({ name: "fit", color: "var(--vp-c-brand-1)", line: true, points: fit.value.curve });
  return out;
});
const residualSeries = computed<PlotSeries[]>(() =>
  fit.value?.ok
    ? [
        {
          name: "relative residual",
          color: "var(--vp-c-brand-1)",
          points: fit.value.residuals.map((r) => ({ x: r.frequency_hz, y: r.relative })),
        },
      ]
    : [],
);

// --- report ----------------------------------------------------------------
function downloadReport() {
  if (!fit.value?.ok) return;
  const { curve, simulated, ...fitWithoutCurves } = fit.value;
  const report = {
    tool: "EIS-Infer playground",
    source: sourceLabel.value,
    load: result.value.report,
    points_used: result.value.points.length,
    circuit: circuit.value,
    starts: starts.value,
    fit: { ...fitWithoutCurves, curve_points: curve.length, simulated_points: simulated.length },
  };
  const url = URL.createObjectURL(new Blob([JSON.stringify(report, null, 2)], { type: "application/json" }));
  const a = document.createElement("a");
  a.href = url;
  a.download = "fit-report.json";
  a.click();
  URL.revokeObjectURL(url);
}

const fmt = (v: number | null | undefined) =>
  v === null || v === undefined || !Number.isFinite(v)
    ? "—"
    : Math.abs(v) >= 1e4 || (Math.abs(v) < 1e-2 && v !== 0)
      ? v.toExponential(3)
      : v.toPrecision(4);

onMounted(async () => {
  try {
    engine.value = await loadEngine();
  } catch (error) {
    engineError.value = (error as Error).message;
  }
});
onBeforeUnmount(() => worker?.terminate());
</script>

<template>
  <div class="grid gap-6 lg:grid-cols-[minmax(0,1fr)_minmax(0,2fr)]">
    <!-- Left third: load, read, circuit, fit -->
    <aside class="min-w-0 space-y-6">
      <section class="space-y-3">
        <h3 class="text-sm font-semibold">1 · Load a spectrum</h3>
        <label
          class="flex cursor-pointer flex-col items-center justify-center gap-2 rounded-lg border-2 border-dashed p-5 text-center text-sm transition"
          :class="dragging ? 'border-[var(--vp-c-brand-1)] bg-[var(--vp-c-brand-soft)]' : 'border-[var(--vp-c-divider)]'"
          @dragover.prevent="dragging = true"
          @dragleave="dragging = false"
          @drop.prevent="onDrop"
        >
          <Icon name="file" :size="22" />
          <span>Drop a file here, or <u>choose one</u></span>
          <span class="text-xs text-[var(--vp-c-text-2)]">.csv · .txt · .dat · .tsv · any delimiter</span>
          <input type="file" accept=".csv,.txt,.dat,.tsv,.z" class="sr-only" @change="onPick" />
        </label>
        <label class="flex flex-col gap-1 text-sm">
          or paste the table
          <textarea
            v-model="text"
            rows="4"
            spellcheck="false"
            placeholder="frequency_hz,z_re,z_im&#10;10,489.4,-16.7"
            class="rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-3 py-2 font-mono text-xs"
          />
        </label>
        <div class="flex flex-wrap gap-2">
          <button type="button" class="rounded-md border border-[var(--vp-c-divider)] px-3 py-1.5 text-sm" @click="loadExample">
            load the example
          </button>
          <button
            type="button"
            class="rounded-md border border-[var(--vp-c-divider)] px-3 py-1.5 text-sm disabled:opacity-40"
            :disabled="!shared.spectrum"
            @click="useSimulated"
          >
            use the simulated spectrum
          </button>
          <button type="button" class="rounded-md border border-[var(--vp-c-divider)] px-3 py-1.5 text-sm disabled:opacity-40" :disabled="!text" @click="text = ''; sourceLabel = ''">
            clear
          </button>
        </div>
        <p v-if="sourceLabel" class="text-xs text-[var(--vp-c-text-2)]">source: <code>{{ sourceLabel }}</code></p>
      </section>

      <section v-if="text" class="space-y-3">
        <div class="flex items-center justify-between gap-2">
          <h3 class="text-sm font-semibold">2 · How it was read</h3>
          <label class="inline-flex items-center gap-2 text-xs">
            <input v-model="overrideAll" type="checkbox" /> override
          </label>
        </div>

        <div v-if="result.error" class="rounded-md border border-[var(--vp-c-danger-1)] p-3 text-sm text-[var(--vp-c-danger-1)]">
          {{ result.error }}
        </div>

        <template v-else>
          <dl class="grid grid-cols-[auto_minmax(0,1fr)] gap-x-4 gap-y-2 text-xs">
            <dt class="text-[var(--vp-c-text-2)]">delimiter</dt>
            <dd class="font-mono">{{ result.report.delimiter === '\t' ? 'tab' : result.report.delimiter === ' ' ? 'space' : result.report.delimiter }}</dd>
            <dt class="text-[var(--vp-c-text-2)]">header</dt>
            <dd class="break-words">{{ result.report.header ? result.report.headerNames.join(' · ') : 'none (columns in order)' }}</dd>
            <dt class="text-[var(--vp-c-text-2)]">mapping</dt>
            <dd>
              {{ result.report.mapping.kind === 'cartesian' ? 'frequency, Z′, Z″' : 'frequency, |Z|, phase' }}
              <span class="text-[var(--vp-c-text-2)]">({{ result.report.guessed ? 'guessed' : 'set by you' }})</span>
            </dd>
            <dt v-if="result.report.phaseUnit" class="text-[var(--vp-c-text-2)]">phase unit</dt>
            <dd v-if="result.report.phaseUnit">{{ result.report.phaseUnit }}</dd>
            <dt class="text-[var(--vp-c-text-2)]">sign of Z″</dt>
            <dd>{{ result.report.flipped ? 'file held −Z″: flipped' : 'as read' }}</dd>
            <dt class="text-[var(--vp-c-text-2)]">rows</dt>
            <dd>{{ result.report.used }} used of {{ result.report.rows }}</dd>
            <dt class="text-[var(--vp-c-text-2)]">band</dt>
            <dd>{{ fmt(result.report.fmin) }} – {{ fmt(result.report.fmax) }} Hz ({{ result.report.decades.toFixed(1) }} decades)</dd>
          </dl>
          <ul v-if="result.report.warnings.length" class="space-y-1.5 text-xs text-[var(--vp-c-warning-1)]">
            <li v-for="w in result.report.warnings" :key="w">⚠ {{ w }}</li>
          </ul>

          <div v-if="overrideAll" class="grid gap-3 rounded-lg border border-[var(--vp-c-divider)] p-3 text-xs">
            <label class="grid grid-cols-[7rem_minmax(0,1fr)] items-center gap-2">delimiter
              <select v-model="choice.delimiter" class="rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1">
                <option value="auto">auto</option><option value="\t">tab</option><option value=";">;</option><option value=",">,</option><option value=" ">space</option>
              </select>
            </label>
            <label class="grid grid-cols-[7rem_minmax(0,1fr)] items-center gap-2">header
              <select v-model="choice.header" class="rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1">
                <option value="auto">auto</option><option value="yes">yes</option><option value="no">no</option>
              </select>
            </label>
            <label class="grid grid-cols-[7rem_minmax(0,1fr)] items-center gap-2">layout
              <select v-model="choice.layout" class="rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1">
                <option value="cartesian">Z′ Z″</option><option value="polar">|Z| phase</option>
              </select>
            </label>
            <label class="grid grid-cols-[7rem_minmax(0,1fr)] items-center gap-2">frequency
              <select v-model.number="choice.frequency" class="rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1">
                <option v-for="(n, i) in columnNames" :key="i" :value="i">{{ n }}</option>
              </select>
            </label>
            <label class="grid grid-cols-[7rem_minmax(0,1fr)] items-center gap-2">{{ choice.layout === 'cartesian' ? "Z′" : "|Z|" }}
              <select v-model.number="choice.a" class="rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1">
                <option v-for="(n, i) in columnNames" :key="i" :value="i">{{ n }}</option>
              </select>
            </label>
            <label class="grid grid-cols-[7rem_minmax(0,1fr)] items-center gap-2">{{ choice.layout === 'cartesian' ? "Z″" : "phase" }}
              <select v-model.number="choice.b" class="rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1">
                <option v-for="(n, i) in columnNames" :key="i" :value="i">{{ n }}</option>
              </select>
            </label>
            <label class="grid grid-cols-[7rem_minmax(0,1fr)] items-center gap-2">sign of Z″
              <select v-model="choice.imagSign" class="rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1">
                <option value="auto">auto</option><option value="as-is">as read</option><option value="flip">flip (−Z″ file)</option>
              </select>
            </label>
            <label v-if="choice.layout === 'polar'" class="grid grid-cols-[7rem_minmax(0,1fr)] items-center gap-2">phase unit
              <select v-model="choice.phaseUnit" class="rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-1">
                <option value="auto">auto</option><option value="deg">degrees</option><option value="rad">radians</option>
              </select>
            </label>
          </div>

          <div class="overflow-x-auto rounded-lg border border-[var(--vp-c-divider)]">
            <table class="w-full text-left font-mono text-xs">
              <tbody>
                <tr v-for="(row, r) in result.preview.slice(0, 5)" :key="r" class="border-b border-[var(--vp-c-divider)] last:border-0">
                  <td v-for="(cell, c) in row" :key="c" class="whitespace-nowrap px-2 py-1">{{ cell }}</td>
                </tr>
              </tbody>
            </table>
          </div>
        </template>
      </section>

      <section v-if="result.points.length" class="space-y-3">
        <h3 class="text-sm font-semibold">3 · Fit a circuit</h3>
        <label class="flex flex-col gap-1 text-sm">
          start from a preset
          <select
            class="rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-2 text-sm"
            @change="applyPreset(($event.target as HTMLSelectElement).value)"
          >
            <option value="">—</option>
            <option v-for="p in PRESETS" :key="p.id" :value="p.id">{{ p.name }}</option>
          </select>
        </label>
        <label class="flex flex-col gap-1 text-sm">
          circuit (engine dialect: CPE, not Q)
          <input v-model="circuit" spellcheck="false" class="rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-3 py-2 font-mono text-sm" />
          <span class="text-xs leading-relaxed" :class="verdict && !verdict.ok ? 'text-[var(--vp-c-danger-1)]' : 'text-[var(--vp-c-text-2)]'">
            <template v-if="engineError">{{ engineError }}</template>
            <template v-else-if="!engine">loading the engine…</template>
            <template v-else-if="verdict?.ok">{{ verdict.parameters }} parameters · signature <code>{{ verdict.signature }}</code></template>
            <template v-else-if="verdict">{{ verdict.error }}</template>
          </span>
        </label>
        <div class="grid grid-cols-[minmax(0,1fr)_auto] items-end gap-3">
          <label class="flex flex-col gap-1 text-sm">
            starts
            <select v-model.number="starts" class="rounded-md border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] px-2 py-2">
              <option :value="64">64</option>
              <option :value="256">256</option>
              <option :value="1024">1 024 (production)</option>
            </select>
          </label>
          <button
            type="button"
            class="rounded-md bg-[var(--vp-c-brand-1)] px-4 py-2 text-sm font-semibold text-white disabled:opacity-40"
            :disabled="!verdict?.ok || running || result.points.length < 3"
            @click="runFit"
          >
            {{ running ? 'fitting…' : 'Fit' }}
          </button>
        </div>
        <p class="text-xs leading-relaxed text-[var(--vp-c-text-2)]">
          The engine's production path: parameter boxes from the DRT peaks, a two-phase multistart and Levenberg–Marquardt refinement.
          Candidate search, Lin-KK and ranking run in the Rust pipeline (<code>eis analyze</code>), not in the browser.
        </p>
        <p v-if="fitError" class="text-sm text-[var(--vp-c-danger-1)]">{{ fitError }}</p>
      </section>
    </aside>

    <!-- Right two thirds: spectra and results -->
    <section v-if="result.points.length" class="min-w-0 space-y-4">
      <Plot :series="dataSeries" x-label="Z′ (Ω)" y-label="−Z″ (Ω)" equal label="Nyquist plot: measured and fitted" />
      <BodePlot :curves="bodeCurves" label="Bode plot: modulus and phase, measured and fitted" />

      <template v-if="fit?.ok">
        <div class="grid gap-3 sm:grid-cols-4">
          <div class="rounded-lg border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] p-3"><div class="text-xs text-[var(--vp-c-text-2)]">relative RMSE</div><div class="font-semibold">{{ fmt(fit.relative_rmse) }}</div></div>
          <div class="rounded-lg border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] p-3"><div class="text-xs text-[var(--vp-c-text-2)]">converged</div><div class="font-semibold">{{ fit.converged ? 'yes' : 'no' }}</div></div>
          <div class="rounded-lg border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] p-3"><div class="text-xs text-[var(--vp-c-text-2)]">evaluations</div><div class="font-semibold">{{ fit.evaluations.toLocaleString() }}</div></div>
          <div class="rounded-lg border border-[var(--vp-c-divider)] bg-[var(--vp-c-bg)] p-3"><div class="text-xs text-[var(--vp-c-text-2)]">time</div><div class="font-semibold">{{ elapsed.toFixed(2) }} s</div></div>
        </div>

        <div class="overflow-x-auto rounded-lg border border-[var(--vp-c-divider)]">
          <table class="w-full text-left text-sm">
            <thead class="bg-[var(--vp-c-bg-soft)] text-xs text-[var(--vp-c-text-2)]">
              <tr>
                <th class="px-3 py-2">parameter</th>
                <th class="px-3 py-2">value</th>
                <th class="px-3 py-2">std. error</th>
                <th class="px-3 py-2">data box</th>
                <th class="px-3 py-2">status</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="(p, i) in fit.parameters" :key="p.name" class="border-t border-[var(--vp-c-divider)]">
                <td class="px-3 py-2 font-mono text-xs">{{ p.name }}</td>
                <td class="px-3 py-2 font-mono text-xs">{{ fmt(p.value) }}</td>
                <td class="px-3 py-2 font-mono text-xs">{{ fmt(p.std_error) }}</td>
                <td class="whitespace-nowrap px-3 py-2 font-mono text-xs">{{ fmt(fit.ranges[i]?.[0]) }} – {{ fmt(fit.ranges[i]?.[1]) }}</td>
                <td class="px-3 py-2 text-xs">
                  <span v-if="p.at_bound" class="text-[var(--vp-c-warning-1)]">at bound</span>
                  <span v-else-if="p.identifiable">identifiable</span>
                  <span v-else class="text-[var(--vp-c-warning-1)]">not identifiable</span>
                </td>
              </tr>
            </tbody>
          </table>
        </div>

        <ul v-if="fit.warnings.length" class="space-y-1.5 text-xs text-[var(--vp-c-warning-1)]">
          <li v-for="w in fit.warnings" :key="w">⚠ {{ w }}</li>
        </ul>

        <Plot :series="residualSeries" x-label="frequency (Hz)" y-label="relative residual" x-log label="Relative residuals by frequency" />

        <button type="button" class="rounded-md border border-[var(--vp-c-divider)] px-3 py-1.5 text-sm" @click="downloadReport">
          download the fit report (JSON)
        </button>
      </template>
    </section>
    <section v-else class="flex min-h-64 items-center justify-center rounded-lg border border-dashed border-[var(--vp-c-divider)] p-6 text-sm text-[var(--vp-c-text-2)]">
      Load a spectrum to see its Nyquist and Bode plots here.
    </section>
  </div>
</template>
