<script setup lang="ts">
// The playground page: a title, two tabs sharing one page, and notes. Both
// tabs stay mounted, so the circuit drawn in the simulator survives a visit
// to the analysis tab. The shell takes the navigation bar's width, so the
// content lines up with the logo on the left and the GitHub icon on the right.
import { shared } from "../../lab/store";
import SimulatorTab from "./SimulatorTab.vue";
import AnalysisTab from "./AnalysisTab.vue";

const tabs = [
  { id: "simulator", label: "Simulate" },
  { id: "analysis", label: "Analysis" },
] as const;
</script>

<template>
  <div class="lab-shell">
    <header class="mb-6">
      <h1 class="text-3xl font-semibold tracking-tight">Playground</h1>
      <p class="mt-2 max-w-3xl text-[var(--vp-c-text-2)]">
        Simulate a spectrum with the engine's own forward model, or load a measured one and fit a circuit with the production path. Both run in the page: nothing is uploaded.
      </p>
    </header>

    <div role="tablist" aria-label="Playground" class="mb-6 flex gap-1 border-b border-[var(--vp-c-divider)]">
      <button
        v-for="tab in tabs"
        :id="'tab-' + tab.id"
        :key="tab.id"
        type="button"
        role="tab"
        :aria-selected="shared.tab === tab.id"
        :aria-controls="'panel-' + tab.id"
        class="-mb-px border-b-2 px-4 py-2 text-sm font-semibold transition"
        :class="
          shared.tab === tab.id
            ? 'border-[var(--vp-c-brand-1)] text-[var(--vp-c-brand-1)]'
            : 'border-transparent text-[var(--vp-c-text-2)] hover:text-[var(--vp-c-text-1)]'
        "
        @click="shared.tab = tab.id"
      >
        {{ tab.label }}
      </button>
    </div>

    <div id="panel-simulator" role="tabpanel" aria-labelledby="tab-simulator" v-show="shared.tab === 'simulator'">
      <SimulatorTab />
    </div>
    <div id="panel-analysis" role="tabpanel" aria-labelledby="tab-analysis" v-show="shared.tab === 'analysis'">
      <AnalysisTab />
    </div>

    <footer class="mt-10 border-t border-[var(--vp-c-divider)] pt-4 text-xs leading-relaxed text-[var(--vp-c-text-2)]">
      The circuit editor is <a href="https://jigonzalez930209.github.io/velo-circuit/">velo-circuit</a>. Its Boukamp DSL is converted to the engine's dialect before any computation: <code>Q</code> becomes <code>CPE</code>, and values in braces are dropped (the engine takes them as parameters). Elements the engine does not implement (<code>Pdw</code>, <code>CC</code>, <code>HN</code>) are refused by name, not approximated.
    </footer>
  </div>
</template>

<style scoped>
.lab-shell {
  width: calc(100% - 48px);
  max-width: 1376px;
  margin: 0 auto;
  padding: 32px 0 56px;
}
@media (min-width: 768px) {
  .lab-shell {
    width: calc(100% - 64px);
  }
}
</style>
