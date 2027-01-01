---
name: explore
description: "Exploration & content-lock phase — surface assumptions, ask for clarification, sharpen a raw technical idea, and lock both the thesis spine and the master content BEFORE any platform post is written. Run a technical-accuracy pass, find the single strongest framing, strip pedantry-bait, propose a one-line spine, and gate the pipeline on the person's approval. Use whenever someone brings rough notes, a thesis, or a strong opinion and wants to turn it into content, asks 'is this a good angle?', 'help me think through this idea', or 'correct me if I'm wrong' — i.e. before drafting any LinkedIn, Substack, or Medium post. Always explore, lock the framing, and finalize the content before writing platform assets."
---

# Explore, Frame & Lock the Content

Sharpen the raw idea in **$ARGUMENTS** into something worth publishing, *before* a single platform post is written. The job here is not to format what was handed over — it's to make the idea sharper, decide the strongest way to tell it, and produce a **locked master content** that every platform will later render.

This skill owns **Phase 1** of the pipeline and the **approval gate**: no LinkedIn/Substack/Medium asset is generated until the person confirms the content is good.

Work the passes in order.

## Pass 0 — Assumptions & clarification (do this first, every time)

Before sharpening anything, surface what you're assuming and what you're unsure about. Readers and authors lose time when an unspoken assumption turns out wrong.

- **State assumptions explicitly.** List the things you're taking as given — audience, platform(s), level (beginner vs expert), tone (optimistic vs critical), length, whether it's part of a series, and any technical premise you're trusting. Flag each as an assumption, not a fact.
- **Ask only the questions that change the output.** If something genuinely forks the work (e.g. "is this for a general audience or engineers?"), ask it now rather than guessing. Keep it to the few that matter; don't interrogate.
- **Offer sensible defaults.** For anything non-blocking, pick the obvious default, say what you picked, and move on — let the person correct it.

Present the assumptions and questions, and let the person respond before going deep.

## Pass 1 — Technical accuracy

Read the claims as a knowledgeable peer would. Gently correct anything imprecise, and *strengthen* the argument rather than merely fact-checking it. Frame it collaboratively — "you're right, with N precision tweaks" — never as a takedown. A wrong technical detail in a published post is a real credibility cost, so this pass matters. If the person invited correction, lean in confidently.

### Run the claims before writing

When the piece asserts how a tool behaves ("archiving the second change conflicts", "the step shows as blocked"), run it before the content locks. Save what you ran as a repro script in the draft folder (e.g. `repro.sh`: pinned versions, a temp folder, the exact commands), and record two lists in the master content:

- **Tested** — each claim with the command that showed it, and the version.
- **Not tested** — the paths you didn't run (another mode, the agent's own skill, CI).

Every platform draft then says what was and wasn't tested, in plain words. A claim you can't run is either cut or stated as unverified.

## Pass 2 — Framing

Find the single strongest angle and surface it explicitly. The raw framing is often weaker than what the material can support. Watch for these traps:

- **Self-undercutting framing** — a hook that contradicts the thesis (e.g. calling something "the same story repeated" when the whole point is that the last step breaks the pattern).
- **Loss-framed when it could be forward-looking** — a negative/ominous angle where an evolutionary, momentum-forward one is truer to intent. Default to optimistic unless the person wants critique or warning — but confirm, don't impose.
- **Pedantry-bait** — hard dates, exact figures ("70 years"), contestable specifics that invite "well, actually" replies. Strip them unless load-bearing; timeless framing ("always," "every leap") is stronger and unarguable.
- **Jargon-only framing** — a title/spine built from insider terms ("Agent Hands: Tools & MCP") measurably underperforms a concrete, curiosity-gap one ("Stop Prompting. Start Specifying") on open rate and engagement. Lead with the shift or the stakes in plain words; save the jargon for the body.
- **Descriptive titles** — a title that just names the topic ("Code review after AI") gets rejected. Propose **2–3 eyebrow-raising titles** (a claim, a reversal or a direct instruction, e.g. "Stop Reading AI's Code"), each with a **narrow, honest subtitle** that scopes the claim so it isn't overstated ("Not first. Not all of it."). Let the person pick at the gate.
- **Titles that ride a hot topic** — when the piece is about something trending (a new tool, a company's release), keep the strong title and prefix the name: "Rattle's Lesson: Don't Review the Code. Review the Promise." Offer **3–4 options**, including "keep the title, put the name in the subtitle". Name the company in the subtitle too ("Anthropic's Rattle ..."): a bare product name is ambiguous in search. If the hero image shows the title, redraw it when the title changes.

**Anti-generic pass (before a title locks).** Put several options side by side, treat the first one that came to mind as the safe, average one, and reject it. Recommend one that only this piece, with its own example or claim, could carry.

## Output: the spine + the locked content

End with three things:

1. **The spine** — one or two sentences capturing the thesis arc, the through-line every later asset will share. A useful shape: *"Every step in X traded A to gain B; the newest step is the boldest version of that move; and we're already maturing it."*
2. **The title options** — the 2–3 titles and subtitles from Pass 2, with the one you'd pick.
3. **The master content** — the finalized, platform-neutral substance: the key beats in order, the one **running example** to use throughout, any code/figures, the **tested / not tested** lists and repro script path, and (if part of a series) the call-back to the previous piece and the tease for the next. This is the single source of truth all platforms render from.

Pick **one concrete running example** and note it explicitly — every platform and every code snippet must reuse the *same* example so the package feels coordinated.

## Topic proposals: balance the themes

When proposing topics, label each with the theme it serves and keep the mix balanced over a week:

- **Educate** — frameworks, how-tos.
- **Storytell** — the journey, wins, failures.
- **Sell** — case studies, soft pitches.

Cadence: the usual suggestion is 4 posts a week; the owner does 2 articles (Tue and Thu). Don't change the article cadence. Fill the gap with short LinkedIn-only posts, themed the same way.

**The author's own stories.** Build angles and short posts on things the author did, saw or got wrong; ask for the story rather than inventing one. Never say or imply that an AI bot writes or plans their content: readers then feel the work isn't original.

## Optional: preview the mental model as a diagram

If archify is installed (detection is in the **design-brief** skill's `archify.md`), render **one draft diagram of the core mental model** from the spine and running example. This lets the person judge the visual story at the same moment they judge the words.

- Pick the type whose shape *is* the thesis (usually `workflow`, `architecture`, `lifecycle` or `timeline`), and label it with the running example's exact terms.
- Save it to `diagrams/preview-mental-model/` (candidate + HTML + light/dark PNGs), following `archify.md`. Present it as a **draft**, alongside the master content.
- If the diagram is hard to draw cleanly, treat that as a framing signal: the spine may be muddled. Raise it, don't hide it.
- If archify isn't installed, skip this quietly. At most, mention once that it's available. Never block the gate on it.

**design-brief** later reuses this candidate for the final mental-model diagram.

## The approval gate (do not skip)

State clearly that this is the content-finalization phase, then **stop and get explicit approval** before any platform post is generated. If a preview diagram was rendered, approval covers it too: if the person wants the diagram changed, that usually means the spine needs changing. Only once the person says the content is good do the **write-linkedin**, **write-substack**, and **write-medium** skills render it.

If the person later asks to change the content (even after posts exist), come back here: update the master content, re-confirm, then have every platform asset regenerated so they stay in sync. Never let a content change live in only one platform.
