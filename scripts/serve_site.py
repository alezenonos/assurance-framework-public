"""Serve site/ locally the way Vercel serves it, for the browser and accessibility checks.

    python3 scripts/serve_site.py [PORT]        # default 8765, bound to 127.0.0.1

Every response carries the headers site/vercel.json sets (Content-Security-Policy,
X-Frame-Options and the rest), and a missing page gets site/404.html with status 404, as on
Vercel. A plain `python3 -m http.server` sent neither, so the assessment reported the guide as
having no CSP, no framing protection and a dead-end not-found page, none of which is true of
the deployed site.
"""

from __future__ import annotations

import functools
import json
import sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"


def vercel_headers(site: Path = SITE) -> list[tuple[str, str]]:
    """Return the headers vercel.json sets for every path (its "/(.*)" rule)."""
    config = json.loads((site / "vercel.json").read_text(encoding="utf-8"))
    rules = [r for r in config.get("headers", []) if r.get("source") == "/(.*)"]
    return [(h["key"], h["value"]) for rule in rules for h in rule.get("headers", [])]


class Handler(SimpleHTTPRequestHandler):
    """A static file handler that adds the site's headers and serves its 404 page."""

    extra: list[tuple[str, str]] = []

    def end_headers(self) -> None:
        """Send the site's headers with every response, errors included."""
        for key, value in self.extra:
            self.send_header(key, value)
        super().end_headers()

    def send_error(self, code, message=None, explain=None):  # noqa: ANN001 - base signature
        """Answer a missing page with site/404.html, as Vercel does."""
        page = Path(self.directory) / "404.html"
        if code != 404 or not page.is_file():
            return super().send_error(code, message, explain)
        body = page.read_bytes()
        self.send_response(404)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)
        return None


def handler(site: Path = SITE):
    """Return a request handler for site/ with its vercel.json headers."""
    cls = type("SiteHandler", (Handler,), {"extra": vercel_headers(site)})
    return functools.partial(cls, directory=str(site))


def main(argv: list[str]) -> None:
    """Serve site/ on 127.0.0.1 until stopped."""
    port = int(argv[0]) if argv else 8765
    ThreadingHTTPServer(("127.0.0.1", port), handler()).serve_forever()


if __name__ == "__main__":
    main(sys.argv[1:])
