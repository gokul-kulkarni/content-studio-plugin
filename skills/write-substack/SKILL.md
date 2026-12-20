---
name: write-substack
description: "Writing phase for Substack — draft a publish-ready long-form essay from the LOCKED master content, in Substack's native reading-and-email format. Use whenever someone wants to write a Substack post, essay, article, or newsletter, or turn a finalized idea into long-form prose. Substack rewards clarity and scannability, not visual tricks. Do not run until the content is locked and approved (see explore); to fix an existing rough draft, use refine."
---

# Write — Substack

Turn the **locked master content** for **$ARGUMENTS** into a long-form essay. Substack is a *reading-and-email* platform — most reads happen in the email client, and the enemy is the wall of text.

## Preconditions & change protocol (read first)

- **Content first.** Only render once the master content is locked and the person has approved it (Phase 1 / **explore**). If it isn't, stop and finalize the content first.
- **One spine, faithful rendering.** This is the same thesis as the LinkedIn carousel and Medium article, rendered as prose — it reinforces, never duplicates. Never paste carousel slides in as essay sections or images.
- **Same running example** as every other asset.
- **Change protocol.** If the person asks to change the substance after this exists, don't patch it here — update the master content (**explore**), re-approve, and regenerate all platform assets (**refine** runs the re-sync).
- **Match the person's voice** — preserve first-person reflection, distinctive phrasing, and their own metaphors.

Save the essay as `substack.md` in the draft folder.

**Also produce `substack-paste.html`.** Substack's editor can't take pasted Markdown, so convert it:

```bash
python3 <ws>/scripts/md2substack.py <draft-folder>
```

(`<ws>` is this skill's folder.) The page shows the title and subtitle separately (they go in Substack's own fields), has a **Copy article** button for the body, and puts a yellow marker naming the file to upload wherever an image goes. Hand over the HTML, not the Markdown. Ship **two** paste files: `substack-paste.html` (light images) and `substack-paste-dark.html` (dark). Substack accepts GIFs inline, so the markers and the Markdown point at each image's **GIF** (PNG of the same name is the fallback).

Put the files in `substack/` with its own `light-assets/` and `dark-assets/` (see **design-brief**). Title and subtitle: when the article is about a trending topic, follow the hot-topic title rule in **explore**.

## Structure

- **Title** (`#`) — the strongest framing of the thesis.
- **Subtitle** (`####`) — one line naming the specific, non-obvious shift the piece reveals (the curiosity gap).
- **Say what was tested.** Where the piece asserts how a tool behaves, state what you ran and what you didn't, in a sentence ("I tested the CLI command, not the agent's skill"), using the explore step's tested / not tested notes.
- **Short hook opening** — 1–2 tight paragraphs dropping the reader into a concrete moment, then a one-line pivot into the body ("Then we started climbing.").
- **Sectioned body with `##` headers** on every major beat — the single biggest fix for "people lose interest"; headers give the eye landing spots.
- **Bold lead-ins** for enumerated history or steps, so the section scans even when skimmed (e.g. **"Java — goodbye to the machine."**).
- **A blockquote** (`>`) around the single most quotable line — the core mental model — so it pops and is screenshot-able. Screenshot-ability is how essays get pulled back onto LinkedIn/X by other people.
- **Numbered list** for any explicit progression of steps.
- **A short, open-ended ender** — ideally a two-line kicker that hands the question back to the reader. If the person already wrote a strong ending, keep it.
- **At least one link out + a subscribe ask.** An essay with zero links is a dead funnel step — it can't send readers to the Medium deep-dive, the previous post in the series, or anywhere that compounds. Place one relevant inline link where it's genuinely useful (not a footer dump), and end with a one-line subscribe ask. *Rationale: real Substack data showed 0% click-through across every post that shipped without a link — the single biggest fixable outreach leak.*
- **Series continuity** — if part of a series, open by recalling where the previous piece left off and close by teasing the next (link the previous post — that's also a natural inline link).

## Fact-check before hand-over

Do this pass last, once the word count is final:

- **Check every claim against its linked source.** Open the link and find the sentence that supports it. Fix or cut anything the source doesn't say.
- **Check quotes for dropped qualifiers.** A quote that omits "given a correct trusted base", "in our tests" or "under these conditions" misstates the source. Quote the qualifier or paraphrase.
- **Check the word count** against the target set in explore. Count the body and fix the draft if it's outside the range; don't hand it over with a note.
- Report what was checked, including claims you couldn't verify.

## Notes

- Keep it scannable: a reader skimming only the title, subtitle, headers, and bold lead-ins should still get the whole arc.
- **Images are uploaded manually** into the Substack editor at each yellow marker in `substack-paste.html` — the Markdown references (e.g. `light-assets/2-...png`) are just pointers, and every one must exist before hand-over (**design-brief** ships them). Keep Substack light on images (email rendering + deliverability): a shared hero plus a few section diagrams, not one per paragraph. archify diagrams count against that budget.
- **Diagrams come from archify.** Where a section's beat is diagram-shaped (and always for the mental model), point at the archify render: `![<takeaway caption>](light-assets/<n>-<slug>.gif)` with a one-line italic caption under it. Use the **light** GIF in `substack-paste.html` (most Substack reading happens in light-mode email) and the dark one in `substack-paste-dark.html`. If the PNG doesn't exist yet, leave the pointer and note that **design-brief** renders it (procedure in its `archify.md`). Diagram labels must use the same running-example terms as the prose around them.
- The **SEO/meta description, topic categories, launch Note, and posting** all live in the distribute skill — point there once the essay is drafted.
- For the per-section image specs, use the **design-brief** skill once the content is locked.
- If the input is an existing rough or overlong draft rather than locked content, use the refine skill instead (restructure, keep ideas).
