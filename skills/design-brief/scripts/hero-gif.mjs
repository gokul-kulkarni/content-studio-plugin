// Usage: node hero-gif.mjs <hero.svg> <frames-dir> -> 12 frame SVGs with a flowing dashed outline on the "checked by a machine" block
import fs from 'node:fs';
const [input, dir] = process.argv.slice(2);
const svg = fs.readFileSync(input, 'utf8');
const FRAMES = 12, PERIOD = 20;
fs.mkdirSync(dir, { recursive: true });
for (let i = 0; i < FRAMES; i++) {
  const off = PERIOD - (PERIOD * i) / FRAMES;
  const overlay = `<g transform="translate(610,150)"><rect x="12" y="212" width="506" height="104" rx="8" fill="none" stroke="#fbbf24" stroke-width="3" stroke-linecap="round" stroke-dasharray="4 16" stroke-dashoffset="${off}"/></g>`;
  const end = svg.lastIndexOf('</svg>');
  fs.writeFileSync(`${dir}/f${String(i).padStart(2, '0')}.svg`, svg.slice(0, end) + overlay + svg.slice(end));
}
