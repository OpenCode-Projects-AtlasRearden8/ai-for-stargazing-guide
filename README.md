# AI for Stargazing: A Beginner's Field Manual

A warm, plain-English manual for using everyday AI chat tools to plan observing
sessions, identify objects in the sky, learn astrophotography basics, keep an
observation log, and check astronomy claims against official sources.

This project is published by **Asdale Dynamics, LLC** as part of its
beginner-friendly AI education work. It is written for people who are curious
about the night sky and want a patient companion, not a jargon contest.

## What is inside

- **`docs/`** — the full manual as Markdown lessons. Start at
  [`docs/00-introduction.md`](docs/00-introduction.md).
- **`checklists/`** — printable, copyable checklists and a paper observation
  log template.
- **`site/`** — a static HTML version of the manual that works offline in any
  modern browser. No accounts, analytics, cookies, or network calls.
- **`tools/build_site.py`** — a small Python (standard library only) static
  site builder that turns the Markdown lessons and checklists into `site/`.
- **`tests/`** — automated checks for the builder, output files, internal
  links, and project policies.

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

Current verification notes and known gaps live in [`STATUS.md`](STATUS.md).

There are no third-party dependencies. Python 3.9 or newer is recommended.

## A note about AI and astronomy

AI chat tools are excellent brainstorming partners, tutors, and drafting
assistants. They are not telescopes, almanacs, or official observatories.
They can state a wrong moon phase, a stale planet position, or an invented
catalog number with total confidence. Every lesson in this manual shows you
how to enjoy the help while checking the facts against primary sources such
as NASA, the IAU, JPL, SIMBAD, and your local astronomy club.

The manual does not give medical, legal, or financial advice, and it does not
require you to buy anything. A pair of eyes, a dark-ish spot, and a notebook
are a complete starter kit.

## License

Released under the MIT License. See [`LICENSE`](LICENSE).

Copyright (c) 2026 Asdale Dynamics, LLC.

## Credits

Created and maintained by **Asdale Dynamics, LLC** (Indiana, USA).
