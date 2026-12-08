# Usage: python3 md2substack.py <draft-folder>
# Converts a draft folder's substack.md into substack-paste.html: open it in a browser,
# press "Copy article", paste into the Substack editor. Title and subtitle are shown
# separately (they go in Substack's own fields); images show as upload markers.
import re, html, sys, os
if len(sys.argv) != 2: sys.exit('usage: python3 md2substack.py <draft-folder>')
folder = sys.argv[1]
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'<a href="\2">\1</a>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', s)
    return re.sub(r'(?<![\w*:])\*(?!\s)([^*]+?)\*(?![\w*])', r'<em>\1</em>', s)
out, lst, code, title, sub, images = [], None, None, '', '', []
def close():
    global lst
    if lst: out.append(f'</{lst}>'); lst = None
for line in open(os.path.join(folder, 'substack.md')):
    line = line.rstrip('\n')
    if line.startswith('```'):
        close()
        if code is None: code = []
        else: out.append('<pre><code>' + html.escape('\n'.join(code), quote=False) + '</code></pre>'); code = None
        continue
    if code is not None: code.append(line); continue
    m = re.match(r'(\d+\.|-) (.*)', line)
    if m:
        tag = 'ul' if m[1] == '-' else 'ol'
        if lst != tag: close(); out.append(f'<{tag}>'); lst = tag
        out.append(f'<li>{inline(m[2])}</li>'); continue
    close()
    if not line: continue
    if line == '---': out.append('<hr>'); continue
    img = re.match(r'!\[([^\]]*)\]\(([^)]+)\)', line)
    if img:
        images.append((img[2], img[1]))
        out.append(f'<p class="marker">[IMAGE {len(images)}: upload <b>{html.escape(img[2])}</b> here. Alt text: {html.escape(img[1])}]</p>')
    elif line.startswith('#### '): sub = line[5:]
    elif line.startswith('## '): out.append(f'<h2>{inline(line[3:])}</h2>')
    elif line.startswith('# '): title = line[2:]
    elif line.startswith('> '): out.append(f'<blockquote>{inline(line[2:])}</blockquote>')
    else: out.append(f'<p>{inline(line)}</p>')
close()
body = '\n'.join(out)
imgs = ''.join(f'<li><code>{html.escape(p)}</code></li>' for p, _ in images)
page = f'''<!doctype html><html><head><meta charset="utf-8"><title>{html.escape(title)} (Substack paste)</title>
<style>body{{font:17px/1.6 Georgia,serif;max-width:700px;margin:24px auto;padding:0 16px;color:#111}}
.box{{background:#f3f4f6;border-radius:8px;padding:12px 16px;font:15px/1.5 system-ui,sans-serif;margin-bottom:16px}}
.marker{{background:#fef3c7;padding:8px 12px;border-radius:6px;font:14px system-ui,sans-serif}}
pre{{background:#f3f4f6;padding:12px;overflow:auto}}code{{font-family:Menlo,monospace;font-size:.9em}}
button{{font:600 15px system-ui;padding:10px 16px;border-radius:8px;border:0;background:#111;color:#fff;cursor:pointer}}
blockquote{{border-left:4px solid #999;margin-left:0;padding-left:16px}}</style></head><body>
<div class="box"><b>1. Title</b> (Substack title field): {html.escape(title)}<br><b>2. Subtitle</b> (subtitle field): {html.escape(sub)}<br>
<b>3.</b> <button onclick="var r=document.createRange();r.selectNodeContents(document.getElementById('a'));var s=getSelection();s.removeAllRanges();s.addRange(r);document.execCommand('copy');this.textContent='Copied. Paste into the editor.'">Copy article</button>
then paste into the body. <b>4.</b> Upload the images where the yellow markers are, delete the markers:<ul>{imgs}</ul></div>
<div id="a">
{body}
</div></body></html>
'''
open(os.path.join(folder, 'substack-paste.html'), 'w').write(page)
print(folder, len(images), 'images')
