#!/usr/bin/env bash
# Usage (from the draft folder): make-assets.sh <name> <kind: hero|diagram>
# Margins are in 2x pixels: 40 (20px at 1x) for diagrams, 60 for the hero. Override with PAD=.
# Never pass a frame: images are cropped to content, not padded into a fixed canvas.
# Crops light-assets/<name>.png and dark-assets/<name>.png to their content (same box for both themes),
# then builds a looping GIF for each theme cropped to the same box.
set -euo pipefail
name=$1 kind=$2 frame=
sd=$(cd "$(dirname "$0")" && pwd)  # scripts folder; run from the draft folder
src() { if [ "$kind" = hero ]; then echo "diagrams/0-hero/0-hero-$1.svg"; else echo "diagrams/$name/$name-$1.svg"; fi; }
# Render both themes uncropped at 2x, then take the union of their content boxes.
full=$(mktemp -d)
for t in light dark; do SCALE=2 bash "$sd/svg-to-png.sh" "$(src $t)" "$full/$t.png" $frame >/dev/null; done
IFS=: read -r w1 h1 x1 y1 <<<"$(MARGIN=${PAD:-$([ "$kind" = hero ] && echo 60 || echo 40)} "$sd/trim.sh" $full/light.png)"
IFS=: read -r w2 h2 x2 y2 <<<"$(MARGIN=${PAD:-$([ "$kind" = hero ] && echo 60 || echo 40)} "$sd/trim.sh" $full/dark.png)"
x=$(( x1<x2?x1:x2 )); y=$(( y1<y2?y1:y2 ))
r=$(( x1+w1>x2+w2 ? x1+w1 : x2+w2 )); b=$(( y1+h1>y2+h2 ? y1+h1 : y2+h2 ))
x=$((x/2*2)); y=$((y/2*2)); w=$(((r-x)/2*2)); h=$(((b-y)/2*2))
for t in light dark; do
  tmp=$(mktemp -d)
  ffmpeg -v error -y -i "$full/$t.png" -vf "crop=$w:$h:$x:$y" "$t-assets/$name.png"
  # GIF: 12 frames at 1x, same box halved.
  if [ "$kind" = hero ]; then node "$sd/hero-gif.mjs" "$(src $t)" "$tmp"; else node "$sd/live-gif.mjs" "$(src $t)" "$tmp" >/dev/null; fi
  for f in "$tmp"/f*.svg; do SCALE=1 bash "$sd/svg-to-png.sh" "$f" "${f%.svg}.png" $frame >/dev/null; done
  ffmpeg -v error -y -framerate 12 -i "$tmp/f%02d.png" \
    -vf "crop=$((w/2)):$((h/2)):$((x/2)):$((y/2)),split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=none" \
    -loop 0 "$t-assets/$name.gif"
  rm -rf "$tmp"
done
rm -rf "$full"
echo "$name: png ${w}x${h}, gif $((w/2))x$((h/2))"
