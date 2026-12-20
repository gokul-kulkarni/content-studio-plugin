#!/usr/bin/env bash
# Usage: trim.sh <png> -> prints ffmpeg crop "w:h:x:y" of the content box plus MARGIN px (default 24) on each side. Run on the FULL render, never on an already-cropped file.
set -euo pipefail
in=$1 m=${MARGIN:-24}
read -r W H < <(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$in" | tr , ' ')
# Light backgrounds get negated so the background reads as black for cropdetect.
lum=$(ffmpeg -v error -i "$in" -vf "crop=4:4:0:0,scale=1:1,format=gray" -f rawvideo - | od -An -tu1 | tr -d ' ')
neg=""; [ "$lum" -gt 128 ] && neg="negate,"
c=$(ffmpeg -hide_banner -i "$in" -vf "${neg}cropdetect=limit=24:round=2:reset=0:skip=0" -f null - 2>&1 | grep -o 'crop=[0-9:]*' | tail -1 | cut -d= -f2)
IFS=: read -r w h x y <<<"$c"
x=$((x-m)); y=$((y-m)); w=$((w+2*m)); h=$((h+2*m))
[ $x -lt 0 ] && x=0; [ $y -lt 0 ] && y=0
[ $((x+w)) -gt $W ] && w=$((W-x)); [ $((y+h)) -gt $H ] && h=$((H-y))
echo "$w:$h:$x:$y"
