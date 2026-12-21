#!/usr/bin/env python3
"""Check the static site for broken internal links (stdlib only).

Fails when:
  - an internal href/src in any .html file points at a file that is not
    in the repo, or
  - a <loc> in sitemap.xml maps to no file, or
  - a same-page "#fragment" link (such as the skip link) names no id on
    that page.

Paths resolve the way the live nginx does: "/faq/" -> faq/index.html,
"/terms" -> terms, terms.html or terms/index.html. Absolute links to the
site's own host (https://radar.happy.software/...) count as internal.
External http(s), mailto:, tel:, data: and javascript: links are skipped.

Usage: python3 scripts/check_site.py [ROOT]
"""

from __future__ import annotations

import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

SITE_HOST = "radar.happy.software"
SKIP_SCHEMES = {"mailto", "tel", "data", "javascript"}
SKIP_DIRS = {".git", ".claude", ".impeccable", "node_modules", "graphify-out"}


class LinkCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[tuple[int, str]] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src") and value is not None:
                self.links.append((self.getpos()[0], value.strip()))
            elif name == "id" and value:
                self.ids.add(value.strip())


def internal_path(url: str) -> str | None:
    """Return the path part of an internal URL, or None to skip it."""
    if not url or url.startswith("#"):
        return None
    parts = urlsplit(url)
    if parts.scheme in SKIP_SCHEMES:
        return None
    if parts.scheme or parts.netloc:
        if parts.scheme in ("http", "https", "") and parts.netloc == SITE_HOST:
            return parts.path or "/"
        return None  # external site
    return parts.path


def resolve(root: Path, base_dir: Path, path: str) -> Path | None:
    """Map a URL path to an existing file, or return None."""
    path = unquote(path)
    target = root / path.lstrip("/") if path.startswith("/") else base_dir / path
    try:
        target = target.resolve()
        target.relative_to(root)
    except (OSError, ValueError):
        return None  # escapes the repo
    if path.endswith("/"):
        candidates = [target / "index.html"]
    else:
        candidates = [
            target,
            target.with_name(target.name + ".html"),
            target / "index.html",
        ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def check_html(root: Path) -> tuple[list[str], int]:
    errors: list[str] = []
    checked = 0
    for html_file in sorted(root.rglob("*.html")):
        if SKIP_DIRS.intersection(html_file.relative_to(root).parts):
            continue
        collector = LinkCollector()
        collector.feed(html_file.read_text(encoding="utf-8"))
        rel = html_file.relative_to(root)
        for line, url in collector.links:
            if url.startswith("#") and len(url) > 1:
                checked += 1
                if unquote(url[1:]) not in collector.ids:
                    errors.append(f"{rel}:{line}: broken link {url!r} (no such id on this page)")
                continue
            path = internal_path(url)
            if path is None:
                continue
            checked += 1
            if path == "":  # "?query" or "#frag" only: same page
                continue
            if resolve(root, html_file.parent, path) is None:
                errors.append(f"{rel}:{line}: broken link {url!r} (no such file)")
    return errors, checked


def check_sitemap(root: Path) -> tuple[list[str], int]:
    sitemap = root / "sitemap.xml"
    if not sitemap.is_file():
        return [], 0
    errors: list[str] = []
    try:
        tree = ET.parse(sitemap)
    except ET.ParseError as exc:
        return [f"sitemap.xml: invalid XML: {exc}"], 0
    locs = [el.text.strip() for el in tree.iter() if el.tag.endswith("loc") and el.text]
    for loc in locs:
        parts = urlsplit(loc)
        if parts.netloc != SITE_HOST:
            errors.append(f"sitemap.xml: {loc!r} is not on {SITE_HOST}")
        elif resolve(root, root, parts.path or "/") is None:
            errors.append(f"sitemap.xml: {loc!r} maps to no file")
    return errors, len(locs)


def main(argv: list[str]) -> int:
    root = Path(argv[1] if len(argv) > 1 else Path(__file__).resolve().parent.parent).resolve()
    html_errors, links = check_html(root)
    map_errors, locs = check_sitemap(root)
    errors = html_errors + map_errors
    for error in errors:
        print(f"FAIL {error}", file=sys.stderr)
    if errors:
        print(f"check_site: {len(errors)} broken link(s)", file=sys.stderr)
        return 1
    print(f"check_site: OK ({links} internal links, {locs} sitemap URLs)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
