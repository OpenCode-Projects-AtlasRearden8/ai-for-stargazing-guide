# Status

**Project:** AI for Stargazing: A Beginner's Field Manual
**Publisher:** Asdale Dynamics, LLC
**Date:** 2026-11-25
**License:** MIT (Copyright (c) 2026 Asdale Dynamics, LLC)

## What was built

A complete beginner manual about using AI alongside real observing, delivered
in two forms:

- **Markdown lessons** in `docs/` — 9 lessons covering introductions, working
  with AI, session planning, finding and identifying objects, astrophotography
  basics, observation logs, verifying claims against official sources, a prompt
  library, and a glossary.
- **Printable checklists** in `checklists/` — 6 pages: session planning,
  equipment, a compact field quick reference, an observation log template,
  astrophotography, and source verification.
- **Static HTML site** in `site/` — 18 generated pages with a home page, lesson
  index, checklist index, responsive CSS, dark-mode support, page-specific meta
  descriptions, and print styles. No accounts, analytics, cookies, JavaScript,
  or network calls.
- **Site builder** in `tools/build_site.py` — Python standard library only.
  Renders headings, paragraphs, lists, task lists, tables, blockquotes, fenced
  code, inline formatting, and rewrites local `.md` links to `.html`.
- **Tests** in `tests/test_site.py` — 28 automated checks.

Approximate manual length: 14,000 words across lessons and checklists.

## Review pass: what changed

This pass checked the project against the original goal and tightened the weak
spots:

- Added a **photo identification workflow** to the object-finding lesson:
  remove location metadata, ask for candidates instead of a verdict, plate-solve
  the field (online or locally with ASTAP/Siril), then confirm in SIMBAD or the
  IAU.
- Added a matching **photo prompt** to the prompt library.
- Added a **compact field quick reference** checklist with the session flow,
  official-source table, prompt skeleton, minimum log entry, and four-step
  verification routine.
- Rewrote the **README** with start paths, a project map, printing instructions,
  verification notes, and design principles.
- Made **meta descriptions page-specific** instead of repeating the site
  tagline on every page.
- Hardened the **inline Markdown renderer** so underscores and asterisks inside
  URLs or code spans are no longer mistaken for emphasis.
- Added tests for the field card, print toolbar, meta descriptions, topic
  coverage, README/manual links, source whitespace, and link/code edge cases.
- Rebuilt the committed site so the HTML matches the Markdown.

## How to run it

Read the manual:

```sh
less docs/00-introduction.md
```

Rebuild the site after editing Markdown:

```sh
python3 tools/build_site.py
```

Preview the site locally:

```sh
python3 -m http.server 8000 --directory site
# open http://localhost:8000
```

Run the full test suite:

```sh
python3 -m unittest discover -s tests -v
```

Requirements: Python 3.9 or newer. No third-party packages.

## Verification results

Last run: 2026-11-25

- `python3 tools/build_site.py` — **pass**. Built 9 lessons and 6 checklists
  into 18 HTML pages.
- `python3 -m unittest discover -s tests -v` — **pass**, 28 tests.
  - Generated files exist for every Markdown source.
  - No broken internal links or missing anchors.
  - No unconverted `.md` links in generated HTML.
  - Every page has a title, a main landmark, and the publisher credit.
  - Meta descriptions differ between the home page and a lesson.
  - Checklist pages carry print-friendly classes and a print toolbar; CSS
    includes `@media print`.
  - Build output is deterministic across repeated runs.
  - A local HTTP server returns 200 for the home page, a lesson, and the CSS.
  - Markdown renderer handles headings, emphasis, links, code escaping, task
    lists, tables, blockquotes, and URLs containing underscores.
  - LICENSE has the exact required copyright line.
  - README credits Asdale Dynamics, LLC.
  - README and manual links resolve to local files.
  - Required topics are covered by substantive lessons.
  - No `.github/workflows` files.
  - No obvious secret patterns in repository text files.
  - No trailing whitespace in Markdown, Python, README, or STATUS sources.
  - All 18 generated HTML pages have balanced tags.
  - Manual exceeds the substantive-content threshold (about 14,000 words).
- A Markdown link check across `README.md`, `docs/`, and `checklists/` —
  **pass**, no broken local links.

## Known gaps

- The manual does not include live sky data, weather, or ephemerides. It
  teaches readers to use planetarium apps and official sources for those.
- Prompt examples are not tested against a specific AI model or version.
  Answers will vary; the verification lessons are the safeguard.
- AI vision guidance is advisory. No image-recognition service was tested, and
  plate solving plus a catalog lookup remains the reliable path.
- No screenshots, diagrams, or images are included. The site is text-first and
  intentionally lightweight.
- The Markdown renderer is deliberately small. It does not support images,
  nested lists, footnotes, reference-style links, or raw HTML blocks.
- The field quick reference is compact but may print to two sides depending on
  browser, font size, and paper. It is designed to stay useful either way.
- The manual leans toward northern-hemisphere examples. Southern-hemisphere
  notes are included, but the target lists are not exhaustive for every
  latitude.
- Accessibility was designed in (landmarks, skip link, focus styles, contrast,
  reduced visual clutter), but no automated accessibility audit or
  cross-browser test suite is included.
- The local preview server is for development only. It is not a hardened
  production server.
- The site is generated and committed. Re-run the builder after editing source
  Markdown so the HTML stays in sync.
- No CI workflow is included by design. Run the commands above locally.

## Privacy and safety notes

- No accounts, API keys, personal data, or secrets are stored in the project.
- The site makes no network requests.
- The photo workflow tells readers to remove location metadata before upload.
- Solar observing is mentioned only with a clear, proportionate filter warning.
  The manual does not give medical, legal, or financial advice.

## Git

- Repository initialized locally.
- Committed with the existing git identity.
- No remote, no push, no publication.
