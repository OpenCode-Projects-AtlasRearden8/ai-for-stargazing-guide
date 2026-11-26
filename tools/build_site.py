#!/usr/bin/env python3
"""Build the static site from the Markdown lessons and checklists.

Standard library only. Run from anywhere:

    python3 tools/build_site.py
"""

from __future__ import annotations

import html
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
CHECKLISTS = ROOT / "checklists"
SITE = ROOT / "site"
ASSETS = SITE / "assets"

SITE_TITLE = "AI for Stargazing"
SITE_TAGLINE = "A beginner's field manual for using AI under the night sky"
PUBLISHER = "Asdale Dynamics, LLC"
YEAR = "2026"

LESSON_BLURB = {
    "00-introduction": "Why AI is a useful companion and what it cannot do.",
    "01-working-with-ai": "Ask better questions and share less personal data.",
    "02-planning-a-session": "Turn a free evening into a realistic plan.",
    "03-finding-and-identifying-objects": "Go from a bright point to a confident name.",
    "04-astrophotography-basics": "Start with a phone or camera and grow from there.",
    "05-keeping-an-observation-log": "Record sessions so you learn from them.",
    "06-verifying-astronomy-claims": "Check facts against official sources.",
    "07-prompt-library": "Copy-ready prompts for planning, finding, and checking.",
    "08-glossary": "Plain-English definitions without the lecture.",
}

CHECKLIST_BLURB = {
    "session-planning-checklist": "Ten minutes of planning before you go outside.",
    "equipment-checklist": "Pack what you need and leave what you do not.",
    "field-quick-reference": "A compact card for the pocket or clipboard.",
    "observation-log-template": "A printable page for a real night out.",
    "astrophotography-checklist": "Settings, frames, and a quick diagnosis table.",
    "source-verification-checklist": "A calm routine for checking a claim.",
}


def slugify(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[`*_\[\]()#]", "", text)
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-") or "section"


def rewrite_link(url: str) -> str:
    url = url.strip()
    if url.endswith(".md"):
        return url[:-3] + ".html"
    return url


def render_inline(text: str) -> str:
    """Render inline Markdown after HTML escaping.

    Links and code spans are stashed as tokens before emphasis is applied so
    that underscores or asterisks inside a URL or code sample are never
    mistaken for formatting.
    """
    escaped = html.escape(text, quote=False)
    code_tokens: list[str] = []
    link_tokens: list[str] = []

    def stash_code(match: re.Match[str]) -> str:
        code_tokens.append("<code>" + html.escape(match.group(1), quote=False) + "</code>")
        return "\x00CODE%d\x00" % (len(code_tokens) - 1)

    escaped = re.sub(r"`([^`\n]+)`", stash_code, escaped)

    def stash_link(markup: str) -> str:
        link_tokens.append(markup)
        return "\x00LINK%d\x00" % (len(link_tokens) - 1)

    def make_link(match: re.Match[str]) -> str:
        label = match.group(1)
        url = html.unescape(match.group(2))
        url = rewrite_link(url)
        safe_url = html.escape(url, quote=True)
        return stash_link('<a href="%s">%s</a>' % (safe_url, label))

    escaped = re.sub(r"\[([^\]\n]+)\]\(([^)\n]+)\)", make_link, escaped)

    def make_autolink(match: re.Match[str]) -> str:
        url = html.unescape(match.group(1))
        safe_url = html.escape(url, quote=True)
        return stash_link('<a href="%s">%s</a>' % (safe_url, url))

    escaped = re.sub(r"&lt;(https?://[^\s&]+?)&gt;", make_autolink, escaped)
    escaped = re.sub(r"\*\*([^*\n]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", escaped)
    escaped = re.sub(r"(?<!_)_([^_\n]+)_(?!_)", r"<em>\1</em>", escaped)

    for index, token in enumerate(link_tokens):
        escaped = escaped.replace("\x00LINK%d\x00" % index, token)
    for index, token in enumerate(code_tokens):
        escaped = escaped.replace("\x00CODE%d\x00" % index, token)
    return escaped


def is_table_start(lines: list[str], i: int) -> bool:
    if i + 1 >= len(lines):
        return False
    first, second = lines[i], lines[i + 1]
    if "|" not in first or "|" not in second:
        return False
    return bool(re.match(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$", second))


def split_table_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [cell.strip() for cell in line.split("|")]


def render_markdown(source: str) -> str:
    lines = source.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    out: list[str] = []
    used_ids: dict[str, int] = {}
    i = 0

    def unique_id(base: str) -> str:
        used_ids[base] = used_ids.get(base, 0) + 1
        return base if used_ids[base] == 1 else "%s-%d" % (base, used_ids[base])

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        if stripped.startswith("```"):
            language = stripped[3:].strip()
            language = re.sub(r"[^A-Za-z0-9_+-]", "", language)
            i += 1
            block: list[str] = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                block.append(lines[i])
                i += 1
            if i < len(lines):
                i += 1
            class_attr = ' class="language-%s"' % language if language else ""
            out.append("<pre><code%s>%s</code></pre>" % (class_attr, html.escape("\n".join(block), quote=False)))
            continue

        heading = re.match(r"^(#{1,6})\s+(.*)$", stripped)
        if heading:
            level = len(heading.group(1))
            content = render_inline(heading.group(2).strip())
            anchor = unique_id(slugify(heading.group(2)))
            out.append('<h%d id="%s">%s</h%d>' % (level, anchor, content, level))
            i += 1
            continue

        if re.match(r"^\s*(---+|\*\*\*+|___+)\s*$", line):
            out.append("<hr>")
            i += 1
            continue

        if stripped.startswith(">"):
            block = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                block.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            paragraphs = "\n".join(block).strip().split("\n\n")
            body = "".join("<p>%s</p>" % render_inline(p.replace("\n", " ")) for p in paragraphs if p.strip())
            out.append("<blockquote>%s</blockquote>" % body)
            continue

        if is_table_start(lines, i):
            header = split_table_row(lines[i])
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip() and "|" in lines[i]:
                rows.append(split_table_row(lines[i]))
                i += 1
            parts = ['<div class="table-wrap"><table><thead><tr>']
            for cell in header:
                parts.append("<th>%s</th>" % render_inline(cell))
            parts.append("</tr></thead><tbody>")
            for row in rows:
                parts.append("<tr>")
                for cell in row:
                    parts.append("<td>%s</td>" % render_inline(cell))
                parts.append("</tr>")
            parts.append("</tbody></table></div>")
            out.append("".join(parts))
            continue

        unordered = re.match(r"^(\s*)[-*+]\s+(.*)$", line)
        ordered = re.match(r"^(\s*)\d+[.)]\s+(.*)$", line)
        if unordered or ordered:
            tag = "ul" if unordered else "ol"
            items: list[str] = []
            pattern = unordered or ordered
            while i < len(lines):
                match = re.match(r"^(\s*)[-*+]\s+(.*)$", lines[i]) if tag == "ul" else re.match(r"^(\s*)\d+[.)]\s+(.*)$", lines[i])
                if not match:
                    break
                indent = len(match.group(1))
                content = match.group(2)
                task = re.match(r"^\[([ xX])\]\s+(.*)$", content)
                item_class = ""
                if task:
                    item_class = ' class="task"'
                    content = task.group(2)
                i += 1
                continuation = []
                while i < len(lines) and lines[i].strip() and not re.match(r"^(\s*)([-*+]|\d+[.)])\s+", lines[i]) and not lines[i].strip().startswith(("```", ">", "#")):
                    if lines[i].startswith("  ") or lines[i].startswith("\t"):
                        continuation.append(lines[i].strip())
                        i += 1
                    else:
                        break
                if continuation:
                    content = content + " " + " ".join(continuation)
                items.append("<li%s>%s</li>" % (item_class, render_inline(content)))
            out.append("<%s>%s</%s>" % (tag, "".join(items), tag))
            continue

        paragraph = [stripped]
        i += 1
        while i < len(lines) and lines[i].strip():
            candidate = lines[i]
            if (
                candidate.strip().startswith(("```", ">", "#"))
                or re.match(r"^(\s*)([-*+]|\d+[.)])\s+", candidate)
                or re.match(r"^\s*(---+|\*\*\*+|___+)\s*$", candidate)
                or is_table_start(lines, i)
            ):
                break
            paragraph.append(candidate.strip())
            i += 1
        out.append("<p>%s</p>" % render_inline(" ".join(paragraph)))

    return "\n".join(out)


def first_paragraph(source: str) -> str:
    for block in re.split(r"\n\s*\n", source):
        block = block.strip()
        if not block or block.startswith("#") or block.startswith("```") or block.startswith("|"):
            continue
        text = re.sub(r"[`*_>#\[\]]", "", block)
        text = re.sub(r"\([^)]*\)", "", text)
        text = " ".join(text.split())
        if text:
            return text
    return ""


def extract_title(source: str, fallback: str) -> str:
    match = re.search(r"^#\s+(.+)$", source, re.MULTILINE)
    if match:
        return re.sub(r"[`*_]", "", match.group(1)).strip()
    return fallback


def nav_html(prefix: str, current: str) -> str:
    links = [
        ("Home", prefix + "index.html", "home"),
        ("Lessons", prefix + "docs/index.html", "lessons"),
        ("Checklists", prefix + "checklists/index.html", "checklists"),
        ("About", prefix + "index.html#about", "about"),
    ]
    parts = []
    for label, href, key in links:
        if key == current:
            parts.append('<a href="%s" aria-current="page">%s</a>' % (href, label))
        else:
            parts.append('<a href="%s">%s</a>' % (href, label))
    return '<nav class="site-nav" aria-label="Main navigation">%s</nav>' % "".join(parts)


def page_html(
    title: str,
    body: str,
    prefix: str,
    current: str,
    page_type: str = "page",
    description: str | None = None,
) -> str:
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {site_title}</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="{prefix}assets/style.css">
</head>
<body class="page-{page_type}">
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{prefix}index.html">
      <span class="brand-mark" aria-hidden="true">✦</span>
      <span class="brand-text"><strong>{site_title}</strong><small>{tagline}</small></span>
    </a>
    {nav}
  </div>
</header>
<main id="main" class="content">
{body}
</main>
<footer class="site-footer">
  <p>Published by <strong>{publisher}</strong>. Copyright (c) {year} {publisher}.</p>
  <p>Released under the MIT License. <a href="{prefix}index.html#about">About this project</a>.</p>
  <p class="footer-note">No accounts, analytics, cookies, or network calls. Your notes stay yours.</p>
</footer>
</body>
</html>
""".format(
        title=html.escape(title),
        site_title=SITE_TITLE,
        tagline=html.escape(SITE_TAGLINE),
        description=html.escape(description or SITE_TAGLINE),
        prefix=prefix,
        nav=nav_html(prefix, current),
        body=body,
        publisher=PUBLISHER,
        year=YEAR,
        page_type=page_type,
    )


def card(href: str, title: str, blurb: str, label: str = "Read") -> str:
    return (
        '<article class="card">'
        '<p class="card-kicker">%s</p>'
        '<h3><a href="%s">%s</a></h3>'
        '<p>%s</p>'
        '<p class="card-link"><a href="%s">%s →</a></p>'
        "</article>"
    ) % (html.escape(label), href, html.escape(title), html.escape(blurb), href, html.escape(label))


def build_index(lessons: list[tuple[str, str, str]], checklists: list[tuple[str, str, str]]) -> str:
    lesson_cards = []
    for slug, title, blurb in lessons:
        lesson_cards.append(card("docs/%s.html" % slug, title, blurb))
    checklist_cards = []
    for slug, title, blurb in checklists:
        checklist_cards.append(card("checklists/%s.html" % slug, title, blurb, "Print"))
    body = """
<section class="hero">
  <p class="eyebrow">A beginner's field manual</p>
  <h1>Use AI to enjoy the night sky more.</h1>
  <p class="lede">Plan an observing session, identify what you are looking at, learn the basics of astrophotography, keep a log you will actually use, and check confident AI claims against official astronomy sources.</p>
  <p class="hero-actions">
    <a class="button" href="docs/00-introduction.html">Start with the introduction</a>
    <a class="button button-secondary" href="docs/02-planning-a-session.html">Plan tonight's session</a>
  </p>
  <p class="hero-note">Plain English. No gear shopping. No accounts. Works offline.</p>
</section>

<section class="panel">
  <h2>The short version</h2>
  <p>AI is a wonderful thinking partner and a terrible almanac. Use it to explain, brainstorm, draft, and teach. Use NASA, the IAU, JPL, SIMBAD, and your local astronomy club to confirm dates, positions, names, and distances. That one habit is the heart of this manual.</p>
  <div class="three-up">
    <div><h3>Plan</h3><p>Moon, weather, darkness, targets, and a hard stop. Ten minutes of planning makes a real session.</p></div>
    <div><h3>Look</h3><p>Start with bright anchors. Star-hop slowly. Confirm with a planetarium app before you name it.</p></div>
    <div><h3>Check</h3><p>Write the claim, find the official source, note the date and time zone, and record the verdict.</p></div>
  </div>
</section>

<section>
  <h2>Lessons</h2>
  <p class="section-lede">Short, warm, and meant to be read before you go outside.</p>
  <div class="grid">
    %s
  </div>
</section>

<section>
  <h2>Printable checklists</h2>
  <p class="section-lede">Open a page and print it, or copy the Markdown from the <code>checklists/</code> folder.</p>
  <div class="grid">
    %s
  </div>
</section>

<section class="panel" id="about">
  <h2>About this project</h2>
  <p><strong>AI for Stargazing</strong> is published by <strong>Asdale Dynamics, LLC</strong> as part of its beginner-friendly AI education work. It is written for people who want a patient companion for a lifelong hobby, not a hype machine.</p>
  <p>The site is generated from plain Markdown by a small Python script in <code>tools/build_site.py</code>. There are no third-party dependencies, no analytics, no cookies, and no network requests. The HTML, CSS, and lessons work offline.</p>
  <p>The manual does not give medical, legal, or financial advice. It does not require you to buy anything. A pair of eyes, a dark-ish spot, and a notebook are a complete starter kit.</p>
  <p>Released under the MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.</p>
</section>
""" % ("".join(lesson_cards), "".join(checklist_cards))
    return page_html("Home", body, "", "home", "home")


def build_section_index(kind: str, items: list[tuple[str, str, str]]) -> str:
    if kind == "docs":
        title = "Lessons"
        intro = "Read these in order the first time. Each lesson ends with a small, real-world exercise."
        label = "Read"
    else:
        title = "Checklists"
        intro = "Printable pages for planning, packing, logging, photographing, and verifying. Print them, or copy the Markdown."
        label = "Open"
    cards = "".join(card("%s.html" % slug, item_title, blurb, label) for slug, item_title, blurb in items)
    body = """
<section class="hero hero-small">
  <p class="eyebrow">%s</p>
  <h1>%s</h1>
  <p class="lede">%s</p>
</section>
<section>
  <div class="grid">%s</div>
</section>
""" % (SITE_TITLE, title, intro, cards)
    return page_html(title, body, "../", kind, "index", description=intro)


def build_page(title: str, source: str, kind: str, page_type: str) -> str:
    rendered = render_markdown(source)
    if page_type == "checklist":
        toolbar = (
            '<p class="print-toolbar">Print this page with <kbd>Ctrl</kbd>+<kbd>P</kbd> '
            "(or <kbd>Cmd</kbd>+<kbd>P</kbd> on a Mac).</p>"
        )
        body = '%s\n<article class="lesson">\n%s\n</article>' % (toolbar, rendered)
    else:
        body = '<article class="lesson">\n%s\n</article>' % rendered
    prefix = "../"
    current = kind
    description = first_paragraph(source) or title
    if len(description) > 155:
        description = description[:152].rsplit(" ", 1)[0] + "..."
    return page_html(title, body, prefix, current, page_type, description=description)


def load_items(directory: Path, blurbs: dict[str, str]) -> list[tuple[str, str, str]]:
    items = []
    for path in sorted(directory.glob("*.md")):
        source = path.read_text(encoding="utf-8")
        title = extract_title(source, path.stem)
        blurb = blurbs.get(path.stem) or first_paragraph(source) or "A short beginner lesson."
        if len(blurb) > 180:
            blurb = blurb[:177].rsplit(" ", 1)[0] + "..."
        items.append((path.stem, title, blurb))
    return items


def build() -> None:
    DOCS.mkdir(exist_ok=True)
    CHECKLISTS.mkdir(exist_ok=True)
    SITE.mkdir(exist_ok=True)
    ASSETS.mkdir(parents=True, exist_ok=True)

    docs_site = SITE / "docs"
    checklists_site = SITE / "checklists"
    for generated in (docs_site, checklists_site):
        if generated.exists():
            shutil.rmtree(generated)
        generated.mkdir(parents=True)

    lessons = load_items(DOCS, LESSON_BLURB)
    checklists = load_items(CHECKLISTS, CHECKLIST_BLURB)

    (SITE / "index.html").write_text(build_index(lessons, checklists), encoding="utf-8")
    (docs_site / "index.html").write_text(build_section_index("docs", lessons), encoding="utf-8")
    (checklists_site / "index.html").write_text(build_section_index("checklists", checklists), encoding="utf-8")

    for slug, title, _ in lessons:
        source = (DOCS / (slug + ".md")).read_text(encoding="utf-8")
        (docs_site / (slug + ".html")).write_text(
            build_page(title, source, "docs", "lesson"), encoding="utf-8"
        )

    for slug, title, _ in checklists:
        source = (CHECKLISTS / (slug + ".md")).read_text(encoding="utf-8")
        (checklists_site / (slug + ".html")).write_text(
            build_page(title, source, "checklists", "checklist"), encoding="utf-8"
        )

    css = ASSETS / "style.css"
    if not css.exists():
        raise SystemExit("Missing site/assets/style.css; cannot build a usable site.")

    print("Built %d lessons and %d checklists into %s" % (len(lessons), len(checklists), SITE))


if __name__ == "__main__":
    try:
        build()
    except BrokenPipeError:
        sys.exit(0)
