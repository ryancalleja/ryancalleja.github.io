# Machine-readable layer — templates and rules

Read this when adding or editing structured data, meta tags, or `llms.txt`.

Everything here is subject to the anonymisation rule in `CLAUDE.md` §6.1. Structured data is scraped, cached, and republished more aggressively than visible copy — a former employer's name in a JSON-LD block is a worse leak than the same name in a paragraph, because it travels further and is harder to retract.

## Why bother

Two audiences read the markup rather than the design:

1. **Search engines**, which use structured data for rich results and entity resolution.
2. **AI assistants**, which increasingly mediate the first step of a buying decision. Someone asks "who can help me fix engineering delivery at a Series B in Europe" and the assistant answers from pages it can parse. A page whose claims live in images, or are assembled by JavaScript after load, is invisible to that channel.

Neither audience needs much. The cost is a few dozen lines that never change.

## JSON-LD

Place a single `<script type="application/ld+json">` block in `<head>`, containing a `@graph` array. One block, not three scattered ones — easier to keep consistent with the visible copy, which matters because inconsistency between structured data and page text is treated as a spam signal.

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Person",
      "@id": "https://ryancalleja.com/#ryan",
      "name": "Ryan Calleja",
      "jobTitle": "Engineering Leadership Consultant",
      "url": "https://ryancalleja.com",
      "email": "mailto:REPLACE_WITH_PUBLIC_ADDRESS",
      "address": {
        "@type": "PostalAddress",
        "addressCountry": "MT"
      },
      "knowsAbout": [
        "Engineering management",
        "Engineering operating models",
        "Delivery predictability",
        "Platform and API reliability",
        "AI-assisted engineering practices"
      ],
      "sameAs": ["REPLACE_WITH_LINKEDIN_URL"]
    },
    {
      "@type": "ProfessionalService",
      "@id": "https://ryancalleja.com/#practice",
      "name": "Ryan Calleja — Engineering Leadership Consulting",
      "url": "https://ryancalleja.com",
      "founder": { "@id": "https://ryancalleja.com/#ryan" },
      "areaServed": "Europe",
      "availableLanguage": "en",
      "description": "REPLACE: one sentence, same offer as the hero, plain language."
    },
    {
      "@type": "Service",
      "serviceType": "REPLACE: one service card's name",
      "provider": { "@id": "https://ryancalleja.com/#practice" },
      "description": "REPLACE: the problem this service solves, in the buyer's words."
    }
  ]
}
</script>
```

Rules for filling it in:

- **One `Service` entry per service card** on the page. If the card is removed, remove the entry — stale structured data outlives the copy it described.
- **`description` fields mirror the visible copy.** Don't write a keyword-stuffed variant. If the two disagree, the visible copy is the truth and the JSON-LD is the bug.
- **Placeholders are load-bearing.** Never invent an email, a LinkedIn URL, or a location to fill a gap. Leave `REPLACE_*` in place and flag it on handover — a wrong contact address is worse than an absent one.
- **No `aggregateRating`, no `review` with invented values.** Fabricated review markup is both a policy violation and a trust risk.

## Meta tags

```html
<title>REPLACE: name + what he does, under ~60 characters</title>
<meta name="description" content="REPLACE: the offer and who it's for, ~150 characters, matching the hero.">
<link rel="canonical" href="https://ryancalleja.com/">
<meta property="og:type" content="website">
<meta property="og:url" content="https://ryancalleja.com/">
<meta property="og:title" content="REPLACE: usually same as title">
<meta property="og:description" content="REPLACE: usually same as description">
<meta name="twitter:card" content="summary_large_image">
```

If an `og:image` is added later it must be an absolute URL and the image needs to carry no private names in the artwork itself.

## llms.txt

A plain-text file at `/docs/llms.txt`, served at `https://ryancalleja.com/llms.txt`. It is a summary for assistants that would otherwise have to infer the offer from the rendered page. Keep it short, factual, and identical in substance to the site.

```
# Ryan Calleja

Engineering leadership consultant based in Malta.

## What he does
REPLACE: two or three sentences. The problems he's hired to fix, in plain language.

## Who it's for
Founders, CTOs/VPs of Engineering, People leaders, and engineering leaders at
Seed to Series D companies, up to roughly 150 engineers.

## Engagement shape
Project-based, three to six months, defined scope and a defined exit.

## Selected outcomes
REPLACE: three or four claims, each carrying metric + situation + scale.
Anonymised company descriptors only.

## Contact
REPLACE_WITH_PUBLIC_ADDRESS
```

Maintain it in the same commit as any change to the hero, services, or headline metrics. A stale `llms.txt` is worse than none — it puts outdated claims into the one channel you can't correct after the fact.

## Semantic HTML checklist

- Exactly one `<h1>`, in the hero.
- Heading levels descend without skipping (`h1` → `h2` → `h3`). A skipped level breaks the document outline that assistive tech and parsers both rely on.
- `<main>` wraps the page content; `<nav>` wraps the navigation; each of the eight required sections is a `<section>` with an `id` and an accessible name.
- Every load-bearing claim is selectable text. Test by disabling JavaScript: the page should still state who Ryan is, what he sells, the headline outcomes, and how to make contact.
- Images carry real `alt` text describing content, not filenames. Decorative images take `alt=""`.
