// Usage: node live-gif.mjs <in.svg> <frames-dir>  -> 12 frame SVGs with a looping flow pulse.
// For workflow (and other) diagrams that archify's --animate-flow leaves static.
// ARCHIFY_DIR overrides the archify install folder (default ~/.claude/skills/archify).
import fs from 'node:fs'; import os from 'node:os';
const archify = process.env.ARCHIFY_DIR || `${os.homedir()}/.claude/skills/archify`;
const { flowPulseMarkup } = await import(`${archify}/renderers/shared/svg-bake.mjs`);
const [input, dir] = process.argv.slice(2);
if (!input || !dir) throw new Error('usage: node live-gif.mjs <in.svg> <frames-dir>');
const svg = fs.readFileSync(input, 'utf8');
const body = svg.slice(svg.indexOf('>', svg.indexOf('<svg')) + 1, svg.lastIndexOf('</svg>'));
const paths = [...flowPulseMarkup(body, new Map()).matchAll(/<path d="([^"]*)"/g)].map((m) => m[1]);
if (!paths.length) throw new Error('no edges found');
const FRAMES = 12, PERIOD = 20;
fs.mkdirSync(dir, { recursive: true });
for (let i = 0; i < FRAMES; i++) {
  const offset = PERIOD - (PERIOD * i) / FRAMES;
  const overlay = paths.map((d) => `<path d="${d}" fill="none" stroke="#fbbf24" stroke-width="2.6" stroke-linecap="round" stroke-dasharray="4 16" stroke-dashoffset="${offset}"/>`).join('');
  const end = svg.lastIndexOf('</svg>');
  fs.writeFileSync(`${dir}/f${String(i).padStart(2, '0')}.svg`, svg.slice(0, end) + overlay + svg.slice(end));
}
console.log(paths.length, 'edges');
