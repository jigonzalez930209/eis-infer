import { defineConfig } from "vitepress";
import tailwindcss from "@tailwindcss/vite";

const guide = [
  {
    text: "Getting started",
    items: [
      { text: "Introduction", link: "/guide/" },
      { text: "Installation", link: "/guide/installation" },
      { text: "Quick start", link: "/guide/quick-start" },
      { text: "The paper", link: "/guide/paper" },
    ],
  },
  {
    text: "Using the engine",
    items: [
      { text: "Input formats", link: "/guide/input-formats" },
      { text: "Configuration", link: "/guide/configuration" },
      { text: "Reading the report", link: "/guide/outputs" },
      { text: "Decision states", link: "/guide/decision-states" },
      { text: "Multiseed consensus", link: "/guide/multiseed" },
      { text: "Predictive splits", link: "/guide/splits" },
    ],
  },
  {
    text: "Operations",
    items: [
      { text: "Reproducibility", link: "/guide/reproducibility" },
      { text: "Troubleshooting", link: "/guide/troubleshooting" },
      { text: "Limitations", link: "/guide/limitations" },
    ],
  },
];

const algorithms = [
  {
    text: "Overview",
    items: [{ text: "The pipeline", link: "/algorithms/" }],
  },
  {
    text: "Data",
    items: [
      { text: "Circuit language", link: "/algorithms/circuit-dsl" },
      { text: "Ingestion and quality control", link: "/algorithms/quality" },
      { text: "Lin-KK validation", link: "/algorithms/lin-kk" },
      { text: "Distribution of relaxation times", link: "/algorithms/drt" },
    ],
  },
  {
    text: "Fitting",
    items: [
      { text: "Candidate generation", link: "/algorithms/candidates" },
      { text: "Multistart fitting", link: "/algorithms/multistart" },
      { text: "Levenberg–Marquardt", link: "/algorithms/levenberg-marquardt" },
      { text: "Nesting repair", link: "/algorithms/nesting" },
      { text: "Neighbourhood search", link: "/algorithms/neighbourhood" },
    ],
  },
  {
    text: "Evidence",
    items: [
      { text: "Certification and ranking", link: "/algorithms/ranking" },
      { text: "Instrument accuracy", link: "/algorithms/instrument-accuracy" },
      { text: "Identifiability", link: "/algorithms/identifiability" },
      { text: "Prediction envelope", link: "/algorithms/prediction" },
      { text: "Decision cascade", link: "/algorithms/decision" },
      { text: "Multiseed consensus", link: "/algorithms/consensus" },
    ],
  },
];

const api = [
  {
    text: "Bindings",
    items: [
      { text: "Overview", link: "/api/" },
      { text: "WebAssembly", link: "/api/wasm" },
      { text: "Python", link: "/api/python" },
    ],
  },
  {
    text: "Command line",
    items: [
      { text: "CLI overview", link: "/api/cli" },
      { text: "CLI reference", link: "/api/cli-reference" },
    ],
  },
  {
    text: "Rust crates",
    items: [
      { text: "Crate map", link: "/api/rust/" },
      { text: "eis-core", link: "/api/rust/eis-core" },
      { text: "eis-fit", link: "/api/rust/eis-fit" },
      { text: "eis-pipeline", link: "/api/rust/eis-pipeline" },
      { text: "Report schema", link: "/api/report-schema" },
    ],
  },
];

// GitHub Pages serves the project site under /<repository>/; the deploy
// workflow sets DOCS_BASE, local builds keep the root.
const base = process.env.DOCS_BASE ?? "/";

export default defineConfig({
  base,
  title: "EIS-Infer",
  description:
    "Auditable multimodel equivalent-circuit analysis of electrochemical impedance spectra.",
  cleanUrls: true,
  lastUpdated: true,
  head: [
    ["link", { rel: "icon", type: "image/svg+xml", href: `${base}favicon.svg` }],
    ["meta", { name: "theme-color", content: "#14b8a6" }],
  ],
  markdown: {
    math: false,
    theme: { light: "github-light", dark: "github-dark" },
  },
  vite: {
    plugins: [tailwindcss()],
  },
  themeConfig: {
    logo: "/logo.svg",
    nav: [
      { text: "Guide", link: "/guide/", activeMatch: "/guide/" },
      { text: "Algorithms", link: "/algorithms/", activeMatch: "/algorithms/" },
      { text: "API", link: "/api/", activeMatch: "/api/" },
      { text: "Playground", link: "/playground/", activeMatch: "/playground/" },
      { text: "Paper", link: "/guide/paper" },
    ],
    sidebar: {
      "/guide/": guide,
      "/algorithms/": algorithms,
      "/api/": api,
    },
    socialLinks: [
      { icon: "github", link: "https://github.com/jigonzalez930209/eis-infer" },
    ],
    search: { provider: "local" },
    outline: { level: [2, 3] },
    footer: {
      message: "Code dual-licensed under MIT or Apache-2.0.",
      copyright: "Corpus: doi:10.5281/zenodo.25241406",
    },
  },
});
