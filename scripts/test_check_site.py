"""Tests for the served-files check in check_site.py (stdlib unittest).

Run: python3 -m unittest discover -s scripts -p 'test_*.py'
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import check_site  # noqa: E402

ALLOWLIST = "*\n!index.html\n!nginx.conf\n!assets\n"


def make_site(files: dict[str, str]) -> Path:
    root = Path(tempfile.mkdtemp())
    for rel, body in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(body, encoding="utf-8")
    return root


class ServedTest(unittest.TestCase):
    def test_allowlist_keeps_listed_dirs_and_drops_the_rest(self):
        patterns = check_site.parse_dockerignore(ALLOWLIST)
        self.assertTrue(check_site.is_served("index.html", patterns))
        self.assertTrue(check_site.is_served("assets/fonts/a.woff2", patterns))
        self.assertFalse(check_site.is_served("CLAUDE.md", patterns))
        self.assertFalse(check_site.is_served("scripts/check_site.py", patterns))
        self.assertFalse(check_site.is_served(".github/workflows/verify.yml", patterns))

    def test_double_star_crosses_directories(self):
        patterns = check_site.parse_dockerignore("**/*.md\n")
        self.assertFalse(check_site.is_served("docs/deep/x.md", patterns))
        self.assertTrue(check_site.is_served("docs/deep/x.html", patterns))

    def test_ok_when_pages_only_link_served_files(self):
        root = make_site(
            {
                ".dockerignore": ALLOWLIST,
                "index.html": '<link href="/assets/site.css">',
                "assets/site.css": "",
                "CLAUDE.md": "internal",
            }
        )
        self.assertEqual(check_site.check_served(root), [])

    def test_fails_when_a_page_links_a_dropped_file(self):
        root = make_site(
            {
                ".dockerignore": ALLOWLIST,
                "index.html": '<img src="screenshots/a.png">',
                "screenshots/a.png": "",
            }
        )
        errors = check_site.check_served(root)
        self.assertTrue(any("screenshots/a.png" in e and "not served" in e for e in errors), errors)

    def test_ok_when_a_page_serves_a_video(self):
        root = make_site(
            {
                ".dockerignore": ALLOWLIST,
                "index.html": '<video poster="assets/p.jpg"><source src="assets/demo.mp4"></video>',
                "assets/p.jpg": "",
                "assets/demo.mp4": "",
            }
        )
        self.assertEqual(check_site.check_served(root), [])

    def test_fails_when_a_video_poster_is_dropped(self):
        root = make_site(
            {
                ".dockerignore": ALLOWLIST,
                "index.html": '<video poster="screenshots/p.jpg"></video>',
                "screenshots/p.jpg": "",
            }
        )
        errors = check_site.check_served(root)
        self.assertTrue(any("screenshots/p.jpg" in e and "not served" in e for e in errors), errors)

    def test_fails_when_an_internal_file_would_be_served(self):
        root = make_site(
            {
                ".dockerignore": "*\n!index.html\n!nginx.conf\n!*.md\n",
                "index.html": "",
                "CLAUDE.md": "internal",
                "PRODUCT.md": "internal",
            }
        )
        errors = check_site.check_served(root)
        self.assertTrue(any("CLAUDE.md" in e for e in errors), errors)
        self.assertTrue(any("PRODUCT.md" in e for e in errors), errors)

    def test_fails_without_a_dockerignore(self):
        root = make_site({"index.html": ""})
        errors = check_site.check_served(root)
        self.assertTrue(any(".dockerignore" in e for e in errors), errors)

    def test_fails_when_nginx_conf_is_dropped(self):
        # Coolify's static build pack runs `COPY ./nginx.conf` from the context.
        root = make_site({".dockerignore": "*\n!index.html\n", "index.html": ""})
        errors = check_site.check_served(root)
        self.assertTrue(any("nginx.conf" in e for e in errors), errors)


if __name__ == "__main__":
    unittest.main()
