// Circuit presets: the equivalent circuits that recur in EIS practice, in the
// editor's DSL. `refs` are keys of the paper's bibliography (see refs.ts).
export interface Preset {
  id: string;
  name: string;
  dsl: string;
  note: string;
  refs: string[];
}

export const PRESETS: Preset[] = [
  {
    id: "randles-warburg",
    name: "Randles, semi-infinite diffusion",
    dsl: "R0-p(R1,Q1)-W2",
    note: "Solution resistance, one charge-transfer arc with a CPE, and a Warburg tail.",
    refs: ["barsoukov2005"],
  },
  {
    id: "randles-finite",
    name: "Randles, finite diffusion",
    dsl: "R0-p(R1,Q1)-Wo2",
    note: "As above with a finite-length (open) Warburg: the tail bends into a capacitive spike.",
    refs: ["barsoukov2005"],
  },
  {
    id: "two-arcs",
    name: "Two time constants (two CPE arcs)",
    dsl: "R0-p(R1,Q1)-p(R2,Q2)",
    note: "Two depressed arcs in series: two processes with distinct time constants.",
    refs: ["wang2021eis"],
  },
  {
    id: "rc-ladder",
    name: "Three-RC ladder",
    dsl: "R0-p(R1,C1)-p(R2,C2)-p(R3,C3)",
    note: "Ideal capacitors: three well-separated relaxations, the textbook case.",
    refs: ["barsoukov2005"],
  },
  {
    id: "inductive-arc",
    name: "Inductive loop and arc",
    dsl: "R0-L1-p(R2,Q2)",
    note: "An inductive branch at high frequency, typical of wiring or a passivated electrode.",
    refs: ["wang2021eis"],
  },
  {
    id: "short-warburg",
    name: "Short Warburg (bounded diffusion)",
    dsl: "R0-p(R1,Q1)-Ws2",
    note: "A bounded diffusion element: the tail turns vertical at low frequency.",
    refs: ["barsoukov2005"],
  },
];

export const presetById = (id: string) => PRESETS.find((p) => p.id === id) ?? null;
