#!/usr/bin/env python3
"""Lint the portfolio site's copy and markup against the rules in SKILL.md.

Usage:
    python3 .claude/skills/portfolio-copy/scripts/lint_copy.py docs/index.html

Catches the mechanical failures — leaked private terms, banned vocabulary,
metrics with no surrounding context, missing alt text, broken heading order,
absent structured data — so human attention goes to the parts that need
judgement instead.

A clean run is not a pass. It means nothing obviously broken is left; it says
nothing about whether the page would make a CTO send an email.

Private terms (real employer, product, team, and colleague names) are read from
private-terms.txt next to this script, one per line, '#' for comments. That file
is git-ignored and must stay that way — this repository is public.

Exit status: 1 if any ERROR was found, else 0. Stdlib only, no dependencies.
"""

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parent.parent
PRIVATE_TERMS_FILE = SKILL_DIR / "private-terms.txt"

# CLAUDE.md 6.4 — banned outright in body copy.
BANNED_ADJECTIVES = [
    "passionate", "results-driven", "dynamic", "synergy", "rockstar",
    "guru", "ninja", "10x", "transformational",
]

# Vocabulary that reads as machine-written in 2026. Not forbidden outright —
# some have legitimate uses — but each one is worth a second look.
SLOP_VOCABULARY = [
    "unlock", "leverage", "elevate", "seamless", "robust", "holistic",
    "empower", "journey", "landscape", "deep dive", "transformative",
    "cutting-edge", "best-in-class", "game-chang", "revolutioniz",
    "supercharge", "turbocharge", "world-class", "next-level",
]

# A metric needs situation and scale around it. These words signal that
# context is present in the same sentence.
CONTEXT_SIGNALS = [
    "across", "over", "sprint", "team", "engineer", "partner", "month",
    "week", "year", "quarter", "platform", "api", "from", "baseline",
    "consecutive", "serving", "against", "estimate", "per ", "within",
    "b2b", "saas", "series", "downtime", "traffic", "table", "reduced",
    "cut ", "grew", "raised", "compared",
]

METRIC_RE = re.compile(r"(\d+(?:\.\d+)?\s*%|\b\d+(?:\.\d+)?x\b)", re.I)
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+")


class SiteParser(HTMLParser):
    """Collect visible text, headings, images and structured-data presence."""

    SKIP_TEXT_IN = {"script", "style"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.text_chunks = []
        self.headings = []          # (level, text)
        self.images = []            # (line, alt or None)
        self.has_json_ld = False
        self.has_main = False
        self.title = None
        self.meta_description = None
        self._tag_stack = []
        self._capture_heading = None
        self._capture_title = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self._tag_stack.append(tag)

        if tag == "script" and attrs.get("type") == "application/ld+json":
            self.has_json_ld = True
        elif tag == "main":
            self.has_main = True
        elif tag == "img":
            self.images.append((self.getpos()[0], attrs.get("alt")))
        elif tag == "title":
            self._capture_title = True
        elif tag == "meta" and attrs.get("name") == "description":
            self.meta_description = attrs.get("content", "")
        elif tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self._capture_heading = [int(tag[1]), ""]

    def handle_endtag(self, tag):
        if tag == "title":
            self._capture_title = False
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"} and self._capture_heading:
            level, text = self._capture_heading
            self.headings.append((level, " ".join(text.split())))
            self._capture_heading = None
        if tag in self._tag_stack:
            # Pop back to the matching tag; tolerates unclosed inline tags.
            while self._tag_stack and self._tag_stack.pop() != tag:
                pass

    def handle_data(self, data):
        if self._capture_title:
            self.title = (self.title or "") + data
        if self._capture_heading is not None:
            self._capture_heading[1] += data
        if not any(t in self.SKIP_TEXT_IN for t in self._tag_stack):
            stripped = data.strip()
            if stripped:
                self.text_chunks.append(stripped)


class Findings:
    def __init__(self):
        self.items = []

    def add(self, severity, check, message):
        self.items.append((severity, check, message))

    def error(self, check, message):
        self.add("ERROR", check, message)

    def warn(self, check, message):
        self.add("WARN", check, message)

    @property
    def error_count(self):
        return sum(1 for s, _, _ in self.items if s == "ERROR")

    @property
    def warn_count(self):
        return sum(1 for s, _, _ in self.items if s == "WARN")


def load_private_terms():
    if not PRIVATE_TERMS_FILE.exists():
        return None
    terms = []
    for line in PRIVATE_TERMS_FILE.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            terms.append(line)
    return terms


def check_private_terms(raw_html, findings):
    """The highest-stakes check: a leak here is published and cached."""
    terms = load_private_terms()
    if terms is None:
        findings.warn(
            "private-terms",
            f"No {PRIVATE_TERMS_FILE.name} found — the leaked-name check did not run. "
            "Create it locally (one term per line) and keep it git-ignored.",
        )
        return
    for term in terms:
        # Match whole words only. Substring matching produces false positives
        # that train you to ignore this check — "Trail" inside "audit trail",
        # "Han" inside "Hand Off" — and an alarm you ignore is worse than none.
        pattern = rf"(?<!\w){re.escape(term)}(?!\w)"
        if re.search(pattern, raw_html, re.IGNORECASE):
            findings.error(
                "private-terms",
                f"Private term {term!r} appears in the markup. It must be replaced "
                "with a generic descriptor before this reaches main (CLAUDE.md 6.1).",
            )


def check_vocabulary(text, findings):
    lowered = text.lower()
    for word in BANNED_ADJECTIVES:
        if re.search(rf"\b{re.escape(word)}", lowered):
            findings.error(
                "banned-vocabulary",
                f"{word!r} is banned in body copy (CLAUDE.md 6.4). Replace it with "
                "concrete behaviour or an outcome.",
            )
    for word in SLOP_VOCABULARY:
        if re.search(rf"\b{re.escape(word)}", lowered):
            findings.warn(
                "slop-vocabulary",
                f"{word!r} reads as machine-written. Keep it only if it is carrying "
                "real meaning here.",
            )


def check_metric_context(text, findings):
    """A number without situation and scale is a vanity metric."""
    for sentence in SENTENCE_SPLIT_RE.split(text):
        sentence = " ".join(sentence.split())
        metrics = METRIC_RE.findall(sentence)
        if not metrics:
            continue
        lowered = sentence.lower()
        has_context = any(signal in lowered for signal in CONTEXT_SIGNALS)
        if not has_context or len(sentence.split()) < 8:
            findings.warn(
                "metric-context",
                f"Metric {metrics[0]!r} may lack situation and scale: "
                f"{sentence[:110]!r}. Every metric needs metric + situation + scale "
                "(CLAUDE.md 6.2).",
            )


def check_structure(parser, findings):
    h1s = [text for level, text in parser.headings if level == 1]
    if len(h1s) == 0:
        findings.error("headings", "No <h1> found. The hero needs exactly one.")
    elif len(h1s) > 1:
        findings.error(
            "headings",
            f"{len(h1s)} <h1> elements found ({', '.join(repr(h[:40]) for h in h1s)}). "
            "Exactly one is correct.",
        )

    previous = None
    for level, text in parser.headings:
        if previous is not None and level > previous + 1:
            findings.warn(
                "headings",
                f"Heading level jumps h{previous} -> h{level} at {text[:50]!r}. "
                "Skipped levels break the document outline for parsers and screen readers.",
            )
        previous = level

    for line, alt in parser.images:
        if alt is None:
            findings.error(
                "alt-text",
                f"<img> on line {line} has no alt attribute. Use descriptive text, "
                'or alt="" if it is purely decorative.',
            )

    if not parser.has_json_ld:
        findings.warn(
            "structured-data",
            "No JSON-LD block found. See references/machine-readable.md — assistants "
            "reading the page rely on it.",
        )
    if not parser.has_main:
        findings.warn("structured-data", "No <main> element found.")
    if not parser.title or not parser.title.strip():
        findings.error("meta", "No <title>.")
    if parser.meta_description is None:
        findings.warn("meta", 'No <meta name="description">.')


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2

    path = Path(argv[1])
    if not path.exists():
        print(f"lint_copy: no such file: {path}")
        return 2

    raw_html = path.read_text(encoding="utf-8", errors="replace")
    parser = SiteParser()
    parser.feed(raw_html)
    visible_text = " ".join(parser.text_chunks)

    findings = Findings()
    check_private_terms(raw_html, findings)
    check_vocabulary(visible_text, findings)
    check_metric_context(visible_text, findings)
    check_structure(parser, findings)

    if not findings.items:
        print(f"lint_copy: {path} — no findings.")
    else:
        by_check = {}
        for severity, check, message in findings.items:
            by_check.setdefault(check, []).append((severity, message))
        for check, entries in by_check.items():
            print(f"\n[{check}]")
            for severity, message in entries:
                print(f"  {severity}: {message}")

    print(
        f"\nlint_copy: {findings.error_count} error(s), "
        f"{findings.warn_count} warning(s) in {path}."
    )
    print(
        "A clean run is not a pass — still walk the six buyer questions and the "
        '"would I hire me?" test before handing over.'
    )
    return 1 if findings.error_count else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
