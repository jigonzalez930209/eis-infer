<script setup lang="ts">
// The reference list of a page: the entries it cites, in the order given.
import { reference, missing } from "../lab/refs";

const props = defineProps<{ keys: string[] }>();
const unknown = missing(props.keys);
if (unknown.length) console.warn(`unknown citation keys: ${unknown.join(", ")}`);
</script>

<template>
  <section class="refs not-prose mt-10 border-t border-[var(--vp-c-divider)] pt-4">
    <h2 class="mb-3 text-lg font-semibold">References</h2>
    <ol class="list-decimal space-y-2 pl-5 text-sm leading-relaxed text-[var(--vp-c-text-2)]">
      <li v-for="k in props.keys" :key="k" :id="'ref-' + k">
        <template v-if="reference(k)">
          {{ reference(k)!.authors }} ({{ reference(k)!.year }}).
          <span class="text-[var(--vp-c-text-1)]">{{ reference(k)!.title }}.</span>
          <em>{{ reference(k)!.venue }}</em><template v-if="reference(k)!.edition">, {{ reference(k)!.edition }} ed.</template>.
        </template>
        <template v-else>unknown reference “{{ k }}”</template>
      </li>
    </ol>
  </section>
</template>
