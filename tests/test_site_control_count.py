"""The landing page states how many controls the catalogue holds, and the number is the real one."""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAYERS = ("zero", "one", "two", "three", "four", "five", "six", "seven")


def catalogue() -> list[dict]:
    data = json.loads((ROOT / "catalogue" / "controls.json").read_text(encoding="utf-8"))
    return data["controls"] if isinstance(data, dict) else data


def test_landing_page_states_the_catalogue_count():
    html = (ROOT / "site" / "index.html").read_text(encoding="utf-8")
    pattern = r'<strong id="control-count">(\d+) controls</strong> across (\w+) layers'
    stated = re.findall(pattern, html)
    assert len(stated) == 1, "the landing page states the control count exactly once"
    count, layers = stated[0]
    controls = catalogue()
    assert int(count) == len(controls), (
        f"site/index.html says {count} controls; catalogue/controls.json holds {len(controls)}"
    )
    assert layers == LAYERS[len({c["id"].split("-")[0] for c in controls})]
