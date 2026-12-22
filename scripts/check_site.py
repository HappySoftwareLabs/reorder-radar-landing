#!/usr/bin/env python3
"""Check the static site for broken internal links (stdlib only).

Fails when:
  - an internal href/src/poster in any .html file points at a file that is not
    in the repo, or
  - a <loc> in sitemap.xml maps to no file, or
  - a same-page "#fragment" link (such as the skip link) names no id on
    that page, or
  - the served set is wrong. Coolify's static build pack copies the whole
    build context into nginx, so .dockerignore is an allowlist of what is
    public. A page link that points at a dropped file fails, as
    does any internal file (Markdown, scripts, dot-directories) that would
    be served, or a dropped nginx.conf (Coolify COPYs it from the context).

Paths resolve the way the live nginx does: "/faq/" -> faq/index.html,
"/terms" -> terms, terms.html or terms/index.html. Absolute links to the
site's own host (https://radar.happy.software/...) count as internal.
External http(s), mailto:, tel:, data: and javascript: links are skipped.

Usage: python3 scripts/check_site.py [ROOT]
"""

from __future__ import annotations

import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

SITE_HOST = "radar.happy.software"
SKIP_SCHEMES = {"mailto", "tel", "data", "javascript"}
SKIP_DIRS = {".git", ".claude", ".impeccable", "node_modules", "graphify-out"}

# Files that may be public. Anything else that .dockerignore lets through is a
# leak: CLAUDE.md, Makefile, scripts/, docs/, .github/ and the like.
WEB_SUFFIXES = {
    ".html", ".css", ".js", ".svg", ".png", ".jpg", ".jpeg", ".webp", ".gif",
    ".ico", ".woff", ".woff2", ".txt", ".xml", ".webmanifest", ".pdf",
    ".mp4", ".webm", ".vtt",
}
INTERNAL_DIRS = {"scripts", "docs"}
COOLIFY_CONTEXT_FILES = {"nginx.conf"}  # read by Coolify's generated Dockerfile


class LinkCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[tuple[int, str]] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name in ("href", "src", "poster") and value is not None:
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


def parse_dockerignore(text: str) -> list[tuple[bool, re.Pattern[str]]]:
    """Return (re_include, regex) pairs in file order, Docker's last-match-wins."""
    patterns = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        negate = line.startswith("!")
        glob = line.lstrip("!").strip().strip("/")
        regex = ""
        i = 0
        while i < len(glob):
            if glob.startswith("**/", i):
                regex += "(?:.*/)?"
                i += 3
            elif glob.startswith("**", i):
                regex += ".*"
                i += 2
            elif glob[i] == "*":
                regex += "[^/]*"
                i += 1
            elif glob[i] == "?":
                regex += "[^/]"
                i += 1
            else:
                regex += re.escape(glob[i])
                i += 1
        patterns.append((negate, re.compile(regex + r"\Z")))
    return patterns


def is_served(rel: str, patterns: list[tuple[bool, re.Pattern[str]]]) -> bool:
    """True when Docker would keep `rel` in the build context.

    Like Docker, a pattern that matches a parent directory applies to
    everything under it, and the last matching pattern wins.
    """
    parts = rel.split("/")
    candidates = ["/".join(parts[: n + 1]) for n in range(len(parts))]
    excluded = False
    for negate, regex in patterns:
        if any(regex.match(c) for c in candidates):
            excluded = not negate
    return not excluded


def _is_internal(rel: str) -> bool:
    parts = rel.split("/")
    if any(part.startswith(".") for part in parts):
        return True
    if parts[0] in INTERNAL_DIRS:
        return True
    return Path(rel).suffix.lower() not in WEB_SUFFIXES


def check_served(root: Path) -> list[str]:
    ignore = root / ".dockerignore"
    if not ignore.is_file():
        return [".dockerignore: missing; without it Coolify serves the whole repo"]
    patterns = parse_dockerignore(ignore.read_text(encoding="utf-8"))
    errors: list[str] = []
    for name in sorted(COOLIFY_CONTEXT_FILES):
        if not is_served(name, patterns):
            errors.append(f".dockerignore: drops {name}, which Coolify's build COPYs; add !{name}")
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root).as_posix()
        if not path.is_file() or rel.split("/")[0] == ".git":
            continue
        if is_served(rel, patterns) and _is_internal(rel):
            errors.append(f"{rel}: would be served publicly; keep it out of .dockerignore's allowlist")
    for html_file in sorted(root.rglob("*.html")):
        page = html_file.relative_to(root).as_posix()
        if SKIP_DIRS.intersection(html_file.relative_to(root).parts) or not is_served(page, patterns):
            continue
        collector = LinkCollector()
        collector.feed(html_file.read_text(encoding="utf-8"))
        for line, url in collector.links:
            path = internal_path(url)
            if not path:
                continue
            target = resolve(root, html_file.parent, path)
            if target is None:
                continue  # check_html reports missing files
            rel = target.relative_to(root).as_posix()
            if not is_served(rel, patterns):
                errors.append(f"{page}:{line}: links {rel}, which is not served (add it to .dockerignore)")
    return errors


def main(argv: list[str]) -> int:
    root = Path(argv[1] if len(argv) > 1 else Path(__file__).resolve().parent.parent).resolve()
    html_errors, links = check_html(root)
    map_errors, locs = check_sitemap(root)
    errors = html_errors + map_errors + check_served(root)
    for error in errors:
        print(f"FAIL {error}", file=sys.stderr)
    if errors:
        print(f"check_site: {len(errors)} problem(s)", file=sys.stderr)
        return 1
    print(f"check_site: OK ({links} internal links, {locs} sitemap URLs)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
