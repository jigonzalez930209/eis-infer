// Unit tests of the playground's pure logic (run: node --test tests/).
import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { toEngineCode, toEditorDsl, defaultValue, keepValues } from "../.vitepress/theme/lab/circuit.ts";
import { loadSpectrum, detectDelimiter, mappingFromHeader } from "../.vitepress/theme/lab/spectrum.ts";

test("editor DSL becomes the engine's DSL: Q is CPE, values are dropped", () => {
  const r = toEngineCode("R0{50}-p(R1{100},Q1{1e-5,0.8})-p(R2,C2)-Wo3");
  assert.deepEqual(r, { ok: true, code: "R0-p(R1,CPE1)-p(R2,C2)-Wo3" });
});

test("elements the engine does not implement are reported by kind", () => {
  const r = toEngineCode("R0-p(R1,CC2)-HN3");
  assert.equal(r.ok, false);
  assert.match(r.error, /CC, HN are not implemented/);
});

test("a syntax error comes back as a message, not an exception", () => {
  const r = toEngineCode("R0-p(R1,)");
  assert.equal(r.ok, false);
  assert.ok(r.error.length > 0);
});

test("engine code converts back to the editor dialect", () => {
  assert.equal(toEditorDsl("R0-p(R1,CPE1)-CPE10"), "R0-p(R1,Q1)-Q10");
});

test("defaults: one-parameter elements by kind, suffixed ones by suffix", () => {
  assert.equal(defaultValue("R0"), 100);
  assert.equal(defaultValue("C2"), 1e-5);
  assert.equal(defaultValue("CPE1.Q"), 1e-4);
  assert.equal(defaultValue("CPE1.n"), 0.85);
  assert.equal(defaultValue("Wo2.R"), 50);
});

test("keepValues preserves edited values and defaults new names", () => {
  const next = keepValues(["R0", "CPE1.Q", "R9"], { R0: 7, "CPE1.Q": 3e-5 });
  assert.deepEqual(next, { R0: 7, "CPE1.Q": 3e-5, R9: 100 });
});

test("delimiter detection: tab, semicolon and comma files", () => {
  assert.equal(detectDelimiter(["1\t2\t3", "4\t5\t6"]), "\t");
  assert.equal(detectDelimiter(["1;2;3", "4;5;6"]), ";");
  assert.equal(detectDelimiter(["1,2,3", "4,5,6"]), ",");
  assert.equal(detectDelimiter(["1 2 3", "4 5 6"]), " ");
});

test("the example spectrum loads with its header and the physical sign", () => {
  const text = readFileSync(new URL("../public/wasm/example-spectrum.csv", import.meta.url), "utf8");
  const r = loadSpectrum(text);
  assert.equal(r.error, null);
  assert.equal(r.report.header, true);
  assert.equal(r.report.flipped, false);
  assert.equal(r.report.used, 36);
  assert.ok(r.points.every((p, i, a) => i === 0 || a[i - 1].frequency_hz < p.frequency_hz));
});

test("a file that exports -Z'' is flipped automatically", () => {
  const text = "f,Z',Z''\n100,10,5\n10,20,8\n1,30,12\n0.1,40,9\n";
  const r = loadSpectrum(text);
  assert.equal(r.report.flipped, true);
  assert.ok(r.points.every((p) => p.z_im < 0));
});

test("a header that starts with '-' names −Z'' and is negated on load", () => {
  // The column holds −Z'' = +5 (capacitive), so Z'' = −5 after the negation.
  const r = loadSpectrum("f,Z',-Z''\n100,10,5\n10,20,8\n");
  assert.equal(r.report.flipped, false);
  assert.equal(r.points.find((p) => p.frequency_hz === 100).z_im, -5);
});

test("sign can be forced: as-is keeps what the file says", () => {
  const text = "f,Z',Z''\n100,10,5\n10,20,8\n";
  const at100 = loadSpectrum(text, { imagSign: "as-is" }).points.find((p) => p.frequency_hz === 100);
  assert.equal(at100.z_im, 5);
});

test("header names with units and the minus sign convention", () => {
  const m = mappingFromHeader(["Frequency (Hz)", "Re(Z) (Ohm)", "-Im(Z) (Ohm)"]);
  assert.deepEqual(m, { kind: "cartesian", frequency: 0, re: 1, im: 2 });
  const polar = mappingFromHeader(["freq", "|Z|", "Phase (deg)"]);
  assert.equal(polar.kind, "polar");
});

test("polar data converts to Cartesian; degrees are detected", () => {
  const text = "freq;modulus;phase\n10;100;-90\n1;200;-45\n0.1;300;0\n";
  const r = loadSpectrum(text);
  assert.equal(r.report.phaseUnit, "deg");
  assert.equal(r.report.delimiter, ";");
  // f = 0.1 Hz, phase 0 → purely real.
  const low = r.points.find((p) => p.frequency_hz === 0.1);
  assert.ok(Math.abs(low.z_re - 300) < 1e-9 && Math.abs(low.z_im) < 1e-9);
});

test("decimal commas with semicolons, NaN rows, duplicates and sorting", () => {
  const text = "freq;re;im\n100;1,5;-0,5\n100;1,5;-0,5\n10;2,5;-1,0\nx;1;1\n1;3,5;-2,0\n";
  const r = loadSpectrum(text);
  assert.equal(r.points.length, 3);
  assert.equal(r.report.duplicates, 1);
  assert.equal(r.report.invalid, 1);
  assert.deepEqual(r.points.map((p) => p.frequency_hz), [1, 10, 100]);
  assert.equal(r.points[0].z_re, 3.5);
});

test("warnings cover the quality checks a user needs to see", () => {
  const text = "f,Z',Z''\n1e4,1,-0.5\n1e3,2,-1\n1e2,3,-1\n";
  const r = loadSpectrum(text);
  assert.ok(r.report.warnings.some((w) => /only 3 usable points/.test(w)));
  assert.ok(r.report.warnings.some((w) => /below 1 Hz/.test(w)));
});

test("an empty or unreadable text returns an error, not a throw", () => {
  assert.equal(loadSpectrum("").points.length, 0);
  assert.ok(loadSpectrum("").error);
  assert.ok(loadSpectrum("just words\nmore words").error);
});

import { PRESETS } from "../.vitepress/theme/lab/presets.ts";

test("every preset is valid in the engine's dialect and has a reference", () => {
  assert.ok(PRESETS.length >= 5);
  for (const preset of PRESETS) {
    const r = toEngineCode(preset.dsl);
    assert.equal(r.ok, true, `${preset.id}: ${r.error}`);
    assert.ok(preset.refs.length > 0, preset.id);
  }
});
