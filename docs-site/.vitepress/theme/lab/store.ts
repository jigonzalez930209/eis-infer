// State shared by the playground tabs: the simulator hands its spectrum and
// circuit to the analysis tab. Per-page only; nothing is persisted.
import { reactive } from "vue";
import type { Point } from "./spectrum";

export const shared = reactive<{
  spectrum: { label: string; points: Point[] } | null;
  circuit: string;
  tab: "simulator" | "analysis";
}>({
  spectrum: null,
  circuit: "",
  tab: "simulator",
});
