// Client of the eis-wasm module: one lazy load shared by the playground tabs.
// `parse` and `simulate` run on the page thread (they are fast); the fit runs
// in a module worker (public/wasm/fit-worker.js) so the page never freezes.
import { withBase } from "vitepress";

export interface Verdict {
  ok: boolean;
  error: string | null;
  parameters: number;
  signature: string;
  code: string;
  extended: boolean;
  parameter_names: string[];
}

export interface Impedance {
  frequency_hz: number;
  z_re: number;
  z_im: number;
}

export interface SimulateResponse {
  ok: boolean;
  error: string | null;
  parameter_names: string[];
  z: Impedance[];
}

export interface FitParameter {
  name: string;
  value: number;
  std_error: number | null;
  identifiable: boolean;
  at_bound: boolean;
}

export interface FitResponse {
  ok: boolean;
  error: string | null;
  circuit: string;
  parameters: FitParameter[];
  converged: boolean;
  stalled: boolean;
  iterations: number;
  evaluations: number;
  relative_rmse: number;
  rss: number;
  simulated: Impedance[];
  curve: Impedance[];
  residuals: { frequency_hz: number; relative: number }[];
  warnings: string[];
  ranges: [number, number][];
  elapsed_ms?: number;
}

export interface Engine {
  parse(code: string): Verdict;
  simulate(request: {
    circuit: string;
    parameters: number[];
    frequencies: number[];
    extended_diffusion?: boolean;
  }): SimulateResponse;
}

/** The exports of the wasm-bindgen glue (public/wasm/eis_wasm.js). */
interface WasmModule {
  default: () => Promise<unknown>;
  parse_circuit: (code: string) => string;
  simulate: (request: string) => string;
}

let loading: Promise<Engine> | null = null;

/** Loads the module once; rejects with a readable message if it is not built. */
export function loadEngine(): Promise<Engine> {
  loading ??= (async () => {
    // The glue lives in public/: the browser must import it as served. A
    // plain import() would make Vite try to transform it in dev, so the
    // import is made through a function Vite does not analyse.
    const importAsServed = new Function("url", "return import(url)") as (
      url: string,
    ) => Promise<WasmModule>;
    const module = await importAsServed(withBase("/wasm/eis_wasm.js"));
    await module.default();
    return {
      parse: (code: string) => JSON.parse(module.parse_circuit(code)) as Verdict,
      simulate: (request) =>
        JSON.parse(module.simulate(JSON.stringify(request))) as SimulateResponse,
    };
  })().catch((error) => {
    loading = null;
    throw new Error(
      `the WebAssembly module is not built (npm run wasm): ${(error as Error).message}`,
    );
  });
  return loading;
}

/** A fresh fit worker; the caller terminates it. */
export function createFitWorker(): Worker {
  return new Worker(withBase("/wasm/fit-worker.js"), { type: "module" });
}
