"""The site has one public address, and every page, the sitemap and the repository agree on it."""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
ORIGIN = "https://codeassurance.dev"
INDEXED = {"index.html": "/", "agent-controls-guide.html": "/agent-controls-guide.html"}
LINKING_FILES = ["README.md", "CITATION.cff", "handbook/smart-home-oven.md",
                 "controls/agent-controls.md"]


def test_indexed_pages_name_their_own_address():
    for name, path in INDEXED.items():
        text = (SITE / name).read_text(encoding="utf-8")
        assert f'<link rel="canonical" href="{ORIGIN}{path}">' in text, name
        assert f'<meta property="og:url" content="{ORIGIN}{path}">' in text, name


def test_not_found_page_is_not_indexed():
    text = (SITE / "404.html").read_text(encoding="utf-8")
    assert 'content="noindex"' in text and 'rel="canonical"' not in text


def test_sitemap_lists_exactly_the_indexed_pages():
    locs = re.findall(r"<loc>([^<]+)</loc>", (SITE / "sitemap.xml").read_text(encoding="utf-8"))
    assert sorted(locs) == sorted(ORIGIN + path for path in INDEXED.values())
    assert f"Sitemap: {ORIGIN}/sitemap.xml" in (SITE / "robots.txt").read_text(encoding="utf-8")


def test_no_link_to_the_old_deployment_address():
    files = [SITE / n for n in ("index.html", "agent-controls-guide.html", "404.html",
                                "sitemap.xml", "robots.txt")]
    files += [ROOT / n for n in LINKING_FILES]
    for file in files:
        assert "vercel.app" not in file.read_text(encoding="utf-8"), file.name


def test_repository_links_use_the_site_address():
    for name in LINKING_FILES:
        assert ORIGIN in (ROOT / name).read_text(encoding="utf-8"), name
