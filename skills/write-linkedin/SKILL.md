---
name: write-linkedin
description: "Writing phase for LinkedIn — draft a publish-ready carousel (slide-by-slide) and the caption that goes above it, from the LOCKED master content. Use whenever someone wants to write a LinkedIn post or carousel, a document/PDF post, or turn a finalized idea into LinkedIn content. LinkedIn is the visual, algorithm-timed channel; the carousel ships as a PDF document. Do not run until the content is locked and approved (see explore); if the framing isn't locked yet, sharpen it first with explore."
---

# Write — LinkedIn

Turn the **locked master content** for **$ARGUMENTS** into a LinkedIn carousel and caption. LinkedIn is the *visual* channel — the carousel is the content, posted as a **PDF document**, and a design tool polishes it afterward, so deliver clean slide-by-slide text plus a short design note.

## Preconditions & change protocol (read first)

- **Content first.** Only render once the master content is locked and the person has approved it (Phase 1 / **explore**). If it isn't, stop and finalize the content first.
- **One spine, faithful rendering.** This is the same thesis as the Substack essay and Medium article, rendered for LinkedIn — it reinforces, never duplicates. Never reuse the Substack prose as slides.
- **Same running example** as every other asset.
- **Change protocol.** If the person asks to change the substance after this exists, don't patch it here — update the master content (**explore**), re-approve, and regenerate all platform assets (**refine** runs the re-sync).
- **Match the person's voice** — preserve their phrasing and any strong line they already wrote.

Save the output as a Markdown file so it can go straight to a design tool. The slides themselves get exported as a **PDF** for the LinkedIn document post — the LinkedIn portion of the **design-brief** artifact specifies that PDF slide-by-slide.

## The carousel (≈8–11 slides)

Uploaded as a PDF "document" post.

1. **Hook** — one sharp claim that opens a question, plus "→" to pull the swipe. Tease the payoff; don't spoil it. Avoid any framing that contradicts the thesis.
2. **Build slides** — one idea each, walking the argument; give each a bold lead-in label so the deck scans at a glance.
3. **Insight slide** — name the non-obvious through-line ("the aha").
4. **Turn / payoff** — the boldest or most surprising step, framed as the natural culmination; visually distinct from the build slides.
5. **Mental-model slide** — a single quotable line (the slide people screenshot), and when archify is installed the **mental-model diagram** under it. That diagram is rendered top-down with the 4:5 `slide` frame (see the **design-brief** skill's `archify.md`), saved as `light-assets/<n>-<slug>-slide.png`. A build slide that is really a flow or progression can use an archify diagram the same way. Keep it to one or two per deck: the carousel is text-led.
6. **Where it goes** — the forward-looking implication.
7. **CTA** — a short prompt plus an open question ("What rung are you building on?").

Keep slides to a few short lines; they must be readable on a phone.

**Design note to include for the design tool:** slide count; which slides are **pre-rendered archify diagrams** (place as-is, don't redraw); one accent color reserved for the hero element of the story; consistent neutrals elsewhere; build slides share a motif; the turn slide breaks that rhythm. If the framing is positive/evolutionary, explicitly say "no warning aesthetics (red, cracks, alert icons)." For the full slide-by-slide PDF spec, use the **design-brief** skill.

## The caption

The text above the carousel:

- **Hook line** consistent with slide 1. It must work alone: only the first line shows before "...more", so make it a question or a surprising number.
- **2–4 short prose paragraphs** expanding the arc (single-sentence paragraphs and line breaks read well in-feed).
- **"Swipe through 👇"** to point at the deck.
- **CTA to the long-form** ("Full essay on Substack — link in the comments") and an **open question** to invite replies.
- **Prefer a comment-keyword CTA or a direct question** ("Comment EXAMPLES and I'll send you the runner"), because comments drive reach. Only offer what the owner can actually send.
- **4–5 specific hashtags**, no stuffing.

## The 10-3-1 rule

- **10** — no more than 10 words per line. Readers are on phones; long lines look like homework, short lines keep them reading.
- **3** — use emotional or concrete words in threes: "stressed, broken and burned out" beats "having a hard time".
- **1** — end on one short, punchy line that sums up the whole post: the line people quote back in comments.

**Self-check before handing over:** count the words in each line (none over 10), find the triplet, find the closing line, and confirm the first line works alone before "...more".

## Caption hygiene (this is where reach is won or lost)

- **External links suppress reach in the post body.** Put the link in the *first comment* and say "link in the comments." Post the carousel, then immediately add the comment.
- **A framed first comment beats a bare URL** — one line that sells the click ("Wrote the long version here, where I get into [the spicy implication] 👇").
- **Strip tracking params** (`?utm_...`, `?r=...`, share flags) from any shared link.

For *when* to post and the cross-posting funnel, hand off to the distribute skill.
