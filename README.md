# Content Studio

A Claude plugin that turns a raw technical idea into coordinated, publish-ready content for **LinkedIn, Substack, Medium, and X** — written once as a single locked piece, then faithfully rendered for each platform — and then **measures how it performed** so the next piece is better.

Built for technical writers who cross-post the same thesis everywhere and want the versions to stay in sync.

---

## The core principle: content first, platforms second

The whole plugin runs on one rule:

> **Finalize the content fully and get explicit approval before generating any platform post. If the content changes after posts exist, update the master content first, get re-approval, then regenerate every platform asset — never patch one platform in isolation.**

This keeps LinkedIn, Substack, and Medium telling the *same* story instead of drifting apart after edits.

## The pipeline

```
 1. explore      → surface assumptions, ask for clarification,
                   lock the thesis + the master content   ── approval gate ──┐
                                                                             │
 2. write-*      → render the locked content per platform:                   │
                   write-linkedin · write-substack · write-medium · write-x           │
                                                                             │
 3. design-brief → one design hand-off artifact for Claude Design:           │
                   per-section images (Substack/Medium) + GIF (LinkedIn)
                                                                             │
 4. distribute   → timing, tags, SEO, launch Note, canonical cross-posting   │
                                                                             │
 5. *-stats +    → pull Substack/Medium/LinkedIn stats, then run a           │
    analyze        content-quality + outreach audit ──── loop back ──────────┤
                   (what to fix, what to write next)                         │
                                                                             │
   refine        → restructure / fix any asset AND re-sync all platforms ────┘
                   (also the loop-back path when content changes)
```

**Phase 1 is a gate.** Nothing in Phases 2–4 starts until the person says the content is good.

**Phase 5 closes the loop.** After publishing, `analyze` reads the real numbers and feeds concrete fixes back into `explore` (framing/topics), the `write-*` skills (hooks/formats), and `distribute` (timing/cross-posting) — so measurement drives the next piece.

**Change protocol (the loop-back arrow):** a content change at any later point sends you back to Phase 1 — update the master, re-approve, then regenerate *all* platform assets so they stay coordinated.

## Skills

| Skill | Phase | Does |
|---|---|---|
| `explore` | 1 | States assumptions up front, asks clarifying questions, runs an accuracy + framing pass, and locks the thesis spine and master content. The approval gate lives here. Optionally previews the core mental model as an archify diagram. |
| `write-linkedin` | 2 | Looping animated **GIF** of the key diagram (uploaded as an image) + caption, first comment, reshare message and LinkedIn-groups message, from the locked content. The PDF carousel is an optional alternative. |
| `write-substack` | 2 | Long-form essay in Markdown, native to Substack's reading/email format, plus a `substack-paste.html` with a Copy button and image-upload markers (Substack can't take pasted Markdown). |
| `write-medium` | 2 | Medium article as clean semantic **HTML** (Medium doesn't render pasted Markdown). |
| `write-x` | 2 | X **thread** (5–7 posts under 280 characters, GIFs on the hook and mid-thread, link in the last post), a single-post alternative, an **X Article** as paste-ready HTML from the Medium version (Premium), the post that shares it, and ready-to-paste image captions. Worked example included. |
| `refine` | 2–4 | Restructures rough drafts, clears confusions, and runs the cross-asset consistency + change-protocol re-sync, including re-rendering stale archify diagrams. |
| `design-brief` | 3 | Produces a single **Claude Design hand-off artifact**: concise title + description per section (Substack/Medium images) and a slide-by-slide **PDF** brief when a LinkedIn carousel is wanted. With [archify](https://github.com/tt-a1i/archify) installed, it **renders** every diagram-shaped visual (mental model, flows, timelines, systems) as light/dark PNGs + interactive HTML. |
| `distribute` | 4 | Posting timing, weekly cadence (Lara Acosta's 60-day blueprint), reshare and groups timing, hashtags/tags, SEO description, Substack launch Note, Medium Boost/publications, canonical cross-posting, link hygiene. |
| `substack-stats` | 5 | Subscribers (free+paid), open rate, growth, and per-post views/opens/clicks/reactions/comments. Parses the Substack export ZIP / Stats export (+ optional public fetch). |
| `medium-stats` | 5 | Per-post views, reads, read-ratio, and claps. Parses the GraphQL stats response / Stats export (+ public RSS inventory). |
| `linkedin-stats` | 5 | Per-post impressions/reactions/comments, follower growth, and audience demographics. Parses the native Analytics XLSX export. |
| `analyze` | 5 | The audit: what content wins & why, where reach leaks, the cross-platform funnel, and a prioritized action list mapped back to the skills above + "what to write next." |

## Install

**Quickest path:**

```bash
npx content-studio-plugin
# or
bunx content-studio-plugin
```

This copies the plugin into `~/.claude/skills/content-studio/`. Claude Code auto-loads anything
placed there as `content-studio@skills-dir` on your next session — no marketplace registration
or git clone required. Re-run the same command any time to upgrade to the latest published
version (it's safe to run repeatedly).

**Manual / marketplace install (alternative):**

Copy this folder into your Claude plugins directory yourself, or register it as a marketplace:

```bash
claude plugin marketplace add gokul-kulkarni/content-studio-plugin
claude plugin install content-studio@content-studio-plugin
```

The plugin is defined by `.claude-plugin/plugin.json`; each skill lives under `skills/<name>/SKILL.md`.

Everything works out of the box — it's a pure-markdown plugin, no server or dependencies to install.

### Optional: real diagrams with archify

Install [archify](https://github.com/tt-a1i/archify) (needs Node + Chrome) and the content skills will **render** diagrams instead of only describing them:

```bash
npx -y skills@latest add https://archify.si --skill archify --agent claude-code --global --copy --yes
```

- `explore` previews the core mental model as a diagram during the approval gate.
- `design-brief` renders every diagram-shaped section and slide.
- `write-*` reference the rendered PNGs.
- `refine` re-renders them when the content changes.

Without archify, nothing breaks: the skills fall back to the text design brief. The shared procedure is in `skills/design-brief/archify.md`. The content skills (Phases 1–4) turn ideas into posts; the **analytics** skills (Phase 5) parse the analytics **exports you download** from each platform (no cookies, no scraping).

## Design hand-off (Phase 3)

`design-brief` outputs one artifact you paste straight into **Claude Design**:

- **Substack & Medium** → a concise **title + description for every section** (one inline image per section, plus a shared 1.91:1 hero). Generated as light + dark variants.
- **LinkedIn** → a looping **GIF** of the key diagram by default (uploaded as an image), or a **slide-by-slide PDF carousel brief** on request.
- A **shared visual identity** block (background, single accent, card style, mono labels, byline, aspect ratios) stated once so every image matches.
- **Diagrams rendered by archify** (when installed). The mental model and any flow, timeline, system or state beat are rendered to `light-assets/` / `dark-assets/` PNGs (16:9 for articles, 4:5 for carousel slides), with the editable source in `diagrams/<n>-<slug>/candidate.json`. The design tool only makes the hero and decorative art.

## Analytics (Phase 5)

Once you're publishing, the `*-stats` skills parse the numbers and `analyze` turns them into decisions. **You download the export; the skills read it** — no platform hands an individual their stats through an API, so the reliable path is the native export each platform already gives you:

- **Substack** — the full **Export ZIP** (Settings → Export) is richest: `posts.csv`, `email_list.csv` (subscriber growth), and per-post `delivers`/`opens` CSVs (true unique opens). The Dashboard **Stats** export adds web views; the public `/api/v1/posts` endpoint gives reactions/comments with no auth.
- **Medium** — the **`postsAggregateTimeseriesStats` GraphQL** response from the Stats page (views/reads/read-ratio + follower gains), or the "Medium Enhanced Stats" CSV for per-article numbers; RSS gives the public inventory + tags.
- **LinkedIn** — the **native Analytics → Export (XLSX)**: five sheets covering impressions/reach, daily engagement, top posts, follower growth, and audience demographics (your ICP).

Drop any of these in and the matching `*-stats` skill normalizes it into the shared record shape `analyze` reads. Handy caveats the skills already account for: Substack open rates are inflated by Gmail's image proxy (use the export's unique opens), and LinkedIn's highest-*reach* post is often off-target — rank by engagement rate.

**Privacy:** all stats stay local — nothing is sent anywhere. There are no cookies or credentials to manage; you export the files yourself and hand them over.

## Design principles baked in (learnings)

- **Trending-topic titles** keep the strong title, prefix the name, and name the company in the subtitle.
- **Images are cropped to content**, light and dark to the same box, shipped as looping GIFs with PNG fallbacks. Dark by default for X, Medium and LinkedIn; Substack gets light and dark paste files.
- **One folder per platform** (`substack/`, `medium/`, `linkedin/`, `x/`), each with `light-assets/` and `dark-assets/`; masters stay at the top and `package.sh` copies them in.
- **Show, don't describe:** attach every GIF or image you make.
- **Hashtags on every platform, every time.**

- **One spine, faithfully rendered.** Every platform carries the identical thesis; assets reinforce, never duplicate.
- **Lock framing before writing**, and lock the *content* before generating platform posts.
- **Medium needs HTML**, not Markdown — pasted `##`/`**` show up literally.
- **One concrete running example**, kept identical across every code snippet and every platform.
- **Series continuity:** if the piece is part of a series, open by referencing the previous post and end by teasing the next.
- **Consistent visual identity** across all images (shared background, accent, mono labels, byline), shipped as light + dark sets.
- **Platform image mechanics differ:** Substack images are uploaded manually at each section; Medium images carry over when you copy-paste the rendered HTML; LinkedIn ships a looping GIF (or a PDF carousel).
- **Balance the content mix.** Topic proposals are labelled Educate / Storytell / Sell and balanced over the week; short LinkedIn-only posts fill the gap between articles.
- **Write captions for phones:** the 10-3-1 rule (≤10 words a line, triplets, one quotable closing line), a hook that works alone before "...more", and a comment-keyword or question CTA.
- **The profile is the landing page:** headline, banner and Featured section convert the reach.
- **Animated GIF beats the PDF carousel:** a GIF animates in the feed without being video; carousels got little traction.
- **Fact-check before hand-over:** every claim against its source, no dropped qualifiers, word count inside the target.
- **Diagram labels use only words the article explains.**
- **Reach is won in distribution** (timing, cross-posting, canonical URLs), not in hashtags.
- **Measure, then decide.** Reach and quality are validated by the numbers, not assumed — normalize by reach (engagement rate, read-ratio) so small-audience wins stay visible, and route every finding back to the skill that fixes it.

## License

MIT — see `LICENSE`.
