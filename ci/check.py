#!/usr/bin/env python3
"""Static sanity check for inducive-templates landing pages.

For every <vertical>-landing-page/index.html this verifies that:
  1. the HTML is well-formed (no unclosed or stray tags),
  2. every in-page anchor (href="#…") points to an id that exists,
  3. every local relative asset (e.g. href="styles.css", src="script.js")
     resolves to a real file next to the page.

stdlib only — no build step, no network. Exits non-zero on the first
problem so a red build is a real defect rather than tooling noise.
"""

import html.parser
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = sorted(ROOT.glob("*-landing-page/index.html")) or sorted(
    ROOT.glob("*/index.html")
)

VOID = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}

# Values that are never on-disk files, so we never try to resolve them.
NON_FILE = ("http://", "https://", "//", "data:", "tel:", "mailto:",
            "javascript:", "#")


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.hrefs = []
        self.srcs = []
        self.ids = set()
        self.stack = []
        self.errors = []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids.add(d["id"])
        if "href" in d:
            self.hrefs.append(d["href"])
        if "src" in d:
            self.srcs.append(d["src"])
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids.add(d["id"])
        if "href" in d:
            self.hrefs.append(d["href"])
        if "src" in d:
            self.srcs.append(d["src"])

    def handle_endtag(self, tag):
        if not self.stack:
            self.errors.append(f"stray </{tag}>")
            return
        if self.stack[-1] == tag:
            self.stack.pop()
        elif tag in self.stack:
            while self.stack and self.stack[-1] != tag:
                self.errors.append(f"unclosed <{self.stack.pop()}>")
            self.stack.pop()
        else:
            self.errors.append(f"stray </{tag}>")


def is_local_file(value):
    if not value:
        return False
    if value.startswith(NON_FILE):
        return False
    if value.startswith("/"):
        # Absolute site-root paths (e.g. /assets/fonts/…) are served from the
        # site root, not this repo, so they are not resolved here.
        return False
    return True


def main():
    if not PAGES:
        print("FAIL: no landing pages found under *-landing-page/index.html")
        return 1

    problems = []
    for page in PAGES:
        p = Page()
        p.feed(page.read_text(encoding="utf-8"))
        p.close()

        for e in p.errors:
            problems.append(f"{page}: {e}")
        for tag in p.stack:
            problems.append(f"{page}: unclosed <{tag}>")

        for h in p.hrefs:
            if h.startswith("#") and len(h) > 1 and h[1:] not in p.ids:
                problems.append(f"{page}: broken in-page anchor {h}")
            elif is_local_file(h) and not (page.parent / h).is_file():
                problems.append(f"{page}: missing local asset {h}")
        for s in p.srcs:
            if is_local_file(s) and not (page.parent / s).is_file():
                problems.append(f"{page}: missing local asset {s}")

    if problems:
        print(f"FAIL: {len(problems)} problem(s):")
        for pr in problems:
            print("  " + pr)
        return 1

    print(f"OK: {len(PAGES)} landing page(s) well-formed; anchors and local assets intact.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
