// Copies the paper's bibliography into the theme so the pages can cite it.
// Source of truth: paper/references.json (keys are the citation keys).
import { readFileSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = resolve(here, "../../paper/references.json");
const target = resolve(here, "../.vitepress/theme/references.json");

const { entries } = JSON.parse(readFileSync(source, "utf8"));
const refs = Object.fromEntries(
  entries.map(({ key, authors, title, venue, year, edition }) => [
    key,
    { authors, title, venue, year: String(year), edition: edition ?? null },
  ]),
);
writeFileSync(target, JSON.stringify(refs, null, 2) + "\n");
console.log(`wrote ${Object.keys(refs).length} references to ${target}`);
