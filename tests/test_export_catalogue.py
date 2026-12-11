"""Tests for scripts/export_catalogue.py, each on a small synthetic repository."""

from __future__ import annotations

import importlib.util
import json
import shutil
import sys
from pathlib import Path

import jsonschema
import pytest
import yaml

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
    shutil.copy(REPO / export.STANDARDS_SCHEMA, tmp_path / export.STANDARDS_SCHEMA)
    return tmp_path


def build(root: Path) -> dict:
    return export.build(root)[0]


def standards(root: Path) -> dict[str, dict]:
    return {s["id"]: s for s in export.build(root)[1]["standards"]}


def by_id(doc: dict) -> dict[str, dict]:
    return {c["id"]: c for c in doc["controls"]}


def test_builds_core_control_with_defaults(tmp_path):
    doc = build(make_repo(tmp_path))
    c = by_id(doc)["L0-SEM-01"]
    assert c["name"] == "Semantics"
    assert c["set"] == "core"
    assert c["pass_condition"] == "Owner-approved glossary"
    assert c["tiers"]["R1"] == "OPTIONAL"
    assert (c["version"], c["status"], c["sources"], c["mappings"]) == (1, "active", [], {})
    assert [c["id"] for c in doc["controls"]] == ["L0-SEM-01", "L1-EXP-06", "L2-ID-01"]


def test_agent_control_uses_fails_if_and_maps_risk_tags(tmp_path):
    c = by_id(build(make_repo(tmp_path)))["L1-EXP-06"]
    assert c["pass_condition"] == ("Passes when none of these holds: a tool outside the "
                                   "allowlist runs; the allowlist is not versioned.")
    assert c["mappings"] == {export.AGENT_TAG_MAPPING: ["ASI01", "ASI03", "LA"]}
    assert c["set"] == "agent-controls"


def test_retired_ids_come_from_glossary(tmp_path):
    doc = build(make_repo(tmp_path))
    assert doc["retired"] == [{"id": "L4-GEO-04", "replaced_by": "L2-ID-01"}]


def test_version_released_and_unreleased(tmp_path):
    root = make_repo(tmp_path)
    assert export.catalogue_version(root) == "0.3.1"
    (root / "CHANGELOG.md").write_text(CHANGELOG.replace("## [Unreleased]\n",
                                                         "## [Unreleased]\n- New control.\n"))
    assert export.catalogue_version(root) == "0.3.1+unreleased"


def test_a_changelog_fragment_counts_as_a_pending_change(tmp_path):
    root = make_repo(tmp_path)
    (root / "changelog.d").mkdir()
    (root / "changelog.d" / "README.md").write_text("How to write one.\n")
    assert export.catalogue_version(root) == "0.3.1"
    (root / "changelog.d" / "new.added.md").write_text("- New control.\n")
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
    c = by_id(build(make_repo(tmp_path, {"catalogue/lifecycle.yaml": life})))["L1-EXP-06"]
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
        build(root)


def test_control_without_baseline_row_fails(tmp_path):
    root = make_repo(tmp_path, {"controls/extra.md": "| L3-UX-04 | UX | Usable | C |\n"})
    with pytest.raises(export.ExportError, match="L3-UX-04"):
        build(root)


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


def test_the_release_gate_does_not_tolerate_the_pending_mark(tmp_path):
    # A control edited and exported before its fragment was added: the export says the
    # released version but differs from that release. Pull requests pass; a release must not.
    root = make_repo(tmp_path)
    assert export.main(["--root", str(root)]) == 0
    assert export.main(["--root", str(root), "--check", "--exact"]) == 0
    (root / "changelog.d").mkdir()
    (root / "changelog.d" / "late.added.md").write_text("- Merged while preparing.\n")
    assert export.main(["--root", str(root), "--check"]) == 0
    assert export.main(["--root", str(root), "--check", "--exact"]) == 1
    with pytest.raises(SystemExit):
        export.main(["--root", str(root), "--exact"])


def test_check_tolerates_only_the_pending_mark_changing_under_it(tmp_path, capsys):
    # A fragment merged by another PR (or a release merged first) flips "+unreleased" without
    # this change touching the documents: main must not go red for it.
    root = make_repo(tmp_path)
    assert export.main(["--root", str(root)]) == 0
    (root / "changelog.d").mkdir()
    (root / "changelog.d" / "late.added.md").write_text("- Merged while preparing.\n")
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
    c = by_id(build(make_repo(tmp_path, {"catalogue/lifecycle.yaml": life})))["L1-EXP-06"]
    assert c["mappings"][export.AGENT_TAG_MAPPING] == ["ASI01", "ASI03", "LA", "ASI10"]


def test_released_catalogue_has_no_unreleased_lifecycle_dates(tmp_path):
    life = ("controls:\n  L0-SEM-01: {introduced_in: unreleased}\n"
            "  L1-EXP-06: {version: 2, changed_in: unreleased}\n")
    root = make_repo(tmp_path, {"catalogue/lifecycle.yaml": life})
    with pytest.raises(export.ExportError, match="L0-SEM-01 introduced_in, L1-EXP-06 changed_in"):
        build(root)  # the changelog has no pending changes: 0.3.1 shipped them
    pending = CHANGELOG.replace("## [Unreleased]\n", "## [Unreleased]\n- New control.\n")
    (root / "CHANGELOG.md").write_text(pending)
    # Changes are pending, so "unreleased" is right.
    assert build(root)["catalogue_version"] == "0.3.1+unreleased"



def test_lifecycle_dates_must_name_a_release(tmp_path):
    life = "controls:\n  L0-SEM-01: {introduced_in: 0.9.9}\n"
    with pytest.raises(export.ExportError, match="L0-SEM-01 introduced_in 0.9.9"):
        build(make_repo(tmp_path, {"catalogue/lifecycle.yaml": life}))


CROSSWALK = """id: demo-std-1
title: Demo standard
edition: "1"
status: final
url: https://example.org/demo
licence: CC BY-SA 4.0
grade: standard
granularity: chapter
groups:
  - {id: A, title: Part A}
items:
  - {id: C1, group: A, title: First, controls: [L2-ID-01, L0-SEM-01]}
  - {id: C2, group: A, title: Second, controls: [], note: Known gap.}
"""
AGENTIC = f"""id: {export.AGENT_TAG_MAPPING}
title: Agentic
edition: "2026"
status: final
url: https://example.org/asi
licence: CC BY-SA 4.0
grade: standard
granularity: risk
items:
  - {{id: LA, title: Least agency, controls: []}}
  - {{id: ASI03, title: Three, controls: [L2-ID-01]}}
  - {{id: ASI01, title: One, controls: []}}
"""


def crosswalk_repo(tmp_path: Path, **files: str) -> Path:
    base = {"catalogue/crosswalks/demo-std-1.yaml": CROSSWALK,
            f"catalogue/crosswalks/{export.AGENT_TAG_MAPPING}.yaml": AGENTIC}
    base.update({k.replace("__", "/"): v for k, v in files.items()})
    return make_repo(tmp_path, base)


def test_crosswalk_becomes_standard_and_control_mappings(tmp_path):
    texts = export.render(crosswalk_repo(tmp_path))
    docs = json.loads(texts[export.STANDARDS_OUTPUT])["standards"]
    std = {s["id"]: s for s in docs}["demo-std-1"]
    assert std["groups"] == [{"id": "A", "title": "Part A"}]
    # Item controls follow catalogue order; a gap stays listed with its note.
    assert std["items"][0]["controls"] == ["L0-SEM-01", "L2-ID-01"]
    assert std["items"][1] == {"id": "C2", "group": "A", "title": "Second", "controls": [],
                               "note": "Known gap."}
    controls = by_id(json.loads(texts[export.OUTPUT]))
    assert controls["L0-SEM-01"]["mappings"] == {"demo-std-1": ["C1"]}
    assert controls["L2-ID-01"]["mappings"]["demo-std-1"] == ["C1"]


def test_document_tags_and_crosswalk_merge_both_ways(tmp_path):
    root = crosswalk_repo(tmp_path)
    agentic = standards(root)[export.AGENT_TAG_MAPPING]
    # The agent document's tags fill the items; the crosswalk adds L2-ID-01 to ASI03.
    assert {i["id"]: i["controls"] for i in agentic["items"]} == {
        "LA": ["L1-EXP-06"], "ASI03": ["L1-EXP-06", "L2-ID-01"], "ASI01": ["L1-EXP-06"]}
    controls = by_id(build(root))
    # Item order follows the crosswalk, whatever order the document tags were in.
    assert controls["L1-EXP-06"]["mappings"][export.AGENT_TAG_MAPPING] == ["LA", "ASI03", "ASI01"]
    assert controls["L2-ID-01"]["mappings"][export.AGENT_TAG_MAPPING] == ["ASI03"]


def test_lifecycle_mapping_reaches_the_crosswalk(tmp_path):
    life = "controls:\n  L2-ID-01:\n    mappings: {demo-std-1: [C2]}\n"
    root = crosswalk_repo(tmp_path, **{"catalogue__lifecycle.yaml": life})
    assert standards(root)["demo-std-1"]["items"][1]["controls"] == ["L2-ID-01"]
    assert by_id(build(root))["L2-ID-01"]["mappings"]["demo-std-1"] == ["C1", "C2"]


def test_document_tag_missing_from_crosswalk_fails(tmp_path):
    agentic = AGENTIC.replace("  - {id: LA, title: Least agency, controls: []}\n", "")
    root = crosswalk_repo(tmp_path, **{f"catalogue__crosswalks__{export.AGENT_TAG_MAPPING}.yaml":
                                       agentic})
    with pytest.raises(export.ExportError, match="L1-EXP-06 is mapped to .* LA"):
        build(root)


@pytest.mark.parametrize("old, new, message", [
    ("[L2-ID-01, L0-SEM-01]", "[L6-NO-01]", "unknown control"),
    ("[L2-ID-01, L0-SEM-01]", "[L9-NO-01]", "does not match"),
    ("{id: C2,", "{id: C1,", "repeated item C1"),
    ("[L2-ID-01, L0-SEM-01]", "[L2-ID-01, L2-ID-01]", "repeated control"),
    ("group: A, title: First", "group: B, title: First", "C1 has no known group"),
    ("status: final", "status: withdrawn", "status: 'withdrawn' is not one of"),
    ("id: demo-std-1", "id: other", "must match the file name"),
    ('edition: "1"\n', "", "'edition' is a required property"),
    ('edition: "1"', "edition: 1.10", "edition: 1.1 is not of type 'string'"),
    ("{id: C2,", "{id: 1.10,", "items/1/id: 1.1 is not of type 'string'"),
    ("{id: C2, group: A, title: Second,", "{id: C2, group: A,", "items/1: 'title' is a required"),
    ("{id: C1,", "{", "items/0: 'id' is a required"),
    ("  - {id: A, title: Part A}", "  - {id: A}", "groups/0: 'title' is a required"),
    ("controls: [L2-ID-01, L0-SEM-01]", "controls: L2-ID-01",
     "items/0/controls: 'L2-ID-01' is not of type 'array'"),
    ("  - {id: C2, group: A, title: Second, controls: [], note: Known gap.}", "  - LLM05",
     "items/1: 'LLM05' is not of type 'object'"),
    (CROSSWALK, "- a\n- b\n", "top level: .* is not of type 'object'"),
    ("title: Demo standard", "title: [unclosed", "not valid YAML"),
    # PyYAML keeps the last of two equal keys; the export refuses them instead.
    ("title: Demo standard", "title: Demo standard\ntitle: Other", "repeated key 'title'"),
    ("{id: C1, group: A,", "{id: C1, id: C9, group: A,", "repeated key 'id'"),
    # An unquoted comma in a flow mapping cuts a title and adds a key: refused, not dropped.
    ("title: First,", "title: First, with a comma,", "'with a comma' was unexpected"),
])
def test_crosswalk_rejects_bad_files(tmp_path, old, new, message):
    text = CROSSWALK.replace(old, new, 1)
    assert text != CROSSWALK
    root = crosswalk_repo(tmp_path, **{"catalogue__crosswalks__demo-std-1.yaml": text})
    with pytest.raises(export.ExportError, match=message):
        build(root)


def test_committed_exports_cover_the_pinned_standards_and_keep_format_1():
    texts = export.render(REPO)
    ids = {s["id"] for s in json.loads(texts[export.STANDARDS_OUTPUT])["standards"]}
    assert ids >= {"owasp-asvs-5.0", "nist-ssdf-1.1", "owasp-samm-2", "owasp-aisvs-1.01",
                   "eu-cra-annex-i", "owasp-llm-top10-2025", export.AGENT_TAG_MAPPING,
                   "iso-25010-2023", "aws-well-architected", "azure-well-architected",
                   "google-cloud-well-architected",
                   "csa-ccm-4.1", "csa-aicm-1.1", "csa-maestro-2025",
                   "cis-controls-8.1", "iso-iec-42001-2023",
                   "wcag-2.2", "etsi-en-301-549-3.2.1", "eu-ai-act-2024-1689",
                   "pci-dss-4.0.1"}
    # controls.json still matches the format 1 schema as released, so its readers keep working.
    released = json.loads((REPO / "tests/data/catalogue-format-1.schema.json").read_text())
    jsonschema.validate(json.loads(texts[export.OUTPUT]), released)


def test_watchlist_ids_are_unique():
    sources = yaml.safe_load((REPO / "standards/watchlist.yaml").read_text())["sources"]
    ids = [s["id"] for s in sources]
    assert len(ids) == len(set(ids))


PACK = """pack: demo
version: 1
controls:
  - id: DEMO-LOG-01
    name: Log
    layer: L5
    default: C
    pass_condition: x
    mappings: {demo-std-1: [C2], other-std: ["9"]}
overlays:
  L2-ID-01: {critical: true}
profiles:
  gate: {select: [L0-SEM-01, DEMO-LOG-01], critical: [L2-ID-01]}
"""


def test_a_valid_control_pack_passes(tmp_path):
    build(crosswalk_repo(tmp_path, **{"profiles__demo.pack.yaml": PACK}))


@pytest.mark.parametrize("old, new, message", [
    ("L2-ID-01: {critical", "L9-NO-01: {critical", "overlay for L9-NO-01, which is not a"),
    ("select: [L0-SEM-01,", "select: [L0-NO-01,", "gate select names unknown.*L0-NO-01"),
    ("critical: [L2-ID-01]", "critical: [DEMO-NO-01]", "gate critical names unknown.*DEMO-NO"),
    ("demo-std-1: [C2]", "demo-std-1: [C7]", "maps demo-std-1 item.*C7, which its crosswalk"),
    ("id: DEMO-LOG-01", "id: ACME-LOG-01", "must start with DEMO-"),
    ("pack: demo", "pack: other", "pack 'other' must match the file name"),
    ("overlays:\n", "overlays:\n  L0-SEM-01: {critical: true}\n  L0-SEM-01: {default: C}\n",
     "repeated key 'L0-SEM-01'"),
    ("id: DEMO-LOG-01", "id: DEMO-log 01", "id 'DEMO-log 01' must look like DEMO-AREA-01"),
    ("  - id: DEMO-LOG-01\n", "  - title: No id\n", "id None must look like"),
    # A malformed shape is an export error naming the file, not a traceback.
    (PACK, "- a\n", "the pack must be a mapping"),
    (PACK, "hello\n", "the pack must be a mapping"),
    ("controls:\n", "controls: abc\nold_controls:\n", "controls must be a list"),
    ("  - id: DEMO-LOG-01\n", "  - DEMO-X-01\n  - id: DEMO-LOG-01\n", "each control must be"),
    ("mappings: {demo-std-1: [C2], other-std: [\"9\"]}", "mappings: [C2]",
     "DEMO-LOG-01 mappings must be a mapping"),
    ("demo-std-1: [C2]", "demo-std-1: C2", "DEMO-LOG-01 demo-std-1 mapping must be a list"),
    ("profiles:\n  gate:", "profiles: [a]\nold:\n  gate:", "profiles must be a mapping"),
    ("gate: {select: [L0-SEM-01, DEMO-LOG-01], critical: [L2-ID-01]}", "gate: [L0-SEM-01]",
     "profile gate must be a mapping"),
    ("select: [L0-SEM-01, DEMO-LOG-01]", "select: L0-SEM-01",
     "profile gate select must be a list"),
])
def test_control_pack_rejects_what_the_catalogue_does_not_have(tmp_path, old, new, message):
    text = PACK.replace(old, new, 1)
    assert text != PACK
    with pytest.raises(export.ExportError, match=message):
        build(crosswalk_repo(tmp_path, **{"profiles__demo.pack.yaml": text}))


def test_a_pack_may_overlay_its_own_control_and_a_dashed_name_drops_its_dashes(tmp_path):
    text = (PACK.replace("pack: demo", "pack: de-mo")
            .replace("overlays:\n", "overlays:\n  DEMO-LOG-01: {critical: true}\n"))
    build(crosswalk_repo(tmp_path, **{"profiles__de-mo.pack.yaml": text}))


def test_yaml_merge_keys_and_anchors_still_load():
    text = "a: &a {x: 1, y: 1}\nb: {<<: *a, y: 2}\nc: {<<: [*a], z: 3}\nd: *a\n"
    assert export.load_yaml(text) == yaml.safe_load(text)


@pytest.mark.parametrize("text", [
    "c: {<<: {x: 1, x: 2}}\n",
    "c: {<<: [{y: 1}, {x: 1, x: 2}]}\n",
])
def test_a_repeated_key_inside_a_merge_source_is_refused(text):
    with pytest.raises(yaml.YAMLError, match="repeated key 'x'"):
        export.load_yaml(text)


def test_a_lifecycle_file_that_is_not_a_mapping_is_an_export_error(tmp_path):
    life = "- controls: {L0-SEM-01: {version: 8, status: deprecated}}\n"
    with pytest.raises(export.ExportError, match="lifecycle.yaml: the file must be a mapping"):
        build(make_repo(tmp_path, {"catalogue/lifecycle.yaml": life}))


def test_an_unhashable_key_is_a_yaml_error():
    with pytest.raises(yaml.YAMLError, match="unhashable key"):
        export.load_yaml("? [a, b]\n: 1\n")


def test_a_repeated_key_in_the_lifecycle_file_is_an_export_error(tmp_path):
    life = "controls:\n  L1-EXP-06: {status: active}\n  L1-EXP-06: {status: active}\n"
    with pytest.raises(export.ExportError, match="lifecycle.yaml: not valid YAML.*repeated key"):
        build(make_repo(tmp_path, {"catalogue/lifecycle.yaml": life}))
