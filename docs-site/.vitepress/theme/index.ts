import DefaultTheme from "vitepress/theme";
import type { Theme } from "vitepress";
import { defineAsyncComponent, type Component } from "vue";
import "./style.css";
import AnimFrame from "./components/AnimFrame.vue";
import Card from "./components/Card.vue";
import CardGrid from "./components/CardGrid.vue";
import Icon from "./components/Icon.vue";
import WasmPlayground from "./components/WasmPlayground.vue";
import Cite from "./components/Cite.vue";
import Refs from "./components/Refs.vue";

// Every animation in components/anim/ is registered under its file name.
const animations = import.meta.glob<{ default: Component }>(
  "./components/anim/*.vue",
  { eager: true },
);

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component("AnimFrame", AnimFrame);
    app.component("Card", Card);
    app.component("CardGrid", CardGrid);
    app.component("Icon", Icon);
    app.component("WasmPlayground", WasmPlayground);
    // Loaded on demand: the editor and the engine glue are needed by one page.
    app.component(
      "LabPlayground",
      defineAsyncComponent(() => import("./components/lab/LabPlayground.vue")),
    );
    app.component("Cite", Cite);
    app.component("Refs", Refs);
    for (const [path, module] of Object.entries(animations)) {
      const name = path.split("/").pop()!.replace(".vue", "");
      app.component(name, module.default);
    }
  },
} satisfies Theme;
