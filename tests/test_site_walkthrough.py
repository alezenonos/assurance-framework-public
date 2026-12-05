"""The guided walkthrough on the landing page, in a real browser.

The page must read without scripts (every step shown, no dead controls) and, with scripts,
its controls must do what they say. Needs node with playwright; skipped otherwise.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

PAGE = Path(__file__).resolve().parent.parent / "site" / "index.html"

HARNESS = r"""
const { chromium } = require('playwright');
const [page_url, js] = process.argv.slice(2);
(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ javaScriptEnabled: js === 'on', reducedMotion: 'reduce' });
  const page = await ctx.newPage();
  await page.clock.install();
  await page.route(/^https?:\/\//, (r) => r.abort());
  await page.goto(page_url);
  const shown = (sel) => page.locator('#demo ' + sel).first().isVisible();
  const out = { tiers: await shown('.tiers'), controls: await shown('.dctl'),
                panels: await page.locator('#demo .dp:visible').count() };
  if (js === 'on') {
    out.order = await page.evaluate(() => {
      const d = document.getElementById('demo');
      return !!(d.querySelector('.dctl').compareDocumentPosition(d.querySelector('.dstage'))
        & Node.DOCUMENT_POSITION_FOLLOWING);
    });
    const play = page.locator('#demo .dplay');
    out.pressed = await play.getAttribute('aria-pressed');
    await play.click(); out.playing = await play.textContent();
    const count = () => page.locator('#demo .dcount').textContent();
    await page.locator('#demo .dstage').hover();
    await page.clock.runFor(7500); out.hovered = await count();
    await page.mouse.move(0, 0);
    await page.clock.runFor(6000); out.early = await count();
    await page.clock.runFor(1000); out.advanced = await count();
    await play.click(); out.paused = await play.textContent();
    await page.locator('#demo .dnext').click();
    out.count = await count();
    await page.locator('#demo .dnav button').nth(2).click();
    const first = () => page.locator('#demo .lay b').first().textContent();
    out.atomic = await page.locator('#demo .lay').getAttribute('aria-atomic');
    out.high = await first();
    await page.locator('#demo .tiers button', { hasText: 'Critical' }).click();
    out.critical = await first();
    const at = await page.evaluate(() => [...document.querySelectorAll('#demo .dp')]
      .findIndex((p) => p.querySelector('.dfix')));
    await page.locator('#demo .dnav button').nth(at).click();
    await page.locator('#demo .dfix').click();
    out.last = await page.locator('#demo .dcount').textContent();
  }
  console.log(JSON.stringify(out));
  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
"""


def _playwright() -> bool:
    if not shutil.which("node"):
        return False
    probe = ["node", "-e", "require.resolve('playwright')"]
    return subprocess.run(probe, capture_output=True).returncode == 0


pytestmark = pytest.mark.skipif(not _playwright(), reason="needs node with playwright")


def _run(tmp_path, js: str) -> dict:
    (tmp_path / "harness.js").write_text(HARNESS)
    args = ["node", str(tmp_path / "harness.js"), PAGE.as_uri(), js]
    r = subprocess.run(args, capture_output=True, text=True, timeout=90)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout)


def test_without_scripts_every_step_reads_and_no_control_is_dead(tmp_path):
    out = _run(tmp_path, "off")
    assert out == {"tiers": False, "controls": False, "panels": 8}


def test_with_scripts_the_controls_do_what_they_say(tmp_path):
    out = _run(tmp_path, "on")
    assert out["panels"] == 1 and out["controls"] is True
    assert out["order"] is True, "the pause control must come before the content it pauses"
    assert out["pressed"] is None, "a button that changes its label must not also be a toggle"
    assert (out["playing"], out["paused"]) == ("Pause", "Play")
    assert out["hovered"] == "Step 1 of 8", "playback must wait while the pointer is on a panel"
    assert out["early"] == "Step 1 of 8", "a step must stay long enough to read"
    assert out["advanced"] == "Step 2 of 8"
    assert out["count"] == "Step 3 of 8"
    assert out["atomic"] == "true", "a tier change must be announced with its layer names"
    assert out["high"] != out["critical"]
    assert out["last"] == "Step 8 of 8"
