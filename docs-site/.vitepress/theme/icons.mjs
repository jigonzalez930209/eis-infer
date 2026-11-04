// Single source of the documentation icon set: 24 x 24, 1.75 stroke,
// `currentColor`. `scripts/gen-icons.mjs` writes each one to
// `public/icons/<name>.svg`; `components/Icon.vue` renders them inline.

export const icons = {
  // Nyquist arc with measured points: the brand mark.
  logo: '<path d="M3 17h18"/><path d="M4.5 17a7.5 7.5 0 0 1 15 0"/><circle cx="6" cy="12.2" r="1.1" fill="currentColor"/><circle cx="9.2" cy="9.9" r="1.1" fill="currentColor"/><circle cx="13" cy="9.6" r="1.1" fill="currentColor"/><circle cx="16.4" cy="11.4" r="1.1" fill="currentColor"/><path d="M12 17v3"/>',
  pipeline:
    '<rect x="2.5" y="9" width="5" height="6" rx="1.2"/><rect x="9.5" y="9" width="5" height="6" rx="1.2"/><rect x="16.5" y="9" width="5" height="6" rx="1.2"/><path d="M7.5 12h2M14.5 12h2"/>',
  circuit:
    '<path d="M2 12h3"/><path d="M5 12l1.2-2.5 1.6 5 1.6-5 1.6 5 1.2-2.5"/><path d="M12.2 12H14"/><path d="M14 7v10"/><path d="M14 7h2.5M14 17h2.5"/><path d="M16.5 5.5v3M18 5.5v3"/><path d="M18 7h2.5v5M18 17h2.5v-5"/><path d="M16.5 15.5v3M18 15.5v3"/><path d="M20.5 12H22"/>',
  spectrum:
    '<path d="M3 3v18h18"/><path d="M6 16c2-6 4-9 6-9s3 4 5 4 2.5-2 3-3"/><circle cx="8" cy="11.6" r=".9" fill="currentColor"/><circle cx="12" cy="7" r=".9" fill="currentColor"/><circle cx="17" cy="11" r=".9" fill="currentColor"/>',
  shield:
    '<path d="M12 2.8 4.5 5.5v6c0 4.6 3.1 8.2 7.5 9.7 4.4-1.5 7.5-5.1 7.5-9.7v-6z"/><path d="m8.8 12 2.2 2.2 4.4-4.6"/>',
  kk: '<path d="M2.5 12a4.75 4.75 0 0 1 9.5 0"/><path d="M12 12a4.75 4.75 0 0 0 9.5 0"/><path d="M2 12h20" stroke-dasharray="1.5 2"/>',
  drt: '<path d="M3 20h18"/><path d="M3 20c2 0 2.5-9 4-9s2 9 3.5 9 2-14 4-14 2.5 14 4 14"/>',
  library:
    '<path d="M4 4h4v16H4z"/><path d="M8 4h4v16H8z"/><path d="m13.5 5.2 3.8-1 4 15.5-3.8 1z"/>',
  dice: '<rect x="3.5" y="3.5" width="17" height="17" rx="3.5"/><circle cx="8.5" cy="8.5" r="1.2" fill="currentColor"/><circle cx="15.5" cy="15.5" r="1.2" fill="currentColor"/><circle cx="15.5" cy="8.5" r="1.2" fill="currentColor"/><circle cx="8.5" cy="15.5" r="1.2" fill="currentColor"/><circle cx="12" cy="12" r="1.2" fill="currentColor"/>',
  descent:
    '<ellipse cx="12" cy="12" rx="9.5" ry="6.5"/><ellipse cx="12" cy="12" rx="5.5" ry="3.5"/><circle cx="12" cy="12" r="1" fill="currentColor"/><path d="M3.6 4.5 7 8.4l2.4-.2 2.6 3.8"/>',
  graph:
    '<circle cx="12" cy="5" r="2.2"/><circle cx="5" cy="17" r="2.2"/><circle cx="19" cy="17" r="2.2"/><circle cx="12" cy="13" r="2.2"/><path d="M12 7.2v3.6M10.3 14.3l-3.5 1.6M13.7 14.3l3.5 1.6"/>',
  nest: '<rect x="3" y="3" width="18" height="18" rx="2.5"/><rect x="7" y="7" width="10" height="10" rx="2"/><rect x="10.5" y="10.5" width="3" height="3" rx=".8"/>',
  rank: '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/><path d="M19 6h3M19 9h2"/>',
  certificate:
    '<rect x="3" y="3.5" width="18" height="13" rx="2"/><path d="M7 8h10M7 11.5h6"/><circle cx="16.5" cy="17.5" r="2.5"/><path d="m15.2 19.6-.7 2.9 2-1 2 1-.7-2.9"/>',
  target:
    '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.3" fill="currentColor"/><path d="M12 1.5v3M12 19.5v3M1.5 12h3M19.5 12h3"/>',
  envelope:
    '<path d="M2.5 18C6 18 7 6 12 6s6 12 9.5 12"/><path d="M2.5 15C6 15 7.5 9 12 9s6 6 9.5 6" stroke-dasharray="1.6 2"/><path d="M2.5 21C6 21 6.5 3 12 3s6 18 9.5 18" stroke-opacity=".45"/>',
  decision:
    '<path d="M12 2.5 21.5 12 12 21.5 2.5 12z"/><path d="M9.6 9.4a2.5 2.5 0 1 1 3.4 3.1c-.7.3-1 .9-1 1.5v.4"/><circle cx="12" cy="17" r=".8" fill="currentColor"/>',
  seeds:
    '<path d="M12 21v-8"/><path d="M12 13c0-4 2.5-6.5 7-6.5 0 4.2-2.6 6.5-7 6.5z"/><path d="M12 15.5c0-3.4-2.2-5.5-6-5.5 0 3.6 2.2 5.5 6 5.5z"/><path d="M8 21h8"/>',
  split:
    '<circle cx="6" cy="6" r="2.6"/><circle cx="6" cy="18" r="2.6"/><path d="M8.2 7.5 20 17M8.2 16.5 20 7"/>',
  python:
    '<path d="M11.8 2.5c-4.6 0-4.3 2-4.3 2V7h4.5v.8H5.6S2.5 7.4 2.5 12s2.7 4.4 2.7 4.4h1.6v-2.2s-.1-2.7 2.6-2.7h4.5s2.5 0 2.5-2.4V5s.4-2.5-4.6-2.5z"/><path d="M12.2 21.5c4.6 0 4.3-2 4.3-2V17H12v-.8h6.4s3.1.4 3.1-4.2-2.7-4.4-2.7-4.4h-1.6v2.2s.1 2.7-2.6 2.7H10.1s-2.5 0-2.5 2.4V19s-.4 2.5 4.6 2.5z"/><circle cx="9.4" cy="4.6" r=".7" fill="currentColor"/><circle cx="14.6" cy="19.4" r=".7" fill="currentColor"/>',
  wasm: '<path d="M8.5 3H3v18h18V3h-5.5a3.5 3.5 0 0 1-7 0z"/><path d="m5.5 11 1 5.5 1.5-4.3 1.5 4.3 1-5.5"/><path d="m12.7 16.5 1.7-5.5h.7l1.7 5.5M13.3 14.6h2.8"/>',
  terminal:
    '<rect x="2.5" y="4" width="19" height="16" rx="2.5"/><path d="m6.5 9.5 3 2.5-3 2.5M11.5 15h6"/>',
  rust: '<circle cx="12" cy="12" r="6.5"/><circle cx="12" cy="12" r="2"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1"/>',
  download:
    '<path d="M12 3v12"/><path d="m7 10 5 5 5-5"/><path d="M4 17v2.5A1.5 1.5 0 0 0 5.5 21h13a1.5 1.5 0 0 0 1.5-1.5V17"/>',
  settings:
    '<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2.2"/><circle cx="10" cy="17" r="2.2"/>',
  file: '<path d="M14 2.5H6.5a2 2 0 0 0-2 2v15a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V8z"/><path d="M14 2.5V8h5.5"/><path d="M8 13h8M8 17h5"/>',
  report:
    '<rect x="4" y="2.5" width="16" height="19" rx="2"/><path d="M8 17v-3M12 17v-6M16 17v-4.5"/><path d="M8 7h8"/>',
  repro:
    '<path d="M20 11a8 8 0 0 0-14.3-4.8L4 8"/><path d="M4 3.5V8h4.5"/><path d="M4 13a8 8 0 0 0 14.3 4.8L20 16"/><path d="M20 20.5V16h-4.5"/>',
  alert:
    '<path d="M10.3 3.9 2.3 18a2 2 0 0 0 1.7 3h16a2 2 0 0 0 1.7-3l-8-14.1a2 2 0 0 0-3.4 0z"/><path d="M12 9v4.5"/><circle cx="12" cy="17" r=".9" fill="currentColor"/>',
  book: '<path d="M3 4.5h6a3 3 0 0 1 3 3v13a2.3 2.3 0 0 0-2.3-2.3H3z"/><path d="M21 4.5h-6a3 3 0 0 0-3 3v13a2.3 2.3 0 0 1 2.3-2.3H21z"/>',
  braces:
    '<path d="M8 3H7a2 2 0 0 0-2 2v4a2 2 0 0 1-2 2v2a2 2 0 0 1 2 2v4a2 2 0 0 0 2 2h1"/><path d="M16 3h1a2 2 0 0 1 2 2v4a2 2 0 0 0 2 2v2a2 2 0 0 0-2 2v4a2 2 0 0 1-2 2h-1"/>',
  flow: '<rect x="8.5" y="2.5" width="7" height="5" rx="1.2"/><rect x="2.5" y="16.5" width="7" height="5" rx="1.2"/><rect x="14.5" y="16.5" width="7" height="5" rx="1.2"/><path d="M12 7.5V12M6 16.5V12h12v4.5"/>',
  layers:
    '<path d="m12 3 9 4.8-9 4.8-9-4.8z"/><path d="m3 12 9 4.8 9-4.8"/><path d="m3 16.2 9 4.8 9-4.8"/>',
  eye: '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
  scale:
    '<path d="M12 3v18M7 21h10"/><path d="M4 7h16"/><path d="m4 7-2.5 6a2.8 2.8 0 0 0 5 0z"/><path d="m20 7-2.5 6a2.8 2.8 0 0 0 5 0z"/>',
  json: '<path d="M8 3H7a2 2 0 0 0-2 2v4a2 2 0 0 1-2 2v2a2 2 0 0 1 2 2v4a2 2 0 0 0 2 2h1"/><path d="M16 3h1a2 2 0 0 1 2 2v4a2 2 0 0 0 2 2v2a2 2 0 0 0-2 2v4a2 2 0 0 1-2 2h-1"/><circle cx="9" cy="12" r=".9" fill="currentColor"/><circle cx="12" cy="12" r=".9" fill="currentColor"/><circle cx="15" cy="12" r=".9" fill="currentColor"/>',
};

/** One icon as a standalone SVG document (used for the generated files). */
export function iconSvg(
  name,
  { size = 24, color = "currentColor", stroke = 1.75 } = {},
) {
  const body = icons[name];
  if (!body) throw new Error(`unknown icon '${name}'`);
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="0 0 24 24" fill="none" stroke="${color}" stroke-width="${stroke}" stroke-linecap="round" stroke-linejoin="round">${body}</svg>\n`;
}
