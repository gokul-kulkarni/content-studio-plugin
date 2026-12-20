# Usage: python3 code-img.py <n> <out.svg> [light|dark]  -> the n-th ``` block of substack.md as a code card SVG
import sys, re, html
n, out = int(sys.argv[1]), sys.argv[2]
theme = sys.argv[3] if len(sys.argv) > 3 else 'light'
BG, FG, DIM = ('#f1f5f9', '#0f172a', '#64748b') if theme == 'light' else ('#0f172a', '#e2e8f0', '#94a3b8')
blocks = re.findall(r'```[^\n]*\n(.*?)```', open('substack/substack.md').read(), re.S)
lines = blocks[n - 1].rstrip('\n').split('\n')
FS, CW, LH, PAD = 20, 12.04, 32, 36
w = int(max(len(l) for l in lines) * CW + 2 * PAD); h = int(len(lines) * LH + 2 * PAD - 8)
rows = []
for i, l in enumerate(lines):
    code, _, comment = l.partition('//')
    y = PAD + 22 + i * LH
    t = f'<tspan fill="{FG}">{html.escape(code)}</tspan>'
    if comment: t += f'<tspan fill="{DIM}">{html.escape("//" + comment)}</tspan>'
    rows.append(f'<text x="{PAD}" y="{y}" xml:space="preserve">{t}</text>')
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="Menlo,monospace" font-size="{FS}">'
       f'<rect x="0" y="0" width="{w}" height="{h}" fill="{BG}"/>' + ''.join(rows) + '</svg>')
open(out, 'w').write(svg)
