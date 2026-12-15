"""The site has one public address, and every page, the sitemap and the repository agree on it."""

from __future__ import annotations

import os
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
ORIGIN = "https://codeassurance.dev"
INDEXED = {"index.html": "/", "agent-controls-guide.html": "/agent-controls-guide.html",
           "banking-assistant.html": "/banking-assistant.html",
           "frameworks-map.html": "/frameworks-map.html"}
LINKING_FILES = ["README.md", "CITATION.cff", "handbook/smart-home-oven.md",
                 "controls/agent-controls.md"]


class Addresses(HTMLParser):
    """Collect a page's canonical links and og:url values the way a browser reads them."""

    def __init__(self) -> None:
        super().__init__()
        self.canonical: list[str | None] = []
        self.og_url: list[str | None] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        if tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
            self.canonical.append(a.get("href"))
        if tag == "meta" and (a.get("property") or "").lower() == "og:url":
            self.og_url.append(a.get("content"))


def addresses(html: str) -> tuple[list[str | None], list[str | None]]:
    parser = Addresses()
    parser.feed(html)
    return parser.canonical, parser.og_url


def disallowed(robots: str) -> list[str]:
    """Paths a robots file blocks; an empty ``Disallow:`` blocks nothing."""
    values = (re.match(r"(?i)\s*disallow\s*:(.*)", line) for line in robots.splitlines())
    return [v for v in (m.group(1).split("#")[0].strip() for m in values if m) if v]


def test_indexed_pages_name_their_own_address():
    for name, path in INDEXED.items():
        # Exactly one of each: a second, different canonical would make the address ambiguous.
        assert addresses((SITE / name).read_text(encoding="utf-8")) == (
            [ORIGIN + path], [ORIGIN + path]), name


def test_duplicate_addresses_are_seen_however_they_are_quoted():
    page = (SITE / "index.html").read_text(encoding="utf-8")
    extra = ("<link rel='canonical' href='https://wrong.example/'>"
             "<META content=https://wrong.example/ property='og:url'>")
    canonical, og_url = addresses(page + extra)
    assert canonical == [ORIGIN + "/", "https://wrong.example/"]
    assert og_url == [ORIGIN + "/", "https://wrong.example/"]


def test_only_a_disallow_with_a_path_blocks():
    assert disallowed("User-agent: *\nDisallow:\nSitemap: x\n") == []
    assert disallowed("Disallow: # nothing\nAllow: /\n") == []
    assert disallowed("User-agent: *\n disallow : /private # why\n") == ["/private"]


def test_not_found_page_is_not_indexed():
    text = (SITE / "404.html").read_text(encoding="utf-8")
    assert 'content="noindex"' in text and addresses(text) == ([], [])


def test_sitemap_lists_exactly_the_indexed_pages():
    locs = re.findall(r"<loc>([^<]+)</loc>", (SITE / "sitemap.xml").read_text(encoding="utf-8"))
    assert sorted(locs) == sorted(ORIGIN + path for path in INDEXED.values())
    robots = (SITE / "robots.txt").read_text(encoding="utf-8")
    assert f"Sitemap: {ORIGIN}/sitemap.xml" in robots
    # The site has nothing to hide from crawlers; a Disallow would drop pages from search.
    assert disallowed(robots) == []


def text_files() -> list[Path]:
    """Every file in the repository that reads as text, so a new page or document is covered.

    Walks the folder, not git's index: the checks also run on a published snapshot that is not
    a git checkout. Hidden folders and caches are skipped.
    """
    files = []
    for folder, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = [d for d in dirnames
                       if not d.startswith(".") and d not in ("__pycache__", "node_modules")]
        for name in filenames:
            path = Path(folder) / name
            if path == Path(__file__).resolve():
                continue
            try:
                path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            files.append(path)
    return files


def old_address_hits(files: list[Path]) -> list[Path]:
    return [f for f in files if "vercel.app" in f.read_text(encoding="utf-8")]


def test_no_link_to_the_old_deployment_address(tmp_path):
    files = text_files()
    assert SITE / "index.html" in files and ROOT / "README.md" in files
    assert old_address_hits(files) == []
    # The check can fail: a file that names the old address is reported.
    planted = tmp_path / "page.html"
    planted.write_text('<a href="https://example.vercel.app/">old</a>', encoding="utf-8")
    assert old_address_hits([planted]) == [planted]


def test_repository_links_use_the_site_address():
    for name in LINKING_FILES:
        assert ORIGIN in (ROOT / name).read_text(encoding="utf-8"), name
