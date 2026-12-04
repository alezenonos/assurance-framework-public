#!/usr/bin/env python3
"""Export the control catalogue as versioned, machine-readable JSON for tools to consume.

The Markdown documents stay the source a person edits. This script reads them and writes
``catalogue/controls.json``, which assessment tools load instead of parsing Markdown
tables. ``schemas/catalogue.schema.json`` defines the format; every export is validated
against it.

What comes from where:

* Name, pass condition and Default (C or D): the defining row in ``controls/*.md``. For the
  agent controls, whose summary row carries OWASP risk tags instead of a pass condition, the
  pass condition is the subsection's **Fails if** field and the tags become a mapping.
* Applicability per risk tier: ``methodology/baselines.md``.
* Retired IDs: ``GLOSSARY.md``'s Retired IDs table.
* Lifecycle (version, status, dates, sources, mappings): ``catalogue/lifecycle.yaml``. A
  control it does not list is version 1, status ``active``.
* Catalogue version: the newest released version in ``CHANGELOG.md``, with ``+unreleased``
  appended while the Unreleased section lists changes.

Usage::

    export_catalogue.py [--root PATH]            # write catalogue/controls.json
    export_catalogue.py [--root PATH] --check    # fail when the committed export is stale

Exit status: 0 on success, 1 when ``--check`` finds a stale export or the export is invalid.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import jsonschema
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_docs  # noqa: E402

OUTPUT = "catalogue/controls.json"
LIFECYCLE = "catalogue/lifecycle.yaml"
SCHEMA = "schemas/catalogue.schema.json"
CHANGELOG = "CHANGELOG.md"
FORMAT_VERSION = 1
STATUSES = ("proposed", "active", "deprecated")
LIFECYCLE_FIELDS = {"version", "status", "introduced_in", "changed_in", "supersedes",
                    "superseded_by", "sources", "mappings"}
RELEASE_RE = re.compile(r"^## \[(\d+\.\d+\.\d+)\]")
AGENT_TAG_MAPPING = "owasp-agentic-top10-2026"


class ExportError(ValueError):
    """The documents cannot be exported as a valid catalogue."""


def catalogue_version(root: Path) -> str:
    """Return the newest released version in the changelog, marked when changes are pending."""
    lines = (root / CHANGELOG).read_text(encoding="utf-8").splitlines()
    released = next((m.group(1) for m in map(RELEASE_RE.match, lines) if m), None)
    if released is None:
        raise ExportError(f"{CHANGELOG} has no released version heading such as '## [0.1.0]'")
    pending = False
    in_unreleased = False
    for line in lines:
        if line.startswith("## "):
            in_unreleased = line.strip() == "## [Unreleased]"
        elif in_unreleased and line.lstrip().startswith("- "):
            pending = True
    return f"{released}+unreleased" if pending else released


def baseline(root: Path) -> dict[str, dict]:
    """Map each control ID to its name, layer and per-tier applicability, in baseline order."""
    rows: dict[str, dict] = {}
    text = (root / check_docs.BASELINES).read_text(encoding="utf-8")
    for line in check_docs.outside_fences(text):
        match = check_docs.ROW_ID_RE.match(line)
        if not match:
            continue
        cells = check_docs.split_row(line)
        name = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", cells[1])
        control_id = match.group(1)
        rows[control_id] = {"name": name, "layer": control_id[:2],
                            "tiers": dict(zip(check_docs.TIERS, cells[2:6], strict=True))}
    return rows


def agent_pass_condition(body: list[str]) -> str:
    """Return an agent control's pass condition: none of its **Fails if** items holds."""
    items: list[str] = []
    inside = False
    for line in body:
        if check_docs.FIELD_LABEL_RE.match(line):
            inside = line.lstrip().startswith("**Fails if")
            continue
        if inside and line.lstrip().startswith("- "):
            items.append(line.strip()[2:].rstrip(";."))
        elif inside and line.strip() and items:
            items[-1] += " " + line.strip().rstrip(";.")
    return ("Passes when none of these holds: " + "; ".join(items) + ".") if items else ""


def definitions(root: Path) -> dict[str, dict]:
    """Map each control ID to its defining file, set, pass condition, Default and mappings."""
    found: dict[str, dict] = {}
    for path in sorted((root / "controls").glob("*.md")):
        lines = check_docs.outside_fences(path.read_text(encoding="utf-8"))
        sections = check_docs.agent_sections(lines)
        for line in lines:
            match = check_docs.ROW_ID_RE.match(line)
            if not match:
                continue
            control_id = match.group(1)
            cells = check_docs.split_row(line)
            control_set = "core" if path.stem == "README" else path.stem
            entry = {"source": check_docs.rel(root, path), "set": control_set,
                     "pass_condition": cells[2], "default": cells[-1], "mappings": {}}
            if control_id in sections:
                body = sections[control_id][0]
                entry["pass_condition"] = agent_pass_condition(body)
                entry["mappings"] = {AGENT_TAG_MAPPING: check_docs.RISK_TAG_RE.findall(cells[2])}
            found.setdefault(control_id, entry)
    return found


def lifecycle(root: Path, known: set[str]) -> dict[str, dict]:
    """Return the per-control lifecycle records, rejecting unknown IDs, fields and statuses."""
    path = root / LIFECYCLE
    if not path.is_file():
        return {}
    records = (yaml.safe_load(path.read_text(encoding="utf-8")) or {}).get("controls") or {}
    for control_id, record in records.items():
        if control_id not in known:
            raise ExportError(f"{LIFECYCLE}: {control_id} is not a defined control")
        extra = set(record or {}) - LIFECYCLE_FIELDS
        if extra:
            raise ExportError(f"{LIFECYCLE}: {control_id} has unknown field(s) "
                              f"{', '.join(sorted(extra))}")
        status = (record or {}).get("status", "active")
        if status not in STATUSES:
            raise ExportError(f"{LIFECYCLE}: {control_id} status '{status}' is not one of "
                              f"{', '.join(STATUSES)}")
    return {k: v or {} for k, v in records.items()}


def check_release_dates(root: Path, life: dict[str, dict], version: str) -> None:
    """Check that every introduced_in and changed_in names a release in the changelog.

    'unreleased' is allowed only while the changelog lists pending changes: a release dates what
    it ships.
    """
    lines = (root / CHANGELOG).read_text(encoding="utf-8").splitlines()
    released = {m.group(1) for m in map(RELEASE_RE.match, lines) if m}
    pending = version.endswith("+unreleased")
    dates = sorted((cid, key, str(rec[key])) for cid, rec in life.items()
                   for key in ("introduced_in", "changed_in") if key in rec)
    stale = [f"{cid} {key}" for cid, key, value in dates if value == "unreleased" and not pending]
    if stale:
        raise ExportError(f"{LIFECYCLE} says 'unreleased' for {', '.join(stale)}, "
                          f"but {CHANGELOG} has no pending changes (catalogue {version}): "
                          "set each to the release that shipped it")
    unknown = [f"{cid} {key} {value}" for cid, key, value in dates
               if value != "unreleased" and value not in released]
    if unknown:
        raise ExportError(f"{LIFECYCLE} names releases {CHANGELOG} does not have: "
                          + ", ".join(unknown))


def build(root: Path) -> dict:
    """Assemble the catalogue document from the Markdown sources and the lifecycle file."""
    tiers = baseline(root)
    defined = definitions(root)
    missing = sorted(set(tiers) ^ set(defined))
    if missing:
        raise ExportError("controls without both a definition and a baseline row: "
                          + ", ".join(missing))
    life = lifecycle(root, set(defined))
    version = catalogue_version(root)
    check_release_dates(root, life, version)
    controls = []
    for control_id, row in tiers.items():
        d = defined[control_id]
        rec = life.get(control_id, {})
        mappings = {k: list(v) for k, v in d["mappings"].items()}
        for taxonomy, items in (rec.get("mappings") or {}).items():
            merged = mappings.setdefault(taxonomy, [])
            merged.extend(item for item in items if item not in merged)
        control = {"id": control_id, "name": row["name"], "layer": row["layer"],
                   "set": d["set"], "source": d["source"], "default": d["default"],
                   "tiers": row["tiers"], "pass_condition": d["pass_condition"],
                   "version": rec.get("version", 1), "status": rec.get("status", "active")}
        for key in ("introduced_in", "changed_in", "supersedes", "superseded_by"):
            if key in rec:
                control[key] = rec[key]
        control["sources"] = rec.get("sources") or []
        control["mappings"] = mappings
        controls.append(control)
    retired = [{"id": old, "replaced_by": new or None}
               for old, new in sorted(check_docs.retired_ids(root).items())]
    return {"format_version": FORMAT_VERSION, "catalogue_version": version,
            "generated_by": "scripts/export_catalogue.py", "tiers": list(check_docs.TIERS),
            "controls": controls, "retired": retired}


def render(root: Path) -> str:
    """Build, validate against the schema and serialise the catalogue."""
    doc = build(root)
    schema = json.loads((root / SCHEMA).read_text(encoding="utf-8"))
    try:
        jsonschema.validate(doc, schema)
    except jsonschema.ValidationError as error:
        raise ExportError(f"export does not match {SCHEMA}: {error.message}") from error
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def main(argv: list[str] | None = None) -> int:
    """Write the export, or with ``--check`` compare it with the committed file."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent,
                        help="repository root (default: this script's repository)")
    parser.add_argument("--check", action="store_true",
                        help="fail when the committed export differs from a fresh one")
    args = parser.parse_args(argv)
    try:
        text = render(args.root)
    except ExportError as error:
        print(f"FAIL catalogue: {error}")
        return 1
    out = args.root / OUTPUT
    count = len(json.loads(text)["controls"])
    if args.check:
        if not out.is_file() or out.read_text(encoding="utf-8") != text:
            print(f"FAIL catalogue: {OUTPUT} is stale. Run: python3 scripts/export_catalogue.py")
            return 1
        print(f"PASS catalogue: {OUTPUT} matches the documents ({count} controls)")
        return 0
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {count} controls to {OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
