// Writes every icon of `.vitepress/theme/icons.mjs` to `public/icons/` and
// derives the logo and favicon from the brand mark, so the files never drift
// from the inline components.
import { mkdirSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { icons, iconSvg } from "../.vitepress/theme/icons.mjs";

const root = join(dirname(fileURLToPath(import.meta.url)), "..", "public");
mkdirSync(join(root, "icons"), { recursive: true });

for (const name of Object.keys(icons)) {
  writeFileSync(
    join(root, "icons", `${name}.svg`),
    // Used as <img> (the home page features), where currentColor is black:
    // the brand teal reads on both the light and the dark theme.
    iconSvg(name, { color: "#14b8a6" }),
  );
}

// Brand colours: teal-to-indigo, readable on light and dark backgrounds.
const gradient =
  '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">' +
  '<stop offset="0" stop-color="#14b8a6"/><stop offset="1" stop-color="#6366f1"/></linearGradient></defs>';

const mark = icons.logo.replaceAll("currentColor", "#fff");
writeFileSync(
  join(root, "favicon.svg"),
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">${gradient}` +
    `<rect width="32" height="32" rx="8" fill="url(#g)"/>` +
    `<g transform="translate(4 4)" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${mark}</g></svg>\n`,
);
// Application icon of the release packages (AppImage, .deb, .rpm): the same
// tile as the favicon, drawn on a 256 grid so the rasterised sizes stay crisp.
const appIcon = join(root, "..", "..", "packaging", "icons", "eis-infer.svg");
mkdirSync(dirname(appIcon), { recursive: true });
writeFileSync(
  appIcon,
  `<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 32 32">${gradient}` +
    `<rect width="32" height="32" rx="7" fill="url(#g)"/>` +
    `<g transform="translate(4 4)" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${mark}</g></svg>\n`,
);
writeFileSync(
  join(root, "logo.svg"),
  `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="url(#g)" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">${gradient}` +
    icons.logo.replaceAll("currentColor", "#6366f1") +
    "</svg>\n",
);
console.log(
  `wrote ${Object.keys(icons).length} icons, logo.svg and favicon.svg`,
);
