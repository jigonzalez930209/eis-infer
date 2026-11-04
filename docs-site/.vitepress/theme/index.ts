import DefaultTheme from "vitepress/theme";
import type { Theme } from "vitepress";
import type { Component } from "vue";
import "./style.css";
import AnimFrame from "./components/AnimFrame.vue";
import Card from "./components/Card.vue";
import CardGrid from "./components/CardGrid.vue";
import Icon from "./components/Icon.vue";
import WasmPlayground from "./components/WasmPlayground.vue";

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
    for (const [path, module] of Object.entries(animations)) {
      const name = path.split("/").pop()!.replace(".vue", "");
      app.component(name, module.default);
    }
  },
} satisfies Theme;
