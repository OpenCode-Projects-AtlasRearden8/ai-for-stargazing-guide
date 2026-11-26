"""Checks for the AI for Stargazing site and project policies.

Run with:

    python3 -m unittest discover -s tests -v
"""

from __future__ import annotations

import hashlib
import http.server
import re
import subprocess
import sys
import threading
import unittest
import urllib.request
from functools import partial
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
DOCS = ROOT / "docs"
CHECKLISTS = ROOT / "checklists"
BUILD = ROOT / "tools" / "build_site.py"

sys.path.insert(0, str(ROOT / "tools"))
import build_site  # noqa: E402


class LinkCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "a":
            for name, value in attrs:
                if name == "href" and value:
                    self.links.append(value)


def page_links(path: Path) -> list[str]:
    parser = LinkCollector()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser.links


VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


class TagBalanceChecker(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.stack: list[str] = []
        self.errors: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag not in VOID_TAGS:
            self.stack.append(tag)

    def handle_endtag(self, tag: str) -> None:
        if tag in VOID_TAGS:
            return
        if not self.stack:
            self.errors.append("unexpected closing tag: %s" % tag)
            return
        if self.stack[-1] != tag:
            self.errors.append("mismatched tags: %s then %s" % (self.stack[-1], tag))
            if tag in self.stack:
                while self.stack and self.stack[-1] != tag:
                    self.stack.pop()
                if self.stack:
                    self.stack.pop()
        else:
            self.stack.pop()


class BuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        result = subprocess.run(
            [sys.executable, str(BUILD)],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            raise AssertionError("Build failed:\n%s\n%s" % (result.stdout, result.stderr))

    def test_expected_pages_exist(self) -> None:
        expected = [SITE / "index.html", SITE / "assets" / "style.css"]
        expected += [SITE / "docs" / (path.stem + ".html") for path in DOCS.glob("*.md")]
        expected += [SITE / "checklists" / (path.stem + ".html") for path in CHECKLISTS.glob("*.md")]
        expected += [SITE / "docs" / "index.html", SITE / "checklists" / "index.html"]
        for path in expected:
            self.assertTrue(path.is_file(), "missing generated file: %s" % path)

    def test_all_lessons_are_linked_from_index(self) -> None:
        index = (SITE / "index.html").read_text(encoding="utf-8")
        for path in DOCS.glob("*.md"):
            self.assertIn("docs/%s.html" % path.stem, index)
        for path in CHECKLISTS.glob("*.md"):
            self.assertIn("checklists/%s.html" % path.stem, index)

    def test_no_broken_internal_links(self) -> None:
        html_files = list(SITE.rglob("*.html"))
        self.assertTrue(html_files)
        for html_file in html_files:
            text = html_file.read_text(encoding="utf-8")
            for href in page_links(html_file):
                if href.startswith(("http://", "https://", "mailto:")):
                    continue
                target_part, _, fragment = href.partition("#")
                if target_part:
                    target = (html_file.parent / target_part).resolve()
                    self.assertTrue(target.exists(), "%s links to missing %s" % (html_file, href))
                else:
                    target = html_file
                if fragment:
                    target_text = target.read_text(encoding="utf-8")
                    self.assertIn('id="%s"' % fragment, target_text, "missing anchor %s in %s" % (href, html_file))

    def test_no_markdown_links_in_output(self) -> None:
        for html_file in SITE.rglob("*.html"):
            text = html_file.read_text(encoding="utf-8")
            self.assertNotIn('.md"', text, "unconverted Markdown link in %s" % html_file)

    def test_pages_have_title_and_main(self) -> None:
        for html_file in SITE.rglob("*.html"):
            text = html_file.read_text(encoding="utf-8")
            self.assertIn("<title>", text)
            self.assertIn('id="main"', text)
            self.assertIn("Asdale Dynamics, LLC", text)

    def test_checklists_are_printable_pages(self) -> None:
        for path in CHECKLISTS.glob("*.md"):
            html_file = SITE / "checklists" / (path.stem + ".html")
            text = html_file.read_text(encoding="utf-8")
            self.assertIn('class="page-checklist"', text)
            self.assertIn('class="task"', text)
        css = (SITE / "assets" / "style.css").read_text(encoding="utf-8")
        self.assertIn("@media print", css)
        self.assertIn("li.task", css)

    def test_print_toolbar_on_checklists(self) -> None:
        for path in CHECKLISTS.glob("*.md"):
            html_file = SITE / "checklists" / (path.stem + ".html")
            text = html_file.read_text(encoding="utf-8")
            self.assertIn('class="print-toolbar"', text)
            self.assertIn("<kbd>Ctrl</kbd>", text)

    def test_meta_descriptions_are_page_specific(self) -> None:
        def description(path: Path) -> str:
            text = path.read_text(encoding="utf-8")
            match = re.search(r'<meta name="description" content="([^"]*)"', text)
            self.assertIsNotNone(match, "missing meta description in %s" % path)
            return match.group(1)

        home = description(SITE / "index.html")
        lesson = description(SITE / "docs" / "06-verifying-astronomy-claims.html")
        self.assertNotEqual(home, lesson)
        self.assertGreater(len(lesson), 40)

    def test_field_quick_reference_is_linked(self) -> None:
        card = SITE / "checklists" / "field-quick-reference.html"
        self.assertTrue(card.is_file())
        index = (SITE / "index.html").read_text(encoding="utf-8")
        self.assertIn("checklists/field-quick-reference.html", index)
        intro = (SITE / "docs" / "00-introduction.html").read_text(encoding="utf-8")
        self.assertIn("../checklists/field-quick-reference.html", intro)

    def test_html_tag_balance(self) -> None:
        for html_file in SITE.rglob("*.html"):
            checker = TagBalanceChecker()
            checker.feed(html_file.read_text(encoding="utf-8"))
            self.assertEqual(checker.errors, [], "tag errors in %s" % html_file)
            self.assertEqual(checker.stack, [], "unclosed tags in %s: %s" % (html_file, checker.stack))

    def test_build_is_deterministic(self) -> None:
        def digest() -> str:
            hasher = hashlib.sha256()
            for path in sorted(SITE.rglob("*.html")):
                hasher.update(str(path.relative_to(SITE)).encode())
                hasher.update(path.read_bytes())
            return hasher.hexdigest()

        before = digest()
        subprocess.run([sys.executable, str(BUILD)], cwd=ROOT, check=True, capture_output=True)
        self.assertEqual(before, digest())

    def test_http_server_serves_home_and_a_lesson(self) -> None:
        handler = partial(http.server.SimpleHTTPRequestHandler, directory=str(SITE))
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            base = "http://127.0.0.1:%d/" % server.server_port
            with urllib.request.urlopen(base, timeout=5) as response:
                body = response.read().decode("utf-8")
                self.assertEqual(response.status, 200)
                self.assertIn("AI for Stargazing", body)
            with urllib.request.urlopen(base + "docs/00-introduction.html", timeout=5) as response:
                body = response.read().decode("utf-8")
                self.assertEqual(response.status, 200)
                self.assertIn("A Friend in the Dark", body)
            with urllib.request.urlopen(base + "assets/style.css", timeout=5) as response:
                self.assertEqual(response.status, 200)
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)


class MarkdownTests(unittest.TestCase):
    def test_heading_and_inline_formatting(self) -> None:
        rendered = build_site.render_markdown("# Hello\n\nA **bold** and *soft* idea.")
        self.assertIn('<h1 id="hello">Hello</h1>', rendered)
        self.assertIn("<strong>bold</strong>", rendered)
        self.assertIn("<em>soft</em>", rendered)

    def test_links_are_rewritten(self) -> None:
        rendered = build_site.render_markdown("See [the next lesson](01-next.md).")
        self.assertIn('href="01-next.html"', rendered)
        self.assertNotIn(".md", rendered)

    def test_code_is_escaped(self) -> None:
        rendered = build_site.render_markdown("```html\n<script>alert(1)</script>\n```")
        self.assertIn("&lt;script&gt;", rendered)
        self.assertNotIn("<script>", rendered)

    def test_task_list(self) -> None:
        rendered = build_site.render_markdown("- [ ] Check the Moon\n- [x] Pack a red light")
        self.assertEqual(rendered.count('class="task"'), 2)
        self.assertIn("Check the Moon", rendered)

    def test_table(self) -> None:
        rendered = build_site.render_markdown("| A | B |\n| --- | --- |\n| 1 | 2 |")
        self.assertIn("<table>", rendered)
        self.assertIn("<th>A</th>", rendered)
        self.assertIn("<td>2</td>", rendered)

    def test_blockquote(self) -> None:
        rendered = build_site.render_markdown("> Check the source.\n> Then write it down.")
        self.assertIn("<blockquote>", rendered)
        self.assertIn("Check the source.", rendered)

    def test_link_urls_keep_underscores(self) -> None:
        rendered = build_site.render_inline("See [catalog](https://example.com/a_b_c) now.")
        self.assertIn('href="https://example.com/a_b_c"', rendered)
        self.assertNotIn("<em>", rendered)

    def test_link_label_with_code(self) -> None:
        rendered = build_site.render_inline("Use [`tools/build_site.py`](tools/build_site.py).")
        self.assertIn("<code>tools/build_site.py</code>", rendered)
        self.assertIn('href="tools/build_site.py"', rendered)


class PolicyTests(unittest.TestCase):
    def test_license(self) -> None:
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertTrue(license_text.startswith("MIT License"))
        self.assertIn("Copyright (c) 2026 Asdale Dynamics, LLC", license_text.splitlines())

    def test_readme_credits_publisher(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("Asdale Dynamics, LLC", readme)
        self.assertIn("MIT License", readme)

    def test_no_github_workflows(self) -> None:
        self.assertFalse((ROOT / ".github" / "workflows").exists())

    def test_no_obvious_secrets(self) -> None:
        patterns = [
            re.compile(r"sk-[A-Za-z0-9]{20,}"),
            re.compile(r"ghp_[A-Za-z0-9]{20,}"),
            re.compile(r"AKIA[0-9A-Z]{16}"),
            re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
        ]
        for path in ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts:
                continue
            if path.suffix.lower() in {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip"}:
                continue
            try:
                text = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            for pattern in patterns:
                self.assertIsNone(pattern.search(text), "possible secret in %s" % path)

    def test_manual_has_substantive_content(self) -> None:
        word_count = 0
        for path in list(DOCS.glob("*.md")) + list(CHECKLISTS.glob("*.md")):
            word_count += len(path.read_text(encoding="utf-8").split())
        self.assertGreater(word_count, 8000, "manual should be substantive")
        self.assertGreaterEqual(len(list(DOCS.glob("*.md"))), 9)
        self.assertGreaterEqual(len(list(CHECKLISTS.glob("*.md"))), 6)

    def test_required_topics_are_covered(self) -> None:
        required = {
            "session planning": DOCS / "02-planning-a-session.md",
            "object identification": DOCS / "03-finding-and-identifying-objects.md",
            "astrophotography": DOCS / "04-astrophotography-basics.md",
            "observation log": DOCS / "05-keeping-an-observation-log.md",
            "source verification": DOCS / "06-verifying-astronomy-claims.md",
        }
        for topic, path in required.items():
            self.assertTrue(path.is_file(), "missing lesson for %s" % topic)
            self.assertGreater(len(path.read_text(encoding="utf-8")), 1500, "thin lesson for %s" % topic)

    def test_readme_and_manual_links_resolve(self) -> None:
        files = [ROOT / "README.md"] + list(DOCS.glob("*.md")) + list(CHECKLISTS.glob("*.md"))
        for path in files:
            text = path.read_text(encoding="utf-8")
            for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
                url = match.group(1)
                if url.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                target = (path.parent / url.split("#")[0]).resolve()
                self.assertTrue(target.exists(), "%s links to missing %s" % (path, url))

    def test_no_trailing_whitespace_in_sources(self) -> None:
        files = list(DOCS.glob("*.md")) + list(CHECKLISTS.glob("*.md")) + [ROOT / "README.md", ROOT / "STATUS.md", ROOT / "tools" / "build_site.py", ROOT / "tests" / "test_site.py"]
        for path in files:
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
                self.assertEqual(line, line.rstrip(), "trailing whitespace in %s:%d" % (path, number))


if __name__ == "__main__":
    unittest.main()
