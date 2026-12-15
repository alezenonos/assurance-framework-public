"""Tests for scripts/render_maps.py, each on a small synthetic repository."""

from __future__ import annotations

import importlib.util
import json
import sys
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "scripts" / "render_maps.py"
_spec = importlib.util.spec_from_file_location("render_maps", SCRIPT)
maps = importlib.util.module_from_spec(_spec)
sys.modules["render_maps"] = maps
_spec.loader.exec_module(maps)

GLOSSARY = """# Glossary

| Layer | Name | Question |
|---|---|---|
| [L0](framework/L0-specification.md) | Specification | Have we agreed what correct means? |
| [L1](framework/L1-engineering.md) | Engineering | Is it built right? |
"""


def control(cid, layer, default="C", tiers=("OPTIONAL", "REQUIRED", "REQUIRED", "REQUIRED"),
            source="controls/README.md"):
    return {"id": cid, "name": f"Name of {cid}", "layer": layer, "default": default,
            "source": source, "tiers": dict(zip(("R1", "R2", "R3", "R4"), tiers, strict=True))}


CONTROLS = [control("L0-SEM-01", "L0"),
            control("L1-SEC-03", "L1", "D", ("REQUIRED",) * 4, "controls/agent-controls.md"),
            control("L1-FIT-09", "L1", "D", ("OPTIONAL",) * 3 + ("REQUIRED",))]
STANDARDS = [
    {"id": "std-a", "title": "Standard A", "edition": "1.0", "url": "https://example.org/a",
     "granularity": "chapter",
     "items": [{"id": "A1", "title": "First | part", "controls": ["L0-SEM-01", "L1-SEC-03"],
                "note": "Neither tests the second half."},
               {"id": "A2", "title": "Second", "controls": [], "note": "Out of scope."},
               {"id": "A3", "title": "Third", "controls": []}]},
    {"id": "std-b", "title": "Standard B", "edition": "2", "url": "https://example.org/b",
     "granularity": "risk",
     "items": [{"id": "B1", "title": "Only", "controls": ["L1-SEC-03"]}]},
]
WORDS = {
    "layers": {"L0": {"plain": "The agreement", "aim": "Agree first."},
               "L1": {"plain": "The engineering", "aim": "Build it well."}},
    "families": ["Family Z", "Family Y"],
    "frameworks": {
        "std-b": {"short": "Std B", "family": "Family Z", "what": "B is.", "why": "B matters.",
                  "items": {"B1": "Only, plainly."}},
        "std-a": {"short": "Std/A", "family": "Family Y", "what": "A is.", "why": "A matters.",
                  "items": {"A1": "First, plainly.", "A2": "Second, plainly.",
                            "A3": "Third <plainly>."}},
    },
}


def make_repo(tmp_path: Path, words: dict | None = None, controls=None, glossary=GLOSSARY):
    (tmp_path / "catalogue").mkdir()
    (tmp_path / "standards").mkdir()
    (tmp_path / "controls").mkdir()
    (tmp_path / maps.CONTROLS).write_text(json.dumps({"controls": controls or CONTROLS}))
    (tmp_path / maps.STANDARDS).write_text(json.dumps({"standards": STANDARDS}))
    (tmp_path / maps.WORDS).write_text(yaml.safe_dump(words or WORDS, sort_keys=False))
    (tmp_path / maps.GLOSSARY).write_text(glossary)
    return tmp_path


def test_by_layer_lists_each_control_with_tier_default_and_frameworks(tmp_path):
    page = maps.render(make_repo(tmp_path))[maps.BY_LAYER]
    assert "all 3 controls" in page and "1 are presumed critical" in page
    assert ("| [L0](#l0-the-agreement) | The agreement | Have we agreed what correct means? "
            "| 1 | 1 |") in page
    assert ("| [L0-SEM-01](README.md) | Name of L0-SEM-01 | Critical | R2 moderate and up "
            "| Std/A |") in page
    # Frameworks follow the families' order, not the file's or the alphabet's.
    assert ("| [L1-SEC-03](agent-controls.md) | Name of L1-SEC-03 | Decide | R1 low "
            "| Std B, Std/A |") in page
    assert "| Decide | R4 severe only | Not mapped |" in page
    assert "[Read the layer](../framework/L1-engineering.md)" in page


def test_coverage_counts_items_gaps_and_layers(tmp_path):
    page = maps.render(make_repo(tmp_path))[maps.COVERAGE]
    assert "the 2 external frameworks" in page
    assert "2 of their 4 items have at least one control; the other 2 are known gaps" in page
    assert "| [Std/A](#stda) | Family Y | chapter | 1 of 3 | 2 | 2 |" in page
    assert "| Std/A | 1 | 1 |" in page and "| Std B |  | 1 |" in page
    # A mapped item's note is a scope limitation and must stay visible.
    assert ("| A1 | First \\| part | First, plainly. | L0-SEM-01, L1-SEC-03. Note: Neither tests "
            "the second half. |") in page
    assert "| A2 | Second | Second, plainly. | Gap: Out of scope. |" in page
    assert "| A3 | Third | Third <plainly>. | Gap |" in page
    assert page.index("## Family Z") < page.index("## Family Y")
    assert "[Crosswalk](../catalogue/crosswalks/std-a.yaml)" in page


def test_empty_family_gets_no_heading(tmp_path):
    words = dict(WORDS, families=["Family Z", "Unused", "Family Y"])
    assert "## Unused" not in maps.render(make_repo(tmp_path, words))[maps.COVERAGE]


@pytest.mark.parametrize("change, message", [
    (lambda w: w["frameworks"].pop("std-b"), "no plain words for framework std-b"),
    (lambda w: w["frameworks"].update(extra={"short": "X", "family": "Family Z", "what": "x",
                                             "why": "y"}), "extra, which has no crosswalk"),
    (lambda w: w["frameworks"]["std-a"].pop("why"), "framework std-a has no 'why'"),
    (lambda w: w["frameworks"]["std-a"].update(family="Nope"), "family 'Nope', not in families"),
    (lambda w: w["layers"].pop("L1"), "do not match the glossary"),
    (lambda w: w["frameworks"]["std-a"]["items"].pop("A2"), "no plain words for item A2 of std-a"),
    (lambda w: w["frameworks"]["std-b"]["items"].update(B9="x"),
     "plain words for item B9 of std-b, not in its crosswalk"),
])
def test_inputs_that_disagree_are_refused(tmp_path, change, message):
    words = json.loads(json.dumps(WORDS))
    change(words)
    with pytest.raises(maps.MapError, match=message):
        maps.render(make_repo(tmp_path, words))


TEMPLATE = "<title>{{TITLE}}</title><meta content=\"{{DESCRIPTION}}\">\n{{BODY}}\n"


def site(tmp_path: Path) -> str:
    root = make_repo(tmp_path)
    (root / "scripts" / "templates").mkdir(parents=True)
    (root / maps.SITE_TEMPLATE).write_text(TEMPLATE)
    return maps.render(root)[maps.SITE_PAGE]


def test_no_template_means_no_site_page(tmp_path):
    assert maps.SITE_PAGE not in maps.render(make_repo(tmp_path))


def test_site_page_shows_layers_grid_items_and_controls(tmp_path):
    page = site(tmp_path)
    assert "<title>Controls and the standards they map to · Assurance Framework</title>" in page
    assert "3 controls in seven layers, mapped item by item to 2 frameworks" in page
    assert "<li><b>2 of 4</b>of their items have a control</li>" in page
    assert '<a href="#layer-L1">See its controls</a>' in page
    assert '<p class="n">2 controls, 0 presumed critical</p>' in page
    assert '<td class="h1">1</td>' in page and '<td class="h0">·</td>' in page
    assert '<details class="fw" id="fw-std-a">' in page
    assert '<p class="ip">Third &lt;plainly&gt;.</p>' in page
    assert '<a href="#c-L0-SEM-01">L0-SEM-01</a>' in page
    assert '<span class="gap">Gap: Out of scope.</span>' in page
    assert '<p class="inote">Note: Neither tests the second half.</p>' in page
    assert (f'<tr id="c-L1-FIT-09"><td><a href="{maps.PUBLIC}controls/README.md">'
            "L1-FIT-09</a></td>") in page
    assert "<td class=\"maps\">Not mapped</td>" in page
    assert page.index("Family Z</h3>") < page.index("Family Y</h3>")


@pytest.mark.parametrize("count, shade", [(0, "h0"), (2, "h1"), (5, "h2"), (9, "h3"), (10, "h4")])
def test_heat_shades_grow_with_the_count(count, shade):
    assert maps._heat(count) == shade


def test_control_in_unknown_layer_is_refused(tmp_path):
    with pytest.raises(maps.MapError, match="unknown layer L9"):
        maps.render(make_repo(tmp_path, controls=CONTROLS + [control("L9-X-01", "L9")]))


def test_glossary_without_layer_table_is_refused(tmp_path):
    with pytest.raises(maps.MapError, match="no layer table"):
        maps.render(make_repo(tmp_path, glossary="# Glossary\n"))


def test_main_writes_then_check_passes_and_detects_staleness(tmp_path, capsys):
    root = make_repo(tmp_path)
    assert maps.main(["--root", str(root), "--check"]) == 1
    assert "stale" in capsys.readouterr().out
    assert maps.main(["--root", str(root)]) == 0
    assert maps.main(["--root", str(root), "--check"]) == 0
    assert "PASS maps" in capsys.readouterr().out
    (root / maps.COVERAGE).write_text("edited by hand\n")
    assert maps.main(["--root", str(root), "--check"]) == 1


def test_main_reports_bad_inputs(tmp_path, capsys):
    root = make_repo(tmp_path)
    (root / maps.WORDS).write_text("layers: [unclosed\n")
    assert maps.main(["--root", str(root)]) == 1
    assert "FAIL maps" in capsys.readouterr().out


def test_committed_maps_are_current():
    assert maps.main(["--check"]) == 0


def test_why_it_matters_is_shown_per_layer_and_must_cover_every_live_control(tmp_path):
    root = make_repo(tmp_path)
    ids = [c["id"] for c in CONTROLS]
    why = {cid: {"hobby": f"h {cid}", "business": "b | pipe", "regulated": "r"} for cid in ids}
    (root / maps.WHY).write_text(yaml.safe_dump(why))
    page = maps.render(root)[maps.BY_LAYER]
    assert "<summary>Why each control matters, for three kinds of product</summary>" in page
    assert f"| [{ids[0]}](" in page and f") | h {ids[0]} | b \\| pipe | r |" in page
    del why[ids[0]]
    why["L0-NOPE-99"] = {"hobby": "x", "business": "", "regulated": "z"}
    (root / maps.WHY).write_text(yaml.safe_dump(why))
    with pytest.raises(maps.MapError) as err:
        maps.render(root)
    assert f"no entry for {ids[0]}" in str(err.value)
    assert "L0-NOPE-99 is not a control" in str(err.value)
    assert "L0-NOPE-99 has no business" in str(err.value)


def test_the_repository_explains_every_control():
    root = Path(__file__).resolve().parent.parent
    controls = json.loads((root / maps.CONTROLS).read_text())["controls"]
    live = [c for c in controls if c.get("status") != "deprecated"]
    assert len(maps.load_why(root, controls)) >= len(live)
