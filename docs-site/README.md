# EIS-Infer documentation site

VitePress + Tailwind. Three sections: **Guide** (installation, configuration,
outputs), **Algorithms** (every stage of the pipeline, with animated SVG
figures) and **API** (WebAssembly, Python, CLI and the Rust crates).

```bash
npm install
npm run wasm      # build the WebAssembly module for the playground (needs wasm-bindgen-cli 0.2.129)
npm run dev       # live preview
npm run build     # regenerate the references, then build .vitepress/dist
```

## Generated pages

Never edit these by hand; `npm run gen` rewrites them:

| page | generator | source |
| --- | --- | --- |
| `api/cli-reference.md` | `scripts/gen_cli.py` | `eis <command> --help` (`EIS_BIN`, else `target/release/eis`) |
| `api/rust/eis-*.md` | `scripts/gen_rust_api.py` | the `pub use` items of each crate's `lib.rs` |
| `public/icons/*.svg`, `logo.svg`, `favicon.svg` | `scripts/gen-icons.mjs` | `.vitepress/theme/icons.mjs` |

## Layout

| path | content |
| --- | --- |
| `.vitepress/config.mts` | navigation, sidebar, search, Tailwind plugin |
| `.vitepress/theme/components/anim/` | one animated SVG per algorithm (`<AnimFrame>` pauses them off-screen and offers a replay) |
| `.vitepress/theme/components/WasmPlayground.vue` | the live WebAssembly playground (module in `public/wasm/`, fit in a worker) |
| `.vitepress/theme/icons.mjs` | the icon set, single source for the inline icons and the files |
