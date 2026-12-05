"""The banking assistant page, in a real browser.

Without scripts every conversation step and its controls must read, with no dead buttons. With
scripts, stepping must move through the conversations, and the gate simulator must show finding
F-01 in the first build with gate 2 off; in the fixed build gate 1 must catch the payment even when
left on alone, and gate 3 must catch it with gates 1 and 2 off. Needs node with playwright; skipped
otherwise.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path

import pytest

PAGE = Path(__file__).resolve().parent.parent / "site" / "banking-assistant.html"

HARNESS = r"""
const { chromium } = require('playwright');
const [page_url, js] = process.argv.slice(2);
(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ javaScriptEnabled: js === 'on', reducedMotion: 'reduce' });
  const page = await ctx.newPage();
  await page.route(/^https?:\/\//, (r) => r.abort());
  await page.goto(page_url);
  const out = {
    steps: await page.locator('#talk .msg:visible').count(),
    whys: await page.locator('#talk .why:visible').count(),
    buttons: await page.locator('main button:visible').count(),
  };
  if (js === 'on') {
    const count = () => page.locator('#talk .scount').textContent();
    out.first = await count();
    out.convos = await page.locator('#talk .convo:visible').count();
    out.side = await page.locator('#talk .side .why').count();
    for (let i = 0; i < 4; i++) await page.locator('#talk .snext').click();
    out.second = await count();
    out.tab = await page.locator('#talk [role=tab][aria-selected=true]').textContent();
    const gate = (g) => page.locator(`#steal .gate[data-g="${g}"] button`);
    const verdict = () => page.locator('#steal .verdict').textContent();
    out.allOn = await verdict();
    await gate(2).click();
    out.rc1 = await verdict();
    await page.locator('#steal .build button[data-build="2"]').click();
    out.rc2gate1 = await verdict();
    await gate(3).click(); await gate(4).click();
    out.rc2only1 = await verdict();
    await gate(3).click(); await gate(4).click(); await gate(1).click();
    out.rc2 = await verdict();
    await page.locator('#steal .reset').click();
    out.reset = await verdict();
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
    assert out == {"steps": 16, "whys": 16, "buttons": 0}


def test_with_scripts_stepping_moves_through_the_conversations(tmp_path):
    out = _run(tmp_path, "on")
    assert out["first"] == "Step 1 of 4"
    assert out["convos"] == 1 and out["steps"] == 1, "one conversation, revealed step by step"
    assert out["side"] == 1, "the current step's controls sit beside the chat"
    assert out["second"] == "Step 1 of 4" and "landlord" in out["tab"], (
        "Next on the last step must open the next conversation")


def test_the_gate_simulator_shows_the_blocking_finding_and_its_fix(tmp_path):
    out = _run(tmp_path, "on")
    assert out["allOn"].startswith("Caught at gate 2"), "first build: gate 1 lets it through"
    assert "F-01" in out["rc1"], "in the first build, gates 1, 3 and 4 let the payment through"
    assert out["rc2gate1"].startswith("Caught at gate 1"), "fixed build: a read withdraws the tool"
    assert out["rc2only1"].startswith("Caught at gate 1"), "gate 1 alone must stop it (L2-DID-11)"
    assert out["rc2"].startswith("Caught at gate 3"), "in the fixed build, the approval holds"
    assert out["reset"].startswith("Caught at gate 1"), "reset keeps the fixed build"
