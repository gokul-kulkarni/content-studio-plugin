# Rendering diagrams with archify

This is the shared procedure every content-studio skill follows when a visual is **diagram-shaped**. Diagram-shaped means a progression, a process, a system, an interaction, a data flow, a set of states or a hierarchy. In those cases the skill renders the diagram with [archify](https://github.com/tt-a1i/archify) rather than only describing it. The hero image and purely decorative art stay with the design tool (Claude Design).

archify is **optional**. When it isn't installed, everything below falls back to the text-only brief in `design-brief`.

## 1. Detect

archify is available if either of these exists:

- `~/.claude/skills/archify/SKILL.md` (global install)
- `.claude/skills/archify/SKILL.md` (project install)

Call that folder `<archify>`. Its CLI is `node <archify>/bin/archify.mjs`. It also needs Node and Chrome/Chromium.

**If archify is not installed:**
1. Say so in one line.
2. Offer the install command. Run it only if the person says yes:
   ```bash
   npx -y skills@latest add https://archify.si --skill archify --agent claude-code --global --copy --yes
   ```
3. Otherwise continue with the text brief. Write the diagram rows as descriptions, exactly as before. Never block the pipeline on archify.

## 2. Let archify's own skill drive the authoring

Load the archify skill, read `<archify>/SKILL.md`, and follow its authoring steps (type router, schema, example, `finalize`, repair loop). **Do not copy or guess its JSON schemas.** They live in `<archify>/schemas/`, and archify's skill tells you which ones to read.

While archify is being used inside content-studio:

- **Native diagrams only.** Don't produce archify "explainer" pages, story videos or Code Analysis unless the person asks for one. Don't edit the person's global rules file to change archify's explainer mode.
- **Run each command once.** If `finalize` returns an `update` notice, mention it once at the end and never install updates on your own.
- **Keep `meta.evidence: "illustrative"`** for concept diagrams (most content). Use repository evidence (`--repo-root`) only when the diagram depicts a real codebase.

## 3. Pick the diagram type from the beat

| The beat is… | archify type |
|---|---|
| A history, progression or "every leap…" arc | `timeline` |
| A process, steps or a decision flow | `workflow` |
| A system, its components and how they connect | `architecture` |
| A request or interaction between actors over time | `sequence` |
| Data moving through stages | `dataflow` |
| States and the transitions between them | `lifecycle` |
| A taxonomy, hierarchy or "kinds of X" | `tree` |
| Tables and relationships | `erd` |
| Types and inheritance | `class` |
| Latency or timing breakdown | `waterfall` |
| A before/after contrast | two diagrams of the **same** type with the same layout. For architecture, use `archify compare architecture base.json head.json` |
| Not diagram-shaped (mood, metaphor, hero art) | leave it to the design tool |

**The mental-model diagram** (the screenshot-worthy one `design-brief` always asks for) is almost always one of `workflow`, `architecture`, `lifecycle` or `timeline`. Pick the one whose shape *is* the thesis.

## 4. Keep it on-message

- **Same running example.** Node labels, event titles and actors use the exact running example and terms from the locked master content, so the diagram and the prose match word for word.
- **Short labels.** They must survive at feed and email size. Put the explanation in the caption, not the boxes.
- **Tone.** archify colours by semantic `kind` (for example a timeline `alert` is red). For a positive or evolutionary framing, avoid alert/error/failure kinds and use neutral or "change"/"recovery"-style kinds, so nothing reads as a warning. This mirrors design-brief's "no warning aesthetics" rule.
- **Only words the article explains.** Every label must be a term the article text itself defines or uses in its running example. No internal jargon ("backend", "front end", "orchestrator") unless the text explains it. Before rendering, list the labels and check each against the article; reword any a first-time reader would have to look up.
- **One idea per diagram.** If a diagram needs a legend paragraph to make sense, split it or simplify it.
- **Portrait slides.** For a LinkedIn 4:5 slide, author a top-down layout (a vertical workflow, a tree or a narrow lifecycle). A wide left-to-right diagram leaves most of a portrait frame empty.

## 5. File layout

Everything sits next to the content files, numbered by section to match the existing `light-assets/` / `dark-assets/` naming:

```
diagrams/<n>-<slug>/candidate.json        ← the archify IR (source of truth; refine edits this)
diagrams/<n>-<slug>/<n>-<slug>.html       ← interactive standalone diagram (finalize output)
diagrams/<n>-<slug>/<n>-<slug>-light.svg  ← static exports
diagrams/<n>-<slug>/<n>-<slug>-dark.svg
light-assets/<n>-<slug>.{gif,png}         ← upload-ready (light), cropped to content
dark-assets/<n>-<slug>.{gif,png}          ← upload-ready (dark), same crop box
```

Set `meta.output` in the candidate to `diagrams/<n>-<slug>/<n>-<slug>.html`. The explore preview uses `<n>` = `preview`.

## 6. Commands

Run these from the content folder. Use `<db>` for this skill's folder (the `design-brief` skill directory that contains this file).

```bash
ARCHIFY="node <archify>/bin/archify.mjs"
D=diagrams/<n>-<slug>

# 1) Validate + render + browser-check (fix failures via archify's repair loop)
$ARCHIFY finalize <type> $D/candidate.json $D/<n>-<slug>.html --quality showcase --json

# 2) Static SVGs, light + dark, straight from the candidate
$ARCHIFY export-svg <type> $D/candidate.json $D/<n>-<slug> --theme both --json

# 3) PNGs, GIFs: crop to content, light and dark together (see "Crop to content")
bash <db>/scripts/make-assets.sh <n>-<slug> diagram
```

## Crop to content (no fixed frame)

Images are **cropped to their content**. The old fixed 1600×900 section frame left big empty bands above and below a wide diagram, so don't use it for Substack, Medium or X images. `svg-to-png.sh` still has the `section`, `slide` and `square` frames; keep them only for the LinkedIn 4:5 or 1:1 GIF and carousel slides, where the platform dictates the shape.

- **Render the full image first, then crop.** Never trim a file that is already cropped: it re-trims against the wrong edges.
- **Crop light and dark to the same box:** the union of both themes' content boxes, so the two sets line up and swap cleanly.
- **Keep a small margin:** about 20 px at 1x (40 at the 2x render), a bit more on the hero (60 at 2x).
- **How `scripts/trim.sh` finds the box:** `ffmpeg cropdetect` with `skip=0` (single images, so every frame is analysed), and light backgrounds are negated first so the background reads as black.

`scripts/make-assets.sh <name> <hero|diagram>` does all of it from the draft folder: renders both themes at 2x uncropped, takes the union box, writes `light-assets/<name>.png` and `dark-assets/<name>.png`, and builds both looping GIFs cropped to the same box. It needs `ffmpeg`, Node and Chrome.

### Animated diagrams: every article image ships as a GIF

Substack and Medium accept GIFs inline, so **every article image ships as a looping GIF, with a PNG of the same name as fallback**, and the paste files point at the GIFs. Make them with `make-assets.sh` (above); this is what it does:

- 12 frames at 12 fps, looping, 128-colour palette, no dither. Keep each GIF small: the Rattle set came out at 44–84 KB. If one is much bigger, crop tighter or cut colours.
- **Diagrams:** `scripts/live-gif.mjs` draws a yellow dashed flow along the diagram's arrows (`export-svg --animate-flow` only animates `sequence` and `dataflow`; a `workflow` comes out static).
- **A hand-made hero:** a flowing dashed outline on the key box, as in `scripts/hero-gif.mjs`. That script is an example with the box's coordinates hard-coded; copy it and change the rectangle to the box your hero highlights.
- **Code blocks** that must be images (X Articles) come from `scripts/code-img.py`, which renders a fenced block of `substack.md` as a code-card SVG.

**Show, don't describe.** Whenever you make an animation or an image, attach the file in your reply so the owner sees it. A LinkedIn GIF animates the article's **own main flow** (for the Rattle essay: the Java and Rattle pipelines side by side), not a generic diagram.

To build a GIF by hand for one diagram:

```bash
node <db>/scripts/live-gif.mjs $D/<n>-<slug>-light.svg $D/frames
for f in $D/frames/*.svg; do bash <db>/scripts/svg-to-png.sh "$f" "${f%.svg}.png"; done
ffmpeg -y -framerate 12 -i $D/frames/f%02d.png \
  -vf "split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=none" \
  -loop 0 light-assets/<n>-<slug>.gif
```

Crop the frames to the same box as the PNG (`crop=` before `split`), as `make-assets.sh` does. Repeat with the dark SVG into `dark-assets/`. LinkedIn takes a GIF uploaded as an image and it is the default LinkedIn post (see **write-linkedin**); LinkedIn PDF slides stay PNG.

For the LinkedIn GIF, rasterise the frames with the `square` frame (1:1) and scale to 1200×1200, or use the `slide` frame (4:5) and scale to 1080×1350:

```bash
for f in $D/frames/*.svg; do bash <db>/scripts/svg-to-png.sh "$f" "${f%.svg}.png" square; done
ffmpeg -y -framerate 12 -i $D/frames/f%02d.png \
  -vf "scale=1200:1200:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse" \
  -loop 0 light-assets/<n>-<slug>-linkedin.gif
```

LinkedIn's limits are 100 MB, 36 megapixels and, for a GIF, 500 frames or 36,152,320 pixels ([source](https://www.linkedin.com/help/linkedin/answer/a564109)). Twelve frames at 1200×1200 is about 17 million pixels. Check with `ls -l` and `ffprobe -count_frames`.

A non-zero exit from any command is a failure. Follow archify's repair guidance, re-run, and never report a diagram as done without a passing `finalize`.

## 7. Report back

For each rendered diagram, list:

- the section it belongs to
- the type
- the light and dark PNG paths
- the interactive HTML path
- a one-line caption (the takeaway)

The `design-brief` table and the `write-*` skills reference these paths, not descriptions.
