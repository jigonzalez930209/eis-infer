// Circuit helpers shared by the playground tabs.
//
// Two dialects meet here. The editor (velo-circuit) writes the Boukamp DSL with
// `Q` for a constant-phase element and braces for values (`R0{50}-Q1{1e-5,0.8}`).
// The engine (eis-core, WASM) writes `CPE` and never takes values in the code.
// `toEngineCode` translates the first into the second through the editor's own
// parser, so the translation follows the grammar instead of a string match.
import { parseBoukamp } from "velo-circuit";

/** A node of the AST returned by `parseBoukamp` (only the fields used here). */
type VeloNode =
  | { type: "element"; kind: string; id: number }
  | { type: "series" | "parallel"; children: VeloNode[] };


/** Element kinds the engine implements, keyed by the editor's kind. */
const ENGINE_KIND: Record<string, string> = {
  R: "R",
  C: "C",
  L: "L",
  Q: "CPE",
  W: "W",
  Ws: "Ws",
  Wo: "Wo",
  G: "G",
};

export type EngineCode =
  | { ok: true; code: string }
  | { ok: false; error: string };

/**
 * Translates an editor circuit into the engine's code. Returns an error for
 * syntax the editor rejects and for elements the engine does not implement
 * (`Pdw`, `CC`, `HN`).
 */
export function toEngineCode(dsl: string): EngineCode {
  const trimmed = dsl.trim();
  if (!trimmed) return { ok: false, error: "the circuit is empty" };
  let ast: VeloNode;
  try {
    ast = parseBoukamp(trimmed) as VeloNode | { type: "parse"; message: string };
  } catch (error) {
    return { ok: false, error: String((error as Error).message ?? error) };
  }
  // The parser reports a syntax error as a value, not as an exception.
  if (ast.type === "parse") {
    return { ok: false, error: (ast as { message: string }).message };
  }
  const unsupported: string[] = [];
  const emit = (node: VeloNode): string => {
    if (node.type === "element") {
      const token = ENGINE_KIND[node.kind];
      if (!token) {
        unsupported.push(node.kind);
        return "";
      }
      return `${token}${node.id}`;
    }
    const parts = node.children.map(emit);
    return node.type === "series"
      ? parts.join("-")
      : `p(${parts.join(",")})`;
  };
  const code = emit(ast);
  if (unsupported.length) {
    const kinds = [...new Set(unsupported)].join(", ");
    return {
      ok: false,
      error: `${kinds} ${unsupported.length > 1 ? "are" : "is"} not implemented by the engine`,
    };
  }
  return { ok: true, code };
}

/** Engine code → editor DSL (`CPE1` → `Q1`). Values are not produced. */
export function toEditorDsl(code: string): string {
  return code.replace(/\bCPE(\d+)/g, "Q$1");
}

/**
 * Default value of a parameter, by its engine name (`R0`, `CPE1.Q`, `Wo2.tau`).
 * The values are typical magnitudes for an electrode, not fitted results.
 */
export function defaultValue(name: string): number {
  const [element, suffix] = name.split(".");
  if (suffix !== undefined) {
    // Suffixed parameters belong to a CPE or a distributed element.
    switch (suffix) {
      case "n":
        return 0.85;
      case "alpha":
        return 0.5;
      case "phi":
        return 1;
      case "Q":
        return 1e-4;
      case "tau":
        return 1;
      case "R":
        return 50;
      default:
        return 1;
    }
  }
  // A one-parameter element is named by its kind and an index (`R0`, `C2`).
  switch (element.replace(/\d+$/, "")) {
    case "C":
      return 1e-5;
    case "L":
      return 1e-6;
    case "W":
      return 10;
    default:
      return 100;
  }
}

/** Slider range of a parameter: linear for exponents, log10 otherwise. */
export function sliderRange(name: string): {
  linear: boolean;
  min: number;
  max: number;
} {
  const suffix = name.includes(".") ? name.split(".")[1] : "";
  if (suffix === "n" || suffix === "alpha")
    return { linear: true, min: 0.1, max: 1 };
  return { linear: false, min: 1e-9, max: 1e7 };
}

/**
 * The values for `names`: the previous value of a name that survives an edit,
 * the default otherwise, so editing the circuit keeps the sliders in place.
 */
export function keepValues(
  names: string[],
  previous: Record<string, number>,
): Record<string, number> {
  const next: Record<string, number> = {};
  for (const name of names) {
    next[name] = previous[name] ?? defaultValue(name);
  }
  return next;
}
