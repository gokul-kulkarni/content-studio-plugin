---
name: write-linkedin
description: "Writing phase for LinkedIn — draft a publish-ready post from the LOCKED master content: by default a looping animated GIF (the article's key diagram, uploaded as an image) plus the caption for it, a reshare message and a LinkedIn-groups message; a slide-by-slide PDF carousel is the optional alternative. Use whenever someone wants to write a LinkedIn post, GIF post, carousel or document/PDF post, or turn a finalized idea into LinkedIn content. LinkedIn is the visual, algorithm-timed channel. Do not run until the content is locked and approved (see explore); if the framing isn't locked yet, sharpen it first with explore."
---

# Write — LinkedIn

Turn the **locked master content** for **$ARGUMENTS** into a LinkedIn post. LinkedIn is the *visual* channel. The default is a **looping animated GIF** of the article's key diagram, uploaded as an image, plus a caption written for it. The owner's PDF carousels got little traction, while a GIF animates in the feed without being video. The **PDF carousel** stays available as an optional alternative (below); a design tool polishes it afterward, so deliver clean slide-by-slide text plus a short design note.

## Preconditions & change protocol (read first)

- **Content first.** Only render once the master content is locked and the person has approved it (Phase 1 / **explore**). If it isn't, stop and finalize the content first.
- **One spine, faithful rendering.** This is the same thesis as the Substack essay and Medium article, rendered for LinkedIn — it reinforces, never duplicates. Never reuse the Substack prose as slides.
- **Same running example** as every other asset.
- **Change protocol.** If the person asks to change the substance after this exists, don't patch it here — update the master content (**explore**), re-approve, and regenerate all platform assets (**refine** runs the re-sync).
- **Match the person's voice** — preserve their phrasing and any strong line they already wrote.

**Outputs** (in `linkedin/`, with its own `light-assets/` and `dark-assets/`; dark by default): the GIF (`dark-assets/<n>-<slug>.gif`, animating the article's own main flow, e.g. the two pipelines compared), the caption, the first comment, the reshare message and the groups message, saved in one Markdown file. Only if the person asks for the carousel: the slide-by-slide text, whose PDF export the **design-brief** artifact specifies.

## The GIF post (default)

1. **Source:** the article's key archify diagram, usually the mental-model `workflow`. If archify isn't installed, say so in one line and fall back to the carousel.
2. **Build it** with the recipe in the **design-brief** skill's `archify.md` (*Animated diagrams*): `scripts/live-gif.mjs` for the frames, `scripts/svg-to-png.sh` with the `square` frame (1:1) or the `slide` frame (4:5) for each frame, then ffmpeg. Output about **1200×1200** or **1080×1350**, 12 frames, looping (`-loop 0`).
3. **Size:** LinkedIn's [Media file types](https://www.linkedin.com/help/linkedin/answer/a564109) page says a file cannot exceed **100 MB**, images are capped at **36 megapixels**, and a GIF is limited to **500 frames or 36,152,320 pixels**. A 12-frame 1200×1200 GIF is about 17 million pixels, and a simple diagram came out around 35 KB when tested. Check the file size and frame count anyway. Third-party guides quote older, lower limits (5 MB on mobile), so treat 5 MB as a safe ceiling.
4. **Look at it** before handing over: labels readable at phone size, the pulse loops cleanly, and every label uses words the article explains (see `archify.md`).
5. **Upload** it as an image, not as video or a document.

**The caption for the GIF** follows *The caption* below, with these changes: the hook line names what the diagram shows, "Swipe through 👇" becomes a line about the motion ("Watch the flow once, then the argument makes sense"), and the long-form link goes in the **first comment**, never the body.

## Companion pieces

- **Reshare message** (3–5 days later): two or three short lines that reshare the post with a new angle, not a repeat. Lead with one result, reaction or question from the first run, then the same first-comment link. Keep the 10-3-1 rules.
- **LinkedIn groups message:** ready to paste into 2–3 relevant groups. Written as a contribution first: a one-line takeaway, the GIF, then "full write-up: <clean link>". No hashtags, no hard sell, and check each group's rules first, since some ban links or self-promotion.

## Weekly mix (60-day blueprint)

Based on Lara Acosta's 60-day blueprint. Each week is 4 posts across Educate, Storytell and Sell. The article's GIF post is one of them; the **distribute** skill has the cadence and the profile setup.

**Short posts:**

- **Monday Storytell** tells a story about the topic of Tuesday's article, leads into it, and ends with a "Tomorrow: ..." line naming what's coming.
- **Use the author's own stories** (ask for one if you don't have it). Never say or imply that an AI bot writes or plans their content: readers then feel the work isn't original.

## The carousel (optional alternative, ≈8–11 slides)

## The carousel (≈8–11 slides)

Use it when the person asks for slides, or when the idea is a long sequence that one diagram can't hold. Uploaded as a PDF "document" post.

1. **Hook** — one sharp claim that opens a question, plus "→" to pull the swipe. Tease the payoff; don't spoil it. Avoid any framing that contradicts the thesis.
2. **Build slides** — one idea each, walking the argument; give each a bold lead-in label so the deck scans at a glance.
3. **Insight slide** — name the non-obvious through-line ("the aha").
4. **Turn / payoff** — the boldest or most surprising step, framed as the natural culmination; visually distinct from the build slides.
5. **Mental-model slide** — a single quotable line (the slide people screenshot), and when archify is installed the **mental-model diagram** under it. That diagram is rendered top-down with the 4:5 `slide` frame (see the **design-brief** skill's `archify.md`), saved as `light-assets/<n>-<slug>-slide.png`. A build slide that is really a flow or progression can use an archify diagram the same way. Keep it to one or two per deck: the carousel is text-led.
6. **Where it goes** — the forward-looking implication.
7. **CTA** — a short prompt plus an open question ("What rung are you building on?").

Keep slides to a few short lines; they must be readable on a phone.

**Design note to include for the design tool:** for the GIF, the archify diagram is rendered, not designed, so only the carousel needs a design note. For a carousel: slide count; which slides are **pre-rendered archify diagrams** (place as-is, don't redraw); one accent color reserved for the hero element of the story; consistent neutrals elsewhere; build slides share a motif; the turn slide breaks that rhythm. If the framing is positive/evolutionary, explicitly say "no warning aesthetics (red, cracks, alert icons)." For the full slide-by-slide PDF spec, use the **design-brief** skill.

## The caption

The text above the carousel:

- **Hook line** consistent with slide 1. It must work alone: only the first line shows before "...more", so make it a question or a surprising number.
- **Anti-generic pass on the hook** (before it locks): offer several options, reject the safe, average first pick, and recommend one only this piece could carry.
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
