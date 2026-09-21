---
name: portfolio-copy
description: Writing, rewriting, or regenerating copy and markup for Ryan Calleja's consultancy site at /docs/index.html. Use this whenever the task touches the site's words or structure — the hero, services, case studies, testimonials, about, contact, meta tags, or structured data — and also whenever new evidence (EXPERIENCE.md, a brag-doc JSON, a performance review, a testimonial) is being turned into public-facing copy. Trigger it even when the request sounds small ("tighten the hero", "add a metric", "update the about section", "make it sound less generic"), because the anonymisation and evidence rules apply to single sentences just as much as to full rebuilds. Also use when reviewing existing site copy for AI-slop, unsourced numbers, or leaked company names.
---

# Portfolio Copy

This skill governs how words get onto https://ryancalleja.com. The site has one job: convert a Founder, CTO/VP Eng, People leader, or Engineering leader at a Seed–Series D company into an inbound email. Everything below serves that.

## Before writing anything

Read in this order, every time — not from memory of a previous session:

1. `em-consultancy-framework.md` — the strategy. Defines the 6 buyer questions, the 8 required sections, the anti-patterns, the tonal rules, and the "would I hire me?" test.
2. `CLAUDE.md` — the operational rules, especially §6 (hard content rules) and §10.1 (merge authority).
3. The evidence bank — `EXPERIENCE.md` and any brag-doc JSON supplied for the task.

The framework is the *why*. This skill is the *how*. Where they disagree, the framework wins and you should say so rather than quietly picking one.

## The two rules that break the site if broken

Everything else on this page is craft. These two are damage.

### Anonymise before the words reach HTML

Past employers, internal product names, team names, project codenames, ticket keys, and colleagues' real names never appear in `/docs/index.html`. Not in visible copy, not in `alt` text, not in meta tags, not in JSON-LD, not in an HTML comment, not in a CSS class name.

Do the substitution while drafting, not as a cleanup pass. A cleanup pass is how leaks survive — you stop seeing the name after the fourth read.

| Instead of | Write |
|---|---|
| the employer's name | "a Series C SaaS", "a high-growth B2B platform" |
| an internal product or team name | "the partner-facing platform", "a revenue-critical API" |
| a named colleague | "a Director of Engineering", "a Product Manager at a B2B SaaS company" |
| a ticket key or epic ID | omit entirely — it means nothing to a buyer |

The evidence bank is private context. It holds raw names precisely so the public site never has to. Treat every file it lives in as sensitive: if an evidence file is committed to this repository, remember the repository is **public**, and say so plainly rather than assuming someone already thought about it.

Testimonials get role plus company *type*, never a person's name, unless Ryan has confirmed permission for that specific quote in the current conversation. "Confirmed previously" doesn't carry over — ask.

### Never invent, never round up

Every number traces to the evidence bank. If a sentence needs a number that isn't there, ask Ryan; don't estimate, don't infer it from an adjacent number, and don't reconstruct it from memory of an earlier draft.

"~85%" stays "~85%". Not "nearly 90%", not "roughly 9 in 10", not "85%+". The tilde is doing honest work — keep it.

When two evidence sources disagree (an older `EXPERIENCE.md` figure and a newer JSON, say), stop and surface the conflict with both values and both sources. Picking the more impressive one is the failure mode this rule exists to prevent, and a buyer who spots one inflated number stops believing all of them.

## Evidence density: the shape of a credible claim

A claim earns its place when it carries **metric + situation + scale**. Strip any one of the three and it reads as noise.

- Weak: "Improved database performance by 90%."
- Strong: "Cut query time ~90% on the highest-traffic table in a partner platform serving hundreds of B2B resellers — planned migration, 14 minutes of downtime against a 30-minute estimate."

The second version is longer, and that is fine. Buyers don't skim past specificity; they skim past vagueness. The detail is what makes it sound like it happened to a real person rather than being generated.

This is also the format that survives being read by a machine. When an assistant summarises the page to answer "who can help fix my engineering org," it extracts claims that carry their own context. A bare percentage has nothing to attach to.

Case studies use Situation → Action → Outcome. The outcome is the headline; the action is evidence for it; the situation makes the outcome legible. Process description is never the headline — a buyer with a broken team is buying the fixed team, not the ritual redesign that fixed it.

## Voice: not sounding generated

By 2026 every buyer has read thousands of words of machine-written marketing copy and can feel it within a sentence or two. Sounding generated is now a *credibility* problem, not just an aesthetic one — it reads as "this person did not care enough to write this."

The tells to avoid, and why each one gives you away:

- **Uniform sentence rhythm.** Generated prose drifts toward every sentence being 15–20 words with a subordinate clause. Vary it hard. Let a three-word sentence land. Then run a longer one that earns its length by carrying an actual argument rather than restating the previous sentence with different nouns.
- **The rule of three, reflexively.** "Faster, cleaner, more predictable." Three items is fine when there are genuinely three. It's a tell when it's padding — and it usually is.
- **Vocabulary that means nothing:** unlock, leverage, elevate, seamless, robust, holistic, empower, journey, landscape, deep dive, at scale (unqualified), transformative. Also the banned adjectives in `CLAUDE.md` §6.4 — passionate, results-driven, dynamic, synergy, rockstar, guru, ninja, 10x, transformational.
- **The confident summary paragraph that adds nothing.** If a paragraph could be deleted with no information lost, delete it. Generated writing produces these constantly because summarising feels like completing.
- **Hedged non-claims.** "Can help teams potentially improve delivery." Either the claim is supported by the evidence bank, in which case state it flatly, or it isn't, in which case cut it.
- **Em-dash cadence on autopilot.** The dash is a good tool used deliberately. Three per paragraph is a signature.

What reads as human instead: a specific number, a named trade-off, an admission of what didn't work, a sentence that takes a position someone could disagree with. The framework's "honesty over confidence theatre" rule is also the most effective anti-slop device available — nothing sounds less generated than "I'm not the right fit if you need X."

Plain language throughout. A non-technical founder should understand 90% of the site. If a sentence needs domain knowledge to parse, rewrite it — that's not depth, it's an exclusion.

## The machine-readable layer

A meaningful share of buyers now arrive because an assistant recommended Ryan when someone asked it a question. That channel reads HTML, not design. It costs little to serve it well:

- **Semantic structure.** One `<h1>`. Heading levels descend without skipping. Real `<section>`, `<nav>`, `<main>`, `<article>` elements — not `<div>` soup.
- **Claims as text.** Any load-bearing number or credential must exist as selectable text in the DOM. Not baked into an image, not injected by JavaScript after load, not present only in a CSS pseudo-element.
- **Structured data.** `Person`, `ProfessionalService`, and `Service` JSON-LD, consistent with the visible copy — see `references/machine-readable.md` for the templates and the fields worth filling.
- **`llms.txt`** at the site root: a short plain-text summary of who Ryan is, what he sells, who it's for, and how to make contact. Cheap to maintain, and it's the file assistants look for.
- **Honest meta.** `<title>` and `<meta name="description">` describing the actual offer, matching the hero. Open Graph tags so a shared link renders properly.

The anonymisation rule applies here in full. Structured data is *more* likely to be scraped and cached than visible copy, not less.

## Build constraints

- **Single file.** All HTML, CSS, and JS in `/docs/index.html`. No build step, no framework, no bundler, no npm. The only external dependency is Google Fonts. This is deliberate and serves both page speed and machine-readability — don't "improve" it.
- **Design tokens only.** Use the CSS custom properties defined in `CLAUDE.md` §5. Never introduce a new colour or font without asking. DM Serif Display for headings and display numbers; DM Sans 300/400/500 for everything else.
- **375px first.** Check the layout mentally at 375px before committing. Every CTA reachable without horizontal scroll; forms single-column.
- **Accessibility floor.** Keyboard-reachable interactive elements, visible focus states, WCAG AA contrast on body text, alt text on every image, accessible labels on every button and form field.

## Before you hand anything back

Run the linter — it catches the mechanical failures fast, so your own attention goes to the parts that need judgement:

```bash
python3 .claude/skills/portfolio-copy/scripts/lint_copy.py docs/index.html
```

It flags banned vocabulary, bare metrics with no surrounding context, missing alt text, heading-level skips, absent structured data, and — if `.claude/skills/portfolio-copy/private-terms.txt` exists — any leaked private term. That file is git-ignored and holds the real company, product, and colleague names to scan for; create it locally, never commit it.

A clean lint is not a pass. Then do the judgement pass:

1. **The six questions.** Can a first-time visitor answer all six framework questions in under three minutes? Walk them in order and point to where each is answered. If one has no answer, that's the edit.
2. **The "would I hire me?" test.** If you were a CTO at a Series B whose team is missing deadlines, would this page get you to email within 90 seconds? Anything short of a clear yes needs another pass.
3. **Read it aloud, or at least sub-vocally.** Slop is easier to hear than to see. Anywhere the rhythm goes flat, rewrite.
4. **Check every number against its source** and be ready to name that source when you hand the work over.

## Handing over

Say what you changed, which evidence backed each new claim, and — importantly — anything you *couldn't* support. An unsupported claim you flagged is useful; one you smoothed over is a liability sitting on a public page.

Then stop. Per `CLAUDE.md` §10.1, only Ryan merges to `main`. Open the PR, say it's ready, and let him read the diff before the internet does.
