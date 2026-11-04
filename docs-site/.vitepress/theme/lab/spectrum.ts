// Loads a measured impedance spectrum from text.
//
// The loader is a sequence of decisions, each one detected from the text and
// each one overridable by the user:
//
//   1. comments and blank lines are dropped (`#`, `%`, `//`);
//   2. the delimiter is the one that splits the lines into a stable number of
//      fields (tab, semicolon, comma, then whitespace);
//   3. a row with a non-numeric cell is the header;
//   4. the header names (or the column count) choose the mapping: Cartesian
//      `frequency, Z', Z''` or polar `frequency, |Z|, phase`;
//   5. the sign of Z'' is checked against the physics: a capacitive arc has
//      Z'' < 0, so a file that mostly holds positive Z'' exports −Z'' and is
//      flipped;
//   6. rows are cleaned (non-finite, non-positive frequency, duplicates) and
//      sorted by ascending frequency.
//
// The report says what was decided and why, so the user can see it and
// correct it. The measurement itself is never smoothed or thinned.

export interface Point {
  frequency_hz: number;
  z_re: number;
  z_im: number;
}

export type Delimiter = "\t" | ";" | "," | " ";
export type Mapping =
  | { kind: "cartesian"; frequency: number; re: number; im: number }
  | { kind: "polar"; frequency: number; modulus: number; phase: number };

export interface LoadOptions {
  /** Force a delimiter; detected when omitted. */
  delimiter?: Delimiter;
  /** Force header on/off; detected when omitted. */
  header?: boolean;
  /** Force the column mapping; guessed from the header when omitted. */
  mapping?: Mapping;
  /** Sign of Z'': `auto` flips a file that mostly holds −Z''. */
  imagSign?: "auto" | "as-is" | "flip";
  /** Phase unit for polar data; `auto` reads |phase| > 2π as degrees. */
  phaseUnit?: "auto" | "deg" | "rad";
}

export interface LoadReport {
  delimiter: Delimiter;
  header: boolean;
  headerNames: string[];
  mapping: Mapping;
  /** The mapping was guessed from the header or the column count. */
  guessed: boolean;
  phaseUnit: "deg" | "rad" | null;
  flipped: boolean;
  rows: number;
  used: number;
  invalid: number;
  duplicates: number;
  fmin: number;
  fmax: number;
  decades: number;
  warnings: string[];
}

export interface LoadResult {
  points: Point[];
  report: LoadReport;
  preview: string[][];
  error: string | null;
}

const DELIMITERS: Delimiter[] = ["\t", ";", ",", " "];
const isComment = (line: string) => /^(#|%|\/\/)/.test(line.trim());

function split(line: string, delimiter: Delimiter): string[] {
  const cells =
    delimiter === " "
      ? line.trim().split(/\s+/)
      : line.split(delimiter).map((cell) => cell.trim());
  return cells;
}

/** A decimal comma is accepted when the comma is not the delimiter. */
function number(cell: string, delimiter: Delimiter): number {
  const text =
    delimiter === "," ? cell.trim() : cell.trim().replace(/^(-?\d+),(\d+)/, "$1.$2");
  if (text === "") return NaN;
  return Number(text);
}

/** The delimiter with the most stable field count (≥ 2) over the first rows. */
export function detectDelimiter(lines: string[]): Delimiter {
  const sample = lines.filter((line) => !isComment(line)).slice(0, 6);
  let best: Delimiter = ",";
  let bestScore = -1;
  for (const delimiter of DELIMITERS) {
    const counts = sample.map((line) => split(line, delimiter).length);
    if (!counts.length) break;
    const width = counts[0];
    if (width < 2) continue;
    const stable = counts.filter((count) => count === width).length;
    // Ties go to the earlier candidate: tab, semicolon, comma, space.
    const score = stable * 10 + width;
    if (stable === counts.length && score > bestScore) {
      best = delimiter;
      bestScore = score;
    }
  }
  return best;
}

const normalise = (header: string) =>
  header.toLowerCase().replace(/\s+/g, "").replace(/_/g, "");

/** Maps header names to a mapping, or `null` when the names are not clear. */
export function mappingFromHeader(names: string[]): Mapping | null {
  const parsed = names.map((name) => {
    const raw = normalise(name);
    // Strip a trailing unit "(ohm)" but keep the "(z)" of "re(z)".
    const bare = raw.replace(/\[[^\]]*\]$|\((?!z\))[^)]*\)$/g, "");
    return { raw, bare };
  });
  const find = (test: (n: { raw: string; bare: string }) => boolean) =>
    parsed.findIndex(test);
  const frequency = find(
    ({ bare }) => /^(f|freq|frequency|frequencyhz|hz|fhz)$/.test(bare) || bare.includes("freq"),
  );
  const re = find(({ bare }) =>
    /^(z'|zre|zreal|re|real|zprime|re\(z\)|zr|realz|rez)$/.test(bare),
  );
  const im = find(({ bare }) =>
    /^-?(z''|zim|zimag|zimaginary|im|imag|imaginary|zi|imz|zdoubleprime|im\(z\))$/.test(bare),
  );
  if (frequency >= 0 && re >= 0 && im >= 0) {
    return { kind: "cartesian", frequency, re, im };
  }
  const modulus = find(({ bare }) => /^(\|z\||zmod|mod|modulus|absz|abs|zabs)$/.test(bare));
  const phase = find(({ bare }) => /phase|phi|theta|angle/.test(bare));
  if (frequency >= 0 && modulus >= 0 && phase >= 0) {
    return { kind: "polar", frequency, modulus, phase };
  }
  return null;
}

/** A header cell that starts with "-" names −Z'' (or −Im), so it is negated. */
const negatedHeader = (names: string[], index: number) =>
  index >= 0 && /^\s*-/.test(names[index] ?? "");

function headerOf(row: string[]) {
  return row.map((cell) => cell.replace(/^"|"$/g, "").trim());
}

/**
 * Parses a spectrum. Never throws: a text that cannot be read comes back with
 * `error` set and no points.
 */
export function loadSpectrum(text: string, options: LoadOptions = {}): LoadResult {
  const lines = text
    .replace(/^﻿/, "")
    .split(/\r?\n/)
    .filter((line) => line.trim() !== "" && !isComment(line));
  const empty: LoadReport = {
    delimiter: ",",
    header: false,
    headerNames: [],
    mapping: { kind: "cartesian", frequency: 0, re: 1, im: 2 },
    guessed: true,
    phaseUnit: null,
    flipped: false,
    rows: 0,
    used: 0,
    invalid: 0,
    duplicates: 0,
    fmin: NaN,
    fmax: NaN,
    decades: 0,
    warnings: [],
  };
  if (!lines.length) {
    return { points: [], report: empty, preview: [], error: "the text is empty" };
  }

  const delimiter = options.delimiter ?? detectDelimiter(lines);
  const rows = lines.map((line) => split(line, delimiter));
  const width = Math.max(...rows.slice(0, 6).map((row) => row.length));
  if (width < 2) {
    return {
      points: [],
      report: { ...empty, delimiter },
      preview: rows.slice(0, 5),
      error: "the rows have fewer than two columns",
    };
  }

  const firstIsText = rows[0].some((cell) => cell !== "" && Number.isNaN(number(cell, delimiter)));
  const header = options.header ?? firstIsText;
  const headerNames = header ? headerOf(rows[0]) : [];
  const dataRows = header ? rows.slice(1) : rows;

  let mapping: Mapping | null = options.mapping ?? null;
  let guessed = false;
  if (!mapping) {
    mapping = header ? mappingFromHeader(headerNames) : null;
    guessed = true;
    if (!mapping) {
      if (width < 3) {
        return {
          points: [],
          report: { ...empty, delimiter, header, headerNames },
          preview: rows.slice(0, 5),
          error: "a spectrum needs three columns: frequency, Z' and Z''",
        };
      }
      mapping = { kind: "cartesian", frequency: 0, re: 1, im: 2 };
    }
  }

  // Polar input: an automatic unit reads a phase beyond 2π as degrees.
  let phaseUnit: "deg" | "rad" | null = null;
  if (mapping.kind === "polar") {
    const phaseColumn = mapping.phase;
    const peak = Math.max(
      0,
      ...dataRows
        .map((row) => Math.abs(number(row[phaseColumn] ?? "", delimiter)))
        .filter(Number.isFinite),
    );
    phaseUnit =
      options.phaseUnit && options.phaseUnit !== "auto"
        ? options.phaseUnit
        : peak > 2 * Math.PI
          ? "deg"
          : "rad";
  }

  const negateIm = mapping.kind === "cartesian" && negatedHeader(headerNames, mapping.im);
  const raw: Point[] = [];
  let invalid = 0;
  for (const row of dataRows) {
    const f = number(row[mapping.frequency] ?? "", delimiter);
    let zre: number;
    let zim: number;
    if (mapping.kind === "cartesian") {
      zre = number(row[mapping.re] ?? "", delimiter);
      zim = number(row[mapping.im] ?? "", delimiter);
      if (negateIm) zim = -zim;
    } else {
      const modulus = number(row[mapping.modulus] ?? "", delimiter);
      const phase = number(row[mapping.phase] ?? "", delimiter);
      const angle = phaseUnit === "deg" ? (phase * Math.PI) / 180 : phase;
      zre = modulus * Math.cos(angle);
      zim = modulus * Math.sin(angle);
    }
    if (!(Number.isFinite(f) && f > 0 && Number.isFinite(zre) && Number.isFinite(zim))) {
      invalid += 1;
      continue;
    }
    raw.push({ frequency_hz: f, z_re: zre, z_im: zim });
  }

  // Sign of Z'': a file whose Z'' is mostly positive exports −Z''.
  const positive = raw.filter((p) => p.z_im > 0).length;
  const imagSign = options.imagSign ?? "auto";
  const flipped =
    imagSign === "flip" || (imagSign === "auto" && raw.length > 0 && positive > raw.length / 2);
  if (flipped) for (const p of raw) p.z_im = -p.z_im;

  raw.sort((a, b) => a.frequency_hz - b.frequency_hz);
  const points: Point[] = [];
  let duplicates = 0;
  for (const p of raw) {
    if (points.length && points[points.length - 1].frequency_hz === p.frequency_hz) {
      duplicates += 1;
      continue;
    }
    points.push(p);
  }

  const fmin = points.length ? points[0].frequency_hz : NaN;
  const fmax = points.length ? points[points.length - 1].frequency_hz : NaN;
  const decades = points.length ? Math.log10(fmax / fmin) : 0;
  const warnings: string[] = [];
  if (points.length < 10)
    warnings.push(`only ${points.length} usable points: a fit is not reliable below 10`);
  if (points.length >= 2 && decades < 3)
    warnings.push(`the band covers ${decades.toFixed(1)} decades: fewer than 3 are too narrow to separate arcs`);
  if (points.length && fmin > 1)
    warnings.push("no data below 1 Hz: diffusion and charge-transfer resistances may be unconstrained");
  if (points.length && fmax < 1e3)
    warnings.push("no data above 1 kHz: the electrolyte resistance may be unconstrained");
  if (invalid) warnings.push(`${invalid} rows dropped (not numeric or non-positive frequency)`);
  if (duplicates) warnings.push(`${duplicates} duplicate frequencies dropped`);

  return {
    points,
    report: {
      delimiter,
      header,
      headerNames,
      mapping,
      guessed,
      phaseUnit,
      flipped,
      rows: dataRows.length,
      used: points.length,
      invalid,
      duplicates,
      fmin,
      fmax,
      decades: Number.isFinite(decades) ? decades : 0,
      warnings,
    },
    preview: rows.slice(0, 8),
    error: points.length ? null : "no usable rows",
  };
}
