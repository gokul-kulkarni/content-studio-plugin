---
name: write-x
description: "Writing phase for X (Twitter) — draft a publish-ready thread (5–7 posts, each under 280 characters so no Premium is needed), a single-post alternative, and an X Article (long-form, Premium plans only) as paste-ready HTML built from the Medium version, plus the post that shares the Article and ready-to-paste image captions. Use whenever someone wants to post on X or Twitter, write a thread, or turn a finalized idea or a published Substack/Medium piece into X content. Do not run until the content is locked and approved (see explore)."
---

# Write — X

Turn the **locked master content** for **$ARGUMENTS** into X content. X rewards a hook that works alone, a visual in the first post, and a link that doesn't suppress reach. Write the Substack and Medium versions first; X reuses them.

## Preconditions & change protocol (read first)

- **Content first.** Only render once the master content is locked and approved (**explore**).
- **One spine, faithful rendering.** Same thesis and running example as every other asset; X reinforces, never duplicates.
- **Change protocol.** If the substance changes, update the master content, re-approve, regenerate every platform (**refine**).
- **Match the person's voice.**
- **Titles that ride a hot topic** follow the rule in **explore** (keep the strong title, name the topic and company in the subtitle). Reuse the title chosen there.

**Outputs**, saved in `x/x.md` and `x/x-article.html` (see *Folder* below): thread, single post, Article notes, share post, captions.

## The thread (default)

- **5–7 posts.** Each **under 280 characters**, counting any link as 23. That keeps it free of Premium. **Check every post's length** (script it, don't eyeball) and report the counts.
- **Post 1 is the hook.** It must work alone: the sharpest claim, then a one-line promise. It carries the **main GIF**, the one that animates the article's own main flow.
- **A second GIF mid-thread** (the next diagram, usually around post 4).
- **One idea per post.** The middle posts walk the argument; the second-to-last carries the caveats (X readers reward honesty); the last tells the reader what to do on Monday.
- **The link goes in the last post, not the first.** X shows posts with links to fewer people.
- **Hashtags on every post set, every time:** two on the first post, up to three on the last, few elsewhere. Never post a draft with none.
- Tag the company only if the owner wants to; it's optional.

## Single-post alternative

One post under 280 characters for people who don't want a thread: the claim, the payoff line, the link, two hashtags, and the main GIF.

## X Article (long-form, Premium plans only)

Built from the **Medium** version. Editor: `x.com/compose/articles/`. Deliver `x/x-article.html`, paste-ready (open in a browser, select all, copy, paste).

- **Title** goes in X's own title field, not the HTML body in the editor; keep the `<h1>` in the file for reference.
- **Subtitle** becomes an italic first line.
- **Hero** becomes the **cover image**: 2000×800 (5:2), dark. Sources disagree (5:2 vs 16:9), so **tell the owner to check the preview** after uploading. *Unconfirmed.*
- **Code blocks become images** (`code-img.py`, dark). A third-party guide says X turns code into quotes. *Unconfirmed:* tell the owner to check the editor for a code option and, if one exists, switch the images back to text.
- **Inline code becomes plain text.**
- **Links to earlier posts go to Substack** (they have no X versions).
- **Images:** dark, GIF where one exists (PNG of the same name as fallback if a GIF won't upload).
- **Ending:** the CTA says follow on X for the next piece, then a last line `First published on Substack: <link>`. Leave the link as the placeholder `SUBSTACK_LINK` until it exists.
- **Order:** publish Substack first, then the Article.

## Post that shares the Article

A short post (the hook, one line of payoff, hashtags) that links to the **Article**, not to Substack, so X doesn't limit reach. Attach or quote the Article.

## Captions

X's editor asks for a caption per image. Give ready-to-paste text for each:

- the **share-post caption** (the one-line description of what the post is);
- **one caption per image**, taken from the image's alt text.

## Folder and images

- Images are **dark by default** on X; keep light versions alongside in `x/light-assets/`, dark in `x/dark-assets/`.
- Per-platform folder layout and the packaging script are in **design-brief**. The X folder holds the cover, code images, and the GIFs and PNGs the thread and Article use.

## Fact-check before hand-over

As in the other write-* skills: every claim against its source, no dropped qualifiers, then the character counts. Report what was checked and anything you couldn't verify.

## Worked example

`examples/rattle-thread.md` and `examples/rattle-article.html` are the complete X draft for the Rattle essay: thread, single post, Article notes, share post, and the HTML. Match their shape.

Timing and cross-posting order are in **distribute**.
