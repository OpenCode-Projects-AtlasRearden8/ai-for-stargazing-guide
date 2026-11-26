# AI for Stargazing: A Beginner's Field Manual

A warm, plain-English manual for using everyday AI tools to plan observing
sessions, identify objects in the sky, learn astrophotography basics, keep an
observation log, and check astronomy claims against official sources.

Published by **Asdale Dynamics, LLC** as part of its beginner-friendly AI
education work. Written for curious people who want a patient companion, not a
jargon contest.

## What this is

- A short-course manual you can read over a few evenings or work through over
  a month.
- A set of printable field checklists, including a compact quick reference.
- A static website that works offline, with no accounts, analytics, cookies, or
  network calls.
- A tested, dependency-free build pipeline for turning the Markdown into HTML.

## What this is not

- Not an almanac. It will not tell you where Jupiter is tonight. It teaches you
  how to check that in a planetarium app or at JPL.
- Not a gear catalog. You can start with your eyes, a dark-ish spot, and a
  notebook.
- Not medical, legal, or financial advice.
- Not a replacement for official sources. It shows you how to use them.

## Start here

| If you want to... | Read this |
| --- | --- |
| Understand what AI can and cannot do here | [Introduction](docs/00-introduction.md) |
| Ask better prompts and share less data | [Working with AI](docs/01-working-with-ai.md) |
| Plan a real night out | [Planning a Session](docs/02-planning-a-session.md) |
| Figure out what you are looking at | [Finding Objects](docs/03-finding-and-identifying-objects.md) |
| Take your first sky photos | [Astrophotography Basics](docs/04-astrophotography-basics.md) |
| Keep a log you will actually use | [Keeping a Log](docs/05-keeping-an-observation-log.md) |
| Check a confident AI claim | [Verifying Claims](docs/06-verifying-astronomy-claims.md) |
| Grab a prompt and go | [Prompt Library](docs/07-prompt-library.md) |
| Look up a term quickly | [Glossary](docs/08-glossary.md) |

## What is inside

| Path | What it holds |
| --- | --- |
| `docs/` | Nine Markdown lessons, from first steps to source verification |
| `checklists/` | Six printable pages: planning, equipment, field card, log, astrophotography, and source checks |
| `site/` | The generated static HTML site, ready to open or serve offline |
| `tools/build_site.py` | Standard-library Python builder for the site |
| `tests/` | Automated checks for output, links, rendering, and project policies |
| `STATUS.md` | Current verification results and known gaps |

## The one habit

AI is a strong thinking partner and a weak almanac. Use it to explain,
brainstorm, draft, and teach. Then check the facts.

```text
Ask AI for the shape  →  check the official source  →  record what you found
```

That loop is built into every lesson and every checklist. It is the difference
between a fun answer and a useful one.

## Quick start

Read the manual:

```sh
less docs/00-introduction.md
```

Rebuild the website after editing any lesson or checklist:

```sh
python3 tools/build_site.py
```

Preview it locally:

```sh
python3 -m http.server 8000 --directory site
# then open http://localhost:8000
```

Run the checks:

```sh
python3 -m unittest discover -s tests -v
```

There are no third-party dependencies. Python 3.9 or newer is recommended; the
suite is currently tested on Python 3.13.

## Printing the checklists

Open any page under `site/checklists/` and use your browser's print command
(`Ctrl+P`, or `Cmd+P` on a Mac). The print stylesheet removes the site header,
navigation, and footer, and keeps the checkboxes and writing space. For a
pocket page, start with the
[Field Quick Reference](checklists/field-quick-reference.md).

You can also print the Markdown directly from `checklists/` with any editor or
Markdown-to-PDF tool.

## Project layout

```text
.
├── README.md
├── LICENSE
├── STATUS.md
├── docs/                  # lessons in Markdown
├── checklists/            # printable checklists and log template
├── site/                  # generated static site (committed)
│   ├── index.html
│   ├── assets/style.css
│   ├── docs/
│   └── checklists/
├── tools/build_site.py    # Markdown → HTML builder
└── tests/test_site.py     # unittest suite
```

The site is generated. If you edit a lesson or checklist, re-run the builder so
the HTML stays in sync.

## Verification

The suite checks that the site builds, every internal link and anchor resolves,
the generated HTML is deterministic, the local server returns pages, the
Markdown renderer handles the constructs used in the manual, the license and
publisher credit are correct, no workflows or obvious secrets are present, and
the manual meets a substantive-content threshold.

See [`STATUS.md`](STATUS.md) for the latest results and known gaps.

## Design principles

- **Plain English first.** Explain the idea, then the term.
- **Local-first.** The site and lessons work offline. No tracking.
- **Tested.** The build and checks run with the standard library.
- **Honest about uncertainty.** AI can be wrong; official sources settle facts.
- **Accessible by default.** Landmarks, skip link, focus styles, large type, and
  print styles.
- **No safety overreach.** Proportionate notes only; the night sky is meant to
  be enjoyed.

## License

Released under the MIT License. See [`LICENSE`](LICENSE).

Copyright (c) 2026 Asdale Dynamics, LLC.

## Credits

Created and maintained by **Asdale Dynamics, LLC** (Indiana, USA).
