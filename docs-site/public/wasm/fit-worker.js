// Module worker of the documentation playground: the fit is synchronous and
// takes seconds at the production budget, so it never runs on the page thread.
import init, { fit } from "./eis_wasm.js";

const ready = init();
self.onmessage = async ({ data }) => {
  await ready;
  const started = performance.now();
  const result = JSON.parse(fit(JSON.stringify(data)));
  self.postMessage({ ...result, elapsed_ms: performance.now() - started });
};
