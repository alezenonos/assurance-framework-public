"""The site Vercel serves from site/: its security headers must match the pages they protect.

The Content-Security-Policy in site/vercel.json allows inline scripts by hash only. A page whose
script changes without its hash would silently lose that script in the browser, so these tests
fail first.
"""

from __future__ import annotations

import base64
import hashlib
import json
import re
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
PAGES = sorted(SITE.glob("*.html"))
SCRIPT = re.compile(r"<script([^>]*)>(.*?)</script>", re.S)


def _headers() -> dict[str, str]:
    rules = json.loads((SITE / "vercel.json").read_text(encoding="utf-8"))["headers"]
    everywhere = [r for r in rules if r["source"] == "/(.*)"]
    assert len(everywhere) == 1, "one header rule must cover every path"
    return {h["key"]: h["value"] for h in everywhere[0]["headers"]}


def _csp() -> dict[str, list[str]]:
    parts = [d.split() for d in _headers()["Content-Security-Policy"].split(";") if d.strip()]
    return {p[0]: p[1:] for p in parts}


def test_pages_exist():
    assert {p.name for p in PAGES} >= {"index.html", "agent-controls-guide.html", "404.html"}


def test_every_inline_script_is_allowed_by_hash():
    allowed = set(_csp()["script-src"])
    for page in PAGES:
        for attrs, body in SCRIPT.findall(page.read_text(encoding="utf-8")):
            assert "src=" not in attrs, f"{page.name}: external script, not allowed by the CSP"
            digest = base64.b64encode(hashlib.sha256(body.encode("utf-8")).digest()).decode()
            assert f"'sha256-{digest}'" in allowed, (
                f"{page.name}: inline script changed; put 'sha256-{digest}' in script-src "
                "in site/vercel.json"
            )


def test_no_stale_script_hashes():
    used = {
        "'sha256-" + base64.b64encode(hashlib.sha256(body.encode("utf-8")).digest()).decode() + "'"
        for page in PAGES
        for _, body in SCRIPT.findall(page.read_text(encoding="utf-8"))
    }
    assert set(_csp()["script-src"]) == used


def test_csp_is_restrictive():
    csp = _csp()
    assert csp["default-src"] == ["'none'"]
    assert not {"'unsafe-inline'", "'unsafe-eval'", "*", "https:"} & set(csp["script-src"])
    assert csp["frame-ancestors"] == ["'none'"]
    assert csp["base-uri"] == ["'none'"]
    assert csp["form-action"] == ["'none'"]


def test_pages_may_fetch_only_from_github():
    # verify.html reads a badge, its signature and the signer's keys from these hosts only.
    assert _csp()["connect-src"] == ["https://raw.githubusercontent.com", "https://api.github.com"]


def test_no_inline_event_handlers():
    # script-src without 'unsafe-inline' blocks on*= attributes, so one would be dead code.
    for page in PAGES:
        assert not re.search(r"<[^>]+\son[a-z]+\s*=", page.read_text(encoding="utf-8")), page.name


def test_other_security_headers():
    h = _headers()
    assert h["X-Content-Type-Options"] == "nosniff"
    assert h["X-Frame-Options"] == "DENY"
    assert h["Referrer-Policy"] == "strict-origin-when-cross-origin"
    assert "camera=()" in h["Permissions-Policy"]
    assert h["Cross-Origin-Opener-Policy"] == "same-origin"


def test_pages_load_nothing_from_third_parties():
    # Fonts are served from site/fonts, so a visit sends no request to another origin.
    csp = _csp()
    assert csp["style-src"] == ["'unsafe-inline'"]
    assert csp["font-src"] == ["'self'"]
    for page in PAGES:
        text = page.read_text(encoding="utf-8")
        rest = re.sub(r"http://www\.w3\.org/\S*", "", text)
        assert "http://" not in rest, f"{page.name}: plain-http reference"
        assert not re.search(r"<link[^>]+(stylesheet|preconnect|preload)", text), page.name
        assert not re.search(r"url\([\"']?https?:", text), f"{page.name}: remote url() in CSS"
        for font in re.findall(r'url\("(/fonts/[^"]+)"\)', text):
            assert (SITE / font.lstrip("/")).is_file(), f"{page.name}: {font} is missing"


# The release leak check scans fonts by name only (publishing/build_snapshot.py), so their
# bytes are pinned here: a font cannot change without a reviewed change to this list.
FONTS = {
    "inter-latin.woff2": "3100e775e8616cd2611beecfa23a4263d7037586789b43f035236a2e6fbd4c62",
    "inter-tight-latin.woff2": "77fefe8ca19b9f69b5284832c519e0493127c1f091f0a8936884be7721c4e618",
}


def test_fonts_are_the_pinned_files():
    folder = SITE / "fonts"
    found = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.iterdir()}
    found.pop("OFL.txt")
    assert found == FONTS


def test_fonts_ship_with_their_licence():
    fonts = sorted(p.name for p in (SITE / "fonts").glob("*.woff2"))
    licence = (SITE / "fonts" / "OFL.txt").read_text(encoding="utf-8")
    assert fonts and "SIL OPEN FONT LICENSE Version 1.1" in licence
    for name in fonts:
        assert name in licence, f"{name} has no copyright line in site/fonts/OFL.txt"


def test_not_found_page_offers_a_way_back():
    text = (SITE / "404.html").read_text(encoding="utf-8")
    assert 'href="/"' in text
    assert "<script" not in text
