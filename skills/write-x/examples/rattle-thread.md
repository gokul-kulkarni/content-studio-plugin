# X: Rattle's Lesson: Don't Review the Code. Review the Promise.

**Format:** a thread of 6 posts. Each post is under 280 characters, so no Premium is needed.
- Images are dark by default. Light versions of every file are in `light-assets/`.
- Post 1: attach `dark-assets/1-two-pipelines.gif` (Java vs Rattle, loops).
- Post 4: attach `dark-assets/2-who-does-what.gif`.
- The link goes in the last post, not the first; X shows posts with links to fewer people.
- Hashtags: two on the first post (where X uses them for discovery), three on the last. X favours a few tags per post, so don't add more.
- Tag @AnthropicAI only if you want to; it's optional.

## Thread

**1/**
A test asks: does it work for this input?
A proof asks: is there any input where it doesn't?

Anthropic just published Rattle, a research language where code ships with a proof.

Its lesson for code review: don't review the code. Review the promise. 🧵

#AICoding #CodeReview

[GIF: 1-two-pipelines.gif]

**2/**
In Rattle, each function states a rule and a promise.

The rule: what must be true before it runs.
The promise: what is true when it returns.

The build fails unless every proof checks.

**3/**
One example stuck with me.

An array lookup with no bounds check at all.

Every caller has to prove the index is valid. If one can't, the program doesn't build.

**4/**
So the work splits three ways:

AI can write the code and the proofs.
A machine checks them.
A person reviews the rules.

That's the part a human still owns.

[GIF: 2-who-does-what.gif]

**5/**
Caveats: it's an early research preview. Not audited. Not maintained. x86-64 Linux only.

You can't use it at work tomorrow.

You can use the habit: before your next prompt, write what must be true before and after. Review those first.

**6/**
Full breakdown, with Java vs Rattle, the zlib example, and every caveat:

SUBSTACK_LINK

#FormalVerification #SoftwareEngineering #AnthropicAI

## Single post (if you'd rather not thread)

AI writes code faster than we can read it.

Anthropic's Rattle shows another way: the code ships with a proof, a machine checks it, and a person reviews only the rules and promises.

Don't review the code. Review the promise.

SUBSTACK_LINK

#AICoding #CodeReview

[GIF: 1-two-pipelines.gif]

## X Article (long-form, needs a Premium plan)

Paste `x-article.html` into https://x.com/compose/articles/ (open it in a browser, select all, copy, paste).

- **Title field:** Rattle's Lesson: Don't Review the Code. Review the Promise.
- **Cover image:** `dark-assets/x-cover.png` (2000x800, 5:2). Sources disagree on the cover shape (5:2 or 16:9), so check the preview after uploading.
- **Images:** upload each where it sits in the text. The two code samples are images (`code-1.png`, `code-2.png`) because X Articles don't seem to support code blocks. If a GIF won't upload, use the PNG of the same name.
- **Links:** earlier posts link to Substack, since they have no X versions. The last line says where it was first published; fill in SUBSTACK_LINK.
- **Order:** publish Substack first, then the Article.

**Post to share the Article** (link to the Article, not Substack, so X doesn't limit reach):

A test asks: does it work for this input?
A proof asks: is there any input where it doesn't?

Anthropic's Rattle ships code with a proof. I wrote up what that means for code review.

Don't review the code. Review the promise.

#AICoding #CodeReview

[Attach or quote the Article]

## Captions (paste into X's editor)

**Share post:** Java vs Rattle: the same three steps, but in Rattle the last one is proven.

**Images (from alt text):**
- `1-two-pipelines`: Same three steps as Java. In Rattle, the last one is proven.
- `2-who-does-what`: A person reviews the rules and assumptions. AI can write the code and proofs. A machine checks them.
- `3-zlib`: Read 500 simple lines. The three real versions are proven against them.
- `code-1`: The TypeScript getItem function, with no index check.
- `code-2`: Rattle at() with its requires (the rule) and ensures (the promise).
