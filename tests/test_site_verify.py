"""site/verify.html accepts a genuine, current badge and rejects every other.

The page runs in a real browser (Playwright, driven from Node) with the network
replaced: the badge, its signature and GitHub's account and signing-key lists are
served by the test. Badges are signed here with ssh-keygen, the same tool and
format a badge issuer uses. Skips when Node, Playwright or ssh-keygen is missing,
except where REQUIRE_BROWSER_TESTS is set (GitHub CI sets it): there a missing
tool fails, so a change to verify.html cannot merge untested. BROWSER_CHANNEL
(for example "chrome") launches an installed browser instead of Playwright's own.
"""

from __future__ import annotations

import base64
import json
import os
import re
import shutil
import subprocess
from datetime import UTC, datetime, timedelta
from pathlib import Path

import pytest

PAGE = Path(__file__).resolve().parent.parent / "site" / "verify.html"
CLAIM_URL = "https://raw.githubusercontent.com/octo-cat/app/badges/badge.json"
API = "https://api.github.com/users/octo-cat"
KEYS_URL = API + "/ssh_signing_keys"
RAW = "https://raw.githubusercontent.com"
NO_DATES = "the badge has no valid issue and expiry dates"

HARNESS = r"""
let pw;
try { pw = require('playwright'); } catch (e) { pw = require('playwright-core'); }
const { chromium } = pw;
const [page_url, routes_file, fill_file] = process.argv.slice(2);
const fs = require('fs');
const routes = JSON.parse(fs.readFileSync(routes_file, 'utf8'));
const fill = JSON.parse(fs.readFileSync(fill_file, 'utf8'));
(async () => {
  const browser = await chromium.launch(
    process.env.BROWSER_CHANNEL ? { channel: process.env.BROWSER_CHANNEL } : {});
  const page = await browser.newPage();
  const cors = { 'access-control-allow-origin': '*' };
  await page.route(/^https:\/\//, (route) => {
    const r = routes[route.request().url()];
    return r === undefined
      ? route.fulfill({ status: 404, body: 'not found', headers: cors })
      : route.fulfill({ status: r[0], body: r[1], headers: cors });
  });
  await page.goto(page_url);
  if (Object.keys(fill).length) {
    for (const [id, v] of Object.entries(fill)) {
      if (id === 'key') await page.locator('details.more summary').click();
      await page.fill('#' + id, v);
    }
    await page.click('#check');
  }
  await page.waitForFunction(() => {
    const t = document.getElementById('r-title').textContent;
    return t && t !== 'Checking…';
  }, null, { timeout: 15000 });
  const out = await page.evaluate(() => ({
    title: document.getElementById('r-title').textContent,
    state: document.getElementById('result').className,
    problems: [...document.querySelectorAll('#r-problems li')].map((li) => li.textContent),
    details: Object.fromEntries([...document.querySelectorAll('#r-details tr')]
      .map((tr) => [tr.cells[0].textContent, tr.cells[1].textContent])),
  }));
  console.log(JSON.stringify(out));
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
"""


def _playwright() -> bool:
    if not shutil.which("node"):
        return False
    for module in ("playwright", "playwright-core"):
        probe = ["node", "-e", f"require.resolve('{module}')"]
        if subprocess.run(probe, capture_output=True).returncode == 0:
            return True
    return False


READY = _playwright() and bool(shutil.which("ssh-keygen"))
WHY = "needs node with playwright (or playwright-core), and ssh-keygen"
if not READY and os.environ.get("REQUIRE_BROWSER_TESTS"):
    raise RuntimeError(f"REQUIRE_BROWSER_TESTS is set, but the verify-page tests cannot run: {WHY}")
pytestmark = pytest.mark.skipif(not READY, reason=WHY)


@pytest.fixture(scope="module")
def keys(tmp_path_factory):
    d = tmp_path_factory.mktemp("keys")
    out = {}
    for name in ("issuer", "other"):
        cmd = ["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", name, "-f", str(d / name)]
        subprocess.run(cmd, check=True)
        out[name] = (d / name, (d / f"{name}.pub").read_text().strip())
    return out


def _iso(dt: datetime) -> str:
    return dt.replace(microsecond=0).isoformat().replace("+00:00", "Z")


def _claim(**over) -> bytes:
    now = datetime.now(UTC)
    claim = {
        "schema": 1,
        "type": "assurance-badge",
        "product": "app",
        "risk_tier": "R2",
        "commit": "a" * 40,
        "branch": "main",
        "recommendation": "RECOMMEND WITH CONDITIONS",
        "coverage": "9/15 (60%)",
        "kit_version": "1.0.0",
        "run_id": "r",
        "evidence": {"manifest_sha256": "b" * 64, "manifest_signer": "release key"},
        "issued_at": _iso(now - timedelta(days=1)),
        "expires_at": _iso(now + timedelta(days=29)),
        "expiry_reason": "30 days after issue",
        "issuer": {"github": "octo-cat", "github_id": 42},
        "note": "n",
    }
    claim.update(over)
    return (json.dumps(claim, indent=1, sort_keys=True) + "\n").encode()


def _sign(tmp_path: Path, key: Path, body: bytes, namespace: str = "assurance-badge") -> str:
    f = tmp_path / "badge.json"
    f.write_bytes(body)
    (tmp_path / "badge.json.sig").unlink(missing_ok=True)
    cmd = ["ssh-keygen", "-Y", "sign", "-q", "-n", namespace, "-f", str(key), str(f)]
    subprocess.run(cmd, check=True)
    return (tmp_path / "badge.json.sig").read_text()


def _check(tmp_path, body, sig, github_keys, url=CLAIM_URL, fill=None, extra=None, hash_=""):
    listed = [{"id": n, "key": k, "title": "t"} for n, k in enumerate(github_keys)]
    routes = {
        CLAIM_URL: [200, body.decode()],
        CLAIM_URL + ".sig": [200, sig],
        KEYS_URL: [200, json.dumps(listed)],
        API: [200, json.dumps({"login": "octo-cat", "id": 42})],
        **(extra or {}),
    }
    (tmp_path / "routes.json").write_text(json.dumps(routes))
    (tmp_path / "fill.json").write_text(json.dumps(fill or {}))
    (tmp_path / "harness.js").write_text(HARNESS)
    page = PAGE.as_uri() + ("" if fill else "#claim=" + url + hash_)
    args = [str(tmp_path / "harness.js"), page, str(tmp_path / "routes.json")]
    args.append(str(tmp_path / "fill.json"))
    r = subprocess.run(["node", *args], capture_output=True, text=True, timeout=60)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


def _signed(tmp_path, keys, **over):
    key, pub = keys["issuer"]
    body = _claim(**over)
    return body, _sign(tmp_path, key, body), pub


def test_a_genuine_current_badge_is_valid(tmp_path, keys):
    body, sig, pub = _signed(tmp_path, keys)
    out = _check(tmp_path, body, sig, [pub])
    assert out["title"] == "Valid badge, signed by @octo-cat" and out["problems"] == []
    assert out["state"] == "result ok"
    assert out["details"]["Recommendation"] == "RECOMMEND WITH CONDITIONS"
    assert out["details"]["Published in"] == "octo-cat/app"
    signer = out["details"]["Signed by"]
    assert signer.startswith("a signing key GitHub lists for @octo-cat (SHA256:")


@pytest.mark.parametrize("words", ["RECOMMEND", "RECOMMEND WITH CONDITIONS", "BLOCK"])
def test_every_release_decision_of_the_policy_is_accepted(tmp_path, keys, words):
    """The words of methodology/decision-policy.md; the page once knew two by other names."""
    policy = PAGE.parent.parent / "methodology" / "decision-policy.md"
    assert f"**{words}:**" in policy.read_text()
    body, sig, pub = _signed(tmp_path, keys, recommendation=words)
    out = _check(tmp_path, body, sig, [pub])
    assert out["state"] == "result ok" and out["details"]["Recommendation"] == words


def test_a_changed_badge_does_not_hold_and_shows_nothing_from_it(tmp_path, keys):
    _, sig, pub = _signed(tmp_path, keys)
    out = _check(tmp_path, _claim(recommendation="RELEASE"), sig, [pub])
    assert out["title"] == "This badge does not hold" and out["details"] == {}
    assert out["problems"][0].startswith("the signature does not match the badge")


def test_a_badge_signed_by_a_key_the_account_does_not_list_does_not_hold(tmp_path, keys):
    key, _ = keys["other"]
    body = _claim()
    out = _check(tmp_path, body, _sign(tmp_path, key, body), [keys["issuer"][1]])
    assert out["problems"][0] == "the signing key is not one of the keys trusted for this issuer"


def test_a_signature_made_for_something_else_does_not_hold(tmp_path, keys):
    key, pub = keys["issuer"]
    body = _claim()
    out = _check(tmp_path, body, _sign(tmp_path, key, body, namespace="git"), [pub])
    assert out["problems"][0] == "the signature was made for something other than a badge"


def test_a_signature_with_trailing_data_is_refused(tmp_path, keys):
    body, sig, pub = _signed(tmp_path, keys)
    raw = base64.b64decode(re.sub(r"-----[^-]+-----|\s", "", sig)) + b"\0"
    bad = "-----BEGIN SSH SIGNATURE-----\n" + base64.b64encode(raw).decode()
    out = _check(tmp_path, body, bad + "\n-----END SSH SIGNATURE-----\n", [pub])
    assert out["problems"] == ["the signature file has trailing data"]


def test_an_expired_badge_says_so(tmp_path, keys):
    now = datetime.now(UTC)
    old = {
        "issued_at": _iso(now - timedelta(days=40)),
        "expires_at": _iso(now - timedelta(days=10)),
    }
    body, sig, pub = _signed(tmp_path, keys, **old)
    out = _check(tmp_path, body, sig, [pub])
    assert out["title"] == "Expired badge"
    assert out["problems"][0].startswith("the badge expired on ")


@pytest.mark.parametrize(
    "over,problem",
    [
        ({"expires_at": "+200d"}, "the badge claims to last more than 90 days"),
        ({"issued_at": "+2d", "expires_at": "+20d"}, "the badge is dated in the future"),
        ({"expires_at": "2027-01-01T00:00:00"}, "the badge has no valid issue and expiry dates"),
        ({"expires_at": 1893456000}, "the badge has no valid issue and expiry dates"),
        # A date of the right shape that is not a real moment must not read as "never expires".
        ({"issued_at": "2025-01-01T00:00:00Z", "expires_at": "2025-06-30T23:59:60Z"}, NO_DATES),
        ({"issued_at": "2026-13-01T00:00:00Z", "expires_at": "2099-01-01T00:00:00Z"}, NO_DATES),
        ({"expires_at": "2099-02-30T00:00:00Z"}, NO_DATES),
        ({"recommendation": None}, "the badge does not name a product, a commit"),
        ({"evidence": {}}, "the badge does not name a product, a commit"),
        ({"schema": 2}, "this is not an assurance badge this page understands"),
    ],
)
def test_a_signed_claim_that_breaks_the_rules_does_not_hold(tmp_path, keys, over, problem):
    now = datetime.now(UTC)
    for k, v in over.items():
        if isinstance(v, str) and v.startswith("+"):
            over[k] = _iso(now + timedelta(days=int(v[1:-1])))
    body, sig, pub = _signed(tmp_path, keys, **over)
    out = _check(tmp_path, body, sig, [pub])
    assert out["title"] == "This badge does not hold", out
    assert out["problems"][0].startswith(problem)


def test_an_account_whose_id_changed_does_not_hold(tmp_path, keys):
    """A login given up and taken by someone else has another id."""
    body, sig, pub = _signed(tmp_path, keys)
    other = {API: [200, json.dumps({"login": "octo-cat", "id": 99})]}
    out = _check(tmp_path, body, sig, [pub], extra=other)
    assert out["title"] == "Could not check this badge" and "id changed" in out["problems"][0]


def test_a_badge_published_by_another_account_is_flagged(tmp_path, keys):
    body, sig, pub = _signed(tmp_path, keys)
    url = "https://raw.githubusercontent.com/acme/bank/main/badge.json"
    extra = {url: [200, body.decode()], url + ".sig": [200, sig]}
    out = _check(tmp_path, body, sig, [pub], url=url, extra=extra)
    assert out["state"] == "result stale" and "published in acme/bank" in out["problems"][0]


def test_an_expected_signer_named_by_the_link_does_not_silence_the_flag(tmp_path, keys):
    """Whoever writes the badge link also writes its `issuer`, so it cannot vouch for itself."""
    body, sig, pub = _signed(tmp_path, keys)
    url = "https://raw.githubusercontent.com/acme/bank/main/badge.json"
    extra = {url: [200, body.decode()], url + ".sig": [200, sig]}
    out = _check(tmp_path, body, sig, [pub], url=url, extra=extra, hash_="&issuer=octo-cat")
    assert out["state"] == "result stale" and "published in acme/bank" in out["problems"][0]
    assert "not typed by you" in out["problems"][0]


def test_an_expected_signer_the_reader_typed_settles_who_vouches(tmp_path, keys):
    body, sig, pub = _signed(tmp_path, keys)
    url = "https://raw.githubusercontent.com/acme/bank/main/badge.json"
    extra = {url: [200, body.decode()], url + ".sig": [200, sig]}
    fill = {"url": url, "issuer": "octo-cat"}
    out = _check(tmp_path, body, sig, [pub], extra=extra, fill=fill)
    assert out["state"] == "result ok" and out["problems"] == []


def test_the_expected_signer_must_match(tmp_path, keys):
    body, sig, pub = _signed(tmp_path, keys)
    out = _check(tmp_path, body, sig, [pub], hash_="&issuer=acme")
    assert out["title"] == "This badge does not hold"
    assert out["problems"][0].startswith("you expected a badge signed by @acme")


def test_a_pasted_key_can_be_trusted_instead(tmp_path, keys):
    body, sig, pub = _signed(tmp_path, keys, issuer={})
    out = _check(tmp_path, body, sig, [], fill={"url": CLAIM_URL, "key": pub})
    assert out["title"] == "Valid badge, signed by the key you provided"


def test_a_badge_that_names_no_account_cannot_be_checked_without_a_key(tmp_path, keys):
    body, sig, pub = _signed(tmp_path, keys, issuer={})
    out = _check(tmp_path, body, sig, [pub])
    assert out["title"] == "Could not check this badge"
    assert "names no GitHub account" in out["problems"][0]


def test_rate_limits_and_bad_addresses_are_explained(tmp_path, keys):
    body, sig, pub = _signed(tmp_path, keys)
    out = _check(tmp_path, body, sig, [pub], extra={KEYS_URL: [403, "{}"]})
    assert "60 requests an hour" in out["problems"][0]
    out = _check(tmp_path, body, sig, [pub], url=CLAIM_URL + "?x=1")
    assert out["problems"] == ["use the badge address without a query or fragment"]
    out = _check(tmp_path, body, sig, [pub], url="https://example.com/o/r/b/badge.json")
    assert out["problems"] == ["this page reads badges published on raw.githubusercontent.com"]
    out = _check(tmp_path, body, sig, [pub], extra={CLAIM_URL: [200, "[1]"]})
    assert out["problems"] == ["the badge file is not a badge"]
    out = _check(tmp_path, body, sig, [pub], extra={KEYS_URL: [200, '{"message": "x"}']})
    assert out["problems"] == ["GitHub did not send a list of signing keys for @octo-cat"]


@pytest.mark.parametrize(
    "url,problem",
    [
        (RAW.replace(".com", ".com:8443") + "/o/r/b/badge.json", "this page reads badges"),
        (RAW.replace("//", "//u:p" + "@") + "/o/r/b/badge.json", "this page reads badges"),
        (RAW + "/o_x/r/b/badge.json", "the address does not name"),
        (RAW + "/o/r%20x/b/badge.json", "the address does not name"),
    ],
)
def test_an_address_github_would_not_serve_is_refused(tmp_path, keys, url, problem):
    body, sig, pub = _signed(tmp_path, keys)
    out = _check(tmp_path, body, sig, [pub], url=url)
    assert out["title"] == "Could not check this badge" and out["problems"][0].startswith(problem)
