"""scripts/serve_site.py serves site/ as Vercel does: the vercel.json headers and the 404 page."""

import importlib.util
import threading
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("serve_site", ROOT / "scripts" / "serve_site.py")
serve_site = importlib.util.module_from_spec(spec)
spec.loader.exec_module(serve_site)


def test_vercel_headers_are_the_ones_vercel_json_sets():
    keys = [k for k, _ in serve_site.vercel_headers()]
    assert "Content-Security-Policy" in keys and "X-Frame-Options" in keys


def test_pages_carry_the_headers_and_a_missing_page_gets_the_404_page():
    server = ThreadingHTTPServer(("127.0.0.1", 0), serve_site.handler())
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_address[1]}"
    try:
        with urllib.request.urlopen(base + "/") as r:
            assert r.headers["X-Frame-Options"] == "DENY"
            assert "frame-ancestors" in r.headers["Content-Security-Policy"]
        with pytest.raises(urllib.error.HTTPError) as missing:
            urllib.request.urlopen(base + "/no-such-page")
        assert missing.value.code == 404 and missing.value.headers["Content-Security-Policy"]
        assert missing.value.read() == (serve_site.SITE / "404.html").read_bytes()
    finally:
        server.shutdown()
