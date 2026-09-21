# CLAUDE.md — Ryan Calleja Portfolio Website

This file is the operational context for any Claude instance (Claude Code, Claude in chat) working on this project. **Read this file in full before making any changes.**

---

## 1. Project Identity

- **Site:** https://ryancalleja.com
- **Purpose:** Consultancy site for Ryan Calleja, an Engineering Leadership consultant based in Malta.
- **Primary outcome the site needs to drive:** A qualified inbound enquiry email from a Founder, CTO/VP Eng, People leader, or Engineering leader at a Seed–Series D company who has a real engineering team problem.

## 2. Target Buyer (locked)

- **Company stage:** Seed → Series D (roughly up to ~150 engineers)
- **Buyers:** Founders/CEOs, CTOs/VPs Eng, People/HR leaders, Engineering leaders
- **Engagement shape:** Project-based, 3–6 months, defined scope and exit

## 3. Strategy Reference

**The strategy doc lives at `em-consultancy-framework.md` in this same repo.** It defines:
- The 6 questions every visitor asks
- The 8 required sections and what each is *for*
- The 8 anti-patterns to avoid
- The tonal rules
- The "would I hire me?" test

**Any content generation must be defensible against that framework.** When in doubt, re-read the framework before generating.

## 4. Tech Stack & Constraints

- **Single-file approach:** Everything lives in `/docs/index.html`. No build step. No framework.
- **Hosting:** GitHub Pages serving from `/docs` folder.
- **DNS / CDN:** Cloudflare in front of GitHub Pages.
- **Fonts:** DM Serif Display (headings) + DM Sans (body) via Google Fonts CDN.
- **No dependencies** beyond Google Fonts.
- **Browser storage:** Do not use localStorage / sessionStorage (not needed; site is static).

**Do not** introduce React, Vue, Node, a bundler, or any build pipeline unless explicitly requested by Ryan. The simplicity is intentional and serves SEO / LLM indexing.

## 5. Design System (do not deviate without permission)

| Token | Value | Use |
|---|---|---|
| `--ink` | `#1a1814` | Primary text, dark backgrounds |
| `--ink-mid` | `#4a4740` | Body text |
| `--ink-soft` | `#8a8680` | Captions, labels, muted |
| `--paper` | `#f7f4ef` | Page background |
| `--paper-warm` | `#efe9df` | Alt section backgrounds |
| `--accent` | `#c45c2a` | Burnt orange — primary accent |
| `--accent-dark` | `#a8481e` | Hover states |
| `--accent-light` | `#f0d4c2` | Light orange fills |
| `--green` | `#2a6b4a` | Availability badge, success |
| `--green-light` | `#d4ede0` | Green fills |
| `--blue` | `#1a3f6f` | Blue accent text |
| `--blue-light` | `#ddeeff` | Blue fills |
| `--purple-light` | `#ede8ff` | Purple fills |

**Typography rule:** DM Serif Display for all headings + display numbers. DM Sans 300/400/500 for everything else. Never Inter, Roboto, or system fonts as primary.

**Aesthetic:** Warm editorial. Consultancy meets craft magazine. Not corporate, not startup-purple, not tech-bro. Earthy, restrained, human.

## 6. Hard Content Rules

These rules exist because past iterations of the site repeatedly broke them. Treat them as non-negotiable.

### 6.1 No company-specific naming
- **Do not** name past employers in the public-facing copy unless explicitly directed.
- **Do not** use internal product, project, team, or feature names from past roles (e.g. "Reseller Experience", "PackageAutoCorrector", "Growth Tribe").
- **Do not** name colleagues, managers, or stakeholders by name in testimonials unless Ryan has confirmed permission.
- **Use generic descriptors instead:** "a Series C SaaS", "a high-growth B2B platform", "a Product Manager at a B2B SaaS company".

### 6.2 Metrics must come with context
- Every metric needs: **the metric + the situation + the scale**.
- Bad: "Achieved 95% sprint completion."
- Good: "Sustained ~85% sprint green rate across 42 consecutive sprints on a top-tier B2B revenue stream."

### 6.3 Outcomes over activities
- Frame every case study as Situation → Action → Outcome.
- Activities and process descriptions are a means to an outcome, never the headline.

### 6.4 No soft adjective stacking
- Forbidden in body copy: "passionate", "results-driven", "dynamic", "synergy", "rockstar", "guru", "ninja", "10x", "transformational" (as a self-description).
- Replace adjectives with concrete behaviour or outcomes.

### 6.5 Mobile-first
- Test mentally at 375px width before committing any change.
- All CTAs must be reachable without horizontal scrolling.
- Forms stack to single column on mobile.

### 6.6 Accessibility floor
- Every interactive element must be reachable by keyboard.
- Colour contrast must meet WCAG AA on body text.
- All images need alt text. All buttons need accessible labels.

## 7. The 8 Required Sections (must remain present)

Aligned with the framework:
1. Hero (outcome statement + primary CTA)
2. Trust bar / signal strip (anchor stats)
3. Services (3–5 offerings, each tied to a business problem)
4. How I Work / Approach (named 3–4 phase process)
5. Case Studies / Outcomes (2–4 SAO-structured)
6. Testimonials / Social Proof
7. About / Why Me (with a point of view)
8. Contact (zero friction)

If a content edit would remove or hollow out one of these sections, push back and confirm before proceeding.

## 8. Source-of-Truth for Ryan's Experience

**Raw experience and evidence lives in `EXPERIENCE.md`** (provided separately by Ryan).

- Pull from EXPERIENCE.md when generating case studies, metrics, services, or about copy.
- **Never invent metrics.** If a number is needed and not in EXPERIENCE.md, ask Ryan.
- **Never approximate upward.** If EXPERIENCE.md says "~85%" do not write "90%".
- Treat EXPERIENCE.md as private context — its raw company names and people stay in that file and never propagate to the public site (see rule 6.1).

## 9. Where We Left Off

- Initial site built May 2026 in a Claude.ai conversation.
- Domain registered via Cloudflare Registrar; DNS pointing to GitHub Pages with proxied CDN.
- HTTPS active via GitHub's Let's Encrypt cert.
- First content iteration was too company-specific (Airalo / Hotjar named throughout).
- Second iteration anonymised but still felt CV-shaped rather than buyer-shaped.
- **Current state:** Strategy phase complete. Ryan is preparing `EXPERIENCE.md` with raw evidence. Next step is a full content regeneration grounded in the framework + EXPERIENCE.md.

## 10. Instructions for Future Claude Edits

When asked to update this site:

1. **Read in this order:** `em-consultancy-framework.md` → this file → `EXPERIENCE.md`.
2. **Confirm the buyer brief** is still the one in Section 2 before generating.
3. **Apply the "would I hire me?" test** (framework section 8) before committing any new copy.
4. **Preserve the single-file structure.** All HTML/CSS/JS in `/docs/index.html`.
5. **Preserve the design system** (Section 5). Never introduce new colours or fonts without permission.
6. **Anonymise all company-specific terms** before they reach `index.html` (rule 6.1).
7. **Never invent metrics** (Section 8). Pull from `EXPERIENCE.md` only.
8. **Push back if asked to do something that violates the framework** — Ryan would rather be told "this contradicts the framework, can we discuss?" than receive a non-compliant edit.
9. **Follow the merge authority rules in Section 10.1.** No agent publishes to the live site.

### 10.1 Merge Authority — Ryan Only

`main` is the live site. GitHub Pages serves `main`'s `/docs` at https://ryancalleja.com, so **anything merged to `main` is published to the public internet immediately**. Publishing is a human decision, and the human is Ryan.

**Agents (Claude Code, Claude in chat, GitHub Actions, any bot or automation) must:**

- **Never merge to `main`.** Not via the GitHub UI, not via `git merge` + push, not via auto-merge, not via a squash from a PR page. No exceptions, including "the change is trivial" or "CI is green".
- **Never push directly to `main`.** All agent work happens on a feature branch.
- **Never approve a pull request**, and never enable auto-merge on one.
- **Never change the repository's branch protection, rulesets, Pages settings, or collaborator list.** Those are Ryan's controls; an agent that could weaken them could bypass this rule.
- **Never merge to a feature branch on Ryan's behalf** when doing so would move work toward `main` without him seeing it.

**Agents may:** create and push feature branches, open pull requests, and edit their own open PRs after review feedback.

**Only Ryan merges.** A branch protection ruleset on `main` enforces this at the GitHub level (require a pull request, block force-pushes, block deletion), but the rule stands on its own even if the ruleset is ever removed or a token has permissions that would technically allow the merge. Technical ability is not permission.

**Why this matters:** the site carries real reputational weight with real buyers, and the anonymisation rules in Section 6.1 mean a merge can leak a former employer's internal names or a named colleague's words into public view. That's not recoverable by a follow-up commit — it's indexed, cached, and scraped within minutes. A human reads the diff before the world does.

If an agent believes a change genuinely needs to ship immediately, the correct action is to open the PR, say clearly in the conversation that it's ready and why it's urgent, and stop. Waiting for Ryan is the feature.

## 11. Files in This Project

- `/docs/index.html` — the live site
- `/docs/CNAME` — GitHub Pages custom domain config (do not edit)
- `CLAUDE.md` — this file (operational context)
- `em-consultancy-framework.md` — strategy doc (the "why" behind every decision)
- `EXPERIENCE.md` — Ryan's raw evidence bank (source for case studies, metrics, copy)

