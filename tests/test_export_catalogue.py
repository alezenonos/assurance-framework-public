"""Tests for scripts/export_catalogue.py, each on a small synthetic repository."""

from __future__ import annotations

import importlib.util
import json
import shutil
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
SCRIPT = REPO / "scripts" / "export_catalogue.py"
sys.path.insert(0, str(SCRIPT.parent))
_spec = importlib.util.spec_from_file_location("export_catalogue", SCRIPT)
export = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(export)

CORE = """# Controls
| ID | Control | Pass | Default |
|---|---|---|---|
| L0-SEM-01 | Semantics | Owner-approved glossary | C |
| L2-ID-01 | Identity | Wrong IDs rejected | D |
"""
AGENT = """# Agent controls
| ID | Control | ASI | Default |
|---|---|---|---|
| L1-EXP-06 | Least agency | ASI01 ASI03 LA | C |

### L1-EXP-06 Least agency
**Proves:** exposure is minimal.

**Test:**
- Try a tool outside the allowlist.

**Fails if:**
- a tool outside the allowlist runs;
- the allowlist is not
  versioned.

**Sources:** Top 10 v12.6: ASI01 item 1.
"""
BASELINES = """# Baselines
### L0 Spec
| ID | Control | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|
| L0-SEM-01 | [Semantics](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
### L1 Eng
| ID | Control | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|
| L1-EXP-06 | [Least agency](x.md) | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
### L2 Func
| ID | Control | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|
| L2-ID-01 | Identity | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
"""
GLOSSARY = """# Glossary
## Retired IDs
| Retired ID | Replaced by | Since |
|---|---|---|
| L4-GEO-04 | L2-ID-01 | v0.2.0 |
"""
CHANGELOG = """# Changelog
## [Unreleased]

## [0.3.1] - 2026-12-05
- Something.
"""


def make_repo(tmp_path: Path, files: dict[str, str] | None = None) -> Path:
    base = {"controls/README.md": CORE, "controls/agent-controls.md": AGENT,
            "methodology/baselines.md": BASELINES, "GLOSSARY.md": GLOSSARY,
            "CHANGELOG.md": CHANGELOG}
    base.update(files or {})
    for rel, text in base.items():
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    (tmp_path / "schemas").mkdir(exist_ok=True)
    shutil.copy(REPO / export.SCHEMA, tmp_path / export.SCHEMA)
    return tmp_path


def by_id(doc: dict) -> dict[str, dict]:
    return {c["id"]: c for c in doc["controls"]}


def test_builds_core_control_with_defaults(tmp_path):
    doc = export.build(make_repo(tmp_path))
    c = by_id(doc)["L0-SEM-01"]
    assert c["name"] == "Semantics"
    assert c["set"] == "core"
    assert c["pass_condition"] == "Owner-approved glossary"
    assert c["tiers"]["R1"] == "OPTIONAL"
    assert (c["version"], c["status"], c["sources"], c["mappings"]) == (1, "active", [], {})
    assert [c["id"] for c in doc["controls"]] == ["L0-SEM-01", "L1-EXP-06", "L2-ID-01"]


def test_agent_control_uses_fails_if_and_maps_risk_tags(tmp_path):
    c = by_id(export.build(make_repo(tmp_path)))["L1-EXP-06"]
    assert c["pass_condition"] == ("Passes when none of these holds: a tool outside the "
                                   "allowlist runs; the allowlist is not versioned.")
    assert c["mappings"] == {export.AGENT_TAG_MAPPING: ["ASI01", "ASI03", "LA"]}
    assert c["set"] == "agent-controls"


def test_retired_ids_come_from_glossary(tmp_path):
    doc = export.build(make_repo(tmp_path))
    assert doc["retired"] == [{"id": "L4-GEO-04", "replaced_by": "L2-ID-01"}]


def test_version_released_and_unreleased(tmp_path):
    root = make_repo(tmp_path)
    assert export.catalogue_version(root) == "0.3.1"
    (root / "CHANGELOG.md").write_text(CHANGELOG.replace("## [Unreleased]\n",
                                                         "## [Unreleased]\n- New control.\n"))
    assert export.catalogue_version(root) == "0.3.1+unreleased"


def test_version_requires_a_release(tmp_path):
    root = make_repo(tmp_path, {"CHANGELOG.md": "# Changelog\n## [Unreleased]\n"})
    with pytest.raises(export.ExportError, match="no released version"):
        export.catalogue_version(root)


def test_lifecycle_overrides_and_merges_mappings(tmp_path):
    life = """controls:
  L1-EXP-06:
    version: 2
    status: deprecated
    changed_in: 0.3.1
    superseded_by: L2-ID-01
    sources: [{title: OWASP Top 10 for Agentic Applications, edition: "2026", grade: standard}]
    mappings: {mitre-atlas: [AML.T0051]}
"""
    c = by_id(export.build(make_repo(tmp_path, {"catalogue/lifecycle.yaml": life})))["L1-EXP-06"]
    assert (c["version"], c["status"], c["changed_in"], c["superseded_by"]) == (
        2, "deprecated", "0.3.1", "L2-ID-01")
    assert c["sources"][0]["grade"] == "standard"
    assert set(c["mappings"]) == {export.AGENT_TAG_MAPPING, "mitre-atlas"}


@pytest.mark.parametrize("life, message", [
    ("controls:\n  L9-NO-01: {}\n", "not a defined control"),
    ("controls:\n  L0-SEM-01: {colour: red}\n", "unknown field"),
    ("controls:\n  L0-SEM-01: {status: retired}\n", "status 'retired'"),
])
def test_lifecycle_rejects_bad_records(tmp_path, life, message):
    root = make_repo(tmp_path, {"catalogue/lifecycle.yaml": life})
    with pytest.raises(export.ExportError, match=message):
        export.build(root)


def test_control_without_baseline_row_fails(tmp_path):
    root = make_repo(tmp_path, {"controls/extra.md": "| L3-UX-04 | UX | Usable | C |\n"})
    with pytest.raises(export.ExportError, match="L3-UX-04"):
        export.build(root)


def test_schema_violation_is_reported(tmp_path):
    root = make_repo(tmp_path, {"catalogue/lifecycle.yaml":
                                "controls:\n  L0-SEM-01: {version: 0}\n"})
    with pytest.raises(export.ExportError, match="does not match"):
        export.render(root)


def test_main_writes_then_check_passes_and_detects_staleness(tmp_path, capsys):
    root = make_repo(tmp_path)
    assert export.main(["--root", str(root), "--check"]) == 1
    assert "stale" in capsys.readouterr().out
    assert export.main(["--root", str(root)]) == 0
    assert json.loads((root / export.OUTPUT).read_text())["format_version"] == 1
    assert export.main(["--root", str(root), "--check"]) == 0
    (root / "controls/README.md").write_text(CORE.replace("Wrong IDs rejected", "Changed"))
    assert export.main(["--root", str(root), "--check"]) == 1


def test_main_reports_export_errors(tmp_path, capsys):
    root = make_repo(tmp_path, {"catalogue/lifecycle.yaml": "controls:\n  L9-NO-01: {}\n"})
    assert export.main(["--root", str(root)]) == 1
    assert "FAIL catalogue" in capsys.readouterr().out


def test_committed_export_is_current():
    assert export.main(["--check"]) == 0


def test_lifecycle_mapping_adds_to_derived_taxonomy(tmp_path):
    tag = export.AGENT_TAG_MAPPING
    life = f"controls:\n  L1-EXP-06:\n    mappings: {{{tag}: [ASI10, ASI01]}}\n"
    c = by_id(export.build(make_repo(tmp_path, {"catalogue/lifecycle.yaml": life})))["L1-EXP-06"]
    assert c["mappings"][export.AGENT_TAG_MAPPING] == ["ASI01", "ASI03", "LA", "ASI10"]


def test_released_catalogue_has_no_unreleased_lifecycle_dates(tmp_path):
    life = ("controls:\n  L0-SEM-01: {introduced_in: unreleased}\n"
            "  L1-EXP-06: {version: 2, changed_in: unreleased}\n")
    root = make_repo(tmp_path, {"catalogue/lifecycle.yaml": life})
    with pytest.raises(export.ExportError, match="L0-SEM-01 introduced_in, L1-EXP-06 changed_in"):
        export.build(root)  # the changelog has no pending changes: 0.3.1 shipped them
    pending = CHANGELOG.replace("## [Unreleased]\n", "## [Unreleased]\n- New control.\n")
    (root / "CHANGELOG.md").write_text(pending)
    # Changes are pending, so "unreleased" is right.
    assert export.build(root)["catalogue_version"] == "0.3.1+unreleased"



def test_lifecycle_dates_must_name_a_release(tmp_path):
    life = "controls:\n  L0-SEM-01: {introduced_in: 0.9.9}\n"
    with pytest.raises(export.ExportError, match="L0-SEM-01 introduced_in 0.9.9"):
        export.build(make_repo(tmp_path, {"catalogue/lifecycle.yaml": life}))
