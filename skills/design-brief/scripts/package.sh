#!/usr/bin/env bash
# Copies the images each platform folder uses from light-assets/ and dark-assets/ (the masters).
# Run after regenerating any image.
set -euo pipefail
# Run from the draft folder. Edit the file lists below for the article at hand.
copy() { # copy <folder> <theme> <files...>
  local dir=$1 theme=$2; shift 2
  mkdir -p "$dir/$theme-assets"
  for f in "$@"; do cp "$theme-assets/$f" "$dir/$theme-assets/$f"; done
}
ARTICLE="0-hero.gif 0-hero.png 1-two-pipelines.gif 1-two-pipelines.png 2-who-does-what.gif 2-who-does-what.png 3-zlib.gif 3-zlib.png"
for t in light dark; do
  copy substack $t $ARTICLE
  copy medium $t $ARTICLE
  copy linkedin $t 1-two-pipelines.gif 2-who-does-what.gif
  copy x $t x-cover.png code-1.png code-2.png 1-two-pipelines.gif 2-who-does-what.gif 3-zlib.gif 1-two-pipelines.png 2-who-does-what.png 3-zlib.png
done
echo packaged
