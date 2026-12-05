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
* Standards crosswalks: ``catalogue/crosswalks/*.yaml``, one per external standard, listing its
  items and the controls mapped to each. Each control's ``mappings`` gain the items it is mapped
  to, and the crosswalks are written to ``catalogue/standards.json``
  (``schemas/standards.schema.json``), a file of their own so that readers of ``controls.json``
  format 1 are unaffected. Mappings from
  the documents and the lifecycle file are merged in both directions, so the two views agree.
* Catalogue version: the newest released version in ``CHANGELOG.md``, with ``+unreleased``
  appended while the Unreleased section lists changes.

Usage::

    export_catalogue.py [--root PATH]            # write catalogue/controls.json and standards.json
    export_catalogue.py [--root PATH] --check    # fail when a committed export is stale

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
STANDARDS_OUTPUT = "catalogue/standards.json"
STANDARDS_SCHEMA = "schemas/standards.schema.json"
LIFECYCLE = "catalogue/lifecycle.yaml"
SCHEMA = "schemas/catalogue.schema.json"
CHANGELOG = "CHANGELOG.md"
FORMAT_VERSION = 1
STATUSES = ("proposed", "active", "deprecated")
LIFECYCLE_FIELDS = {"version", "status", "introduced_in", "changed_in", "supersedes",
                    "superseded_by", "sources", "mappings"}
RELEASE_RE = re.compile(r"^## \[(\d+\.\d+\.\d+)\]")
AGENT_TAG_MAPPING = "owasp-agentic-top10-2026"
CROSSWALKS = "catalogue/crosswalks"
PROFILES = "profiles"


class ExportError(ValueError):
    """The documents cannot be exported as a valid catalogue."""


class _UniqueKeyLoader(yaml.SafeLoader):
    """A safe loader that refuses a mapping with the same key twice (PyYAML keeps the last)."""


MERGE_TAG = "tag:yaml.org,2002:merge"


def _refuse_repeats(loader: _UniqueKeyLoader, node: yaml.MappingNode, deep: bool) -> None:
    """Fail when a mapping, or a mapping it merges in (<<), names the same key twice."""
    seen = set()
    for key_node, value_node in node.value:
        if key_node.tag == MERGE_TAG:
            # construct_mapping flattens a merge source without calling this constructor, so
            # check it here; an explicit key may still override a merged one.
            many = isinstance(value_node, yaml.SequenceNode)
            sources = value_node.value if many else [value_node]
            for source in sources:
                if isinstance(source, yaml.MappingNode):
                    _refuse_repeats(loader, source, deep)
            continue
        key = loader.construct_object(key_node, deep=deep)
        try:
            repeated = key in seen
        except TypeError:
            return  # an unhashable key: construct_mapping reports it as a YAML error
        if repeated:
            raise yaml.constructor.ConstructorError(None, None, f"repeated key {key!r}",
                                                    key_node.start_mark)
        seen.add(key)


def _mapping(loader: _UniqueKeyLoader, node: yaml.MappingNode, deep: bool = False) -> dict:
    _refuse_repeats(loader, node, deep)
    return loader.construct_mapping(node, deep=deep)


_UniqueKeyLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _mapping)


def load_yaml(text: str):
    """Parse YAML safely, refusing repeated keys."""
    return yaml.load(text, Loader=_UniqueKeyLoader)  # noqa: S506 - a SafeLoader subclass


def catalogue_version(root: Path) -> str:
    """Return the newest released version in the changelog, marked when changes are pending."""
    lines = (root / CHANGELOG).read_text(encoding="utf-8").splitlines()
    released = next((m.group(1) for m in map(RELEASE_RE.match, lines) if m), None)
    if released is None:
        raise ExportError(f"{CHANGELOG} has no released version heading such as '## [0.1.0]'")
    pending = any(p.name != "README.md" for p in (root / "changelog.d").glob("*.md"))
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
    try:
        doc = load_yaml(path.read_text(encoding="utf-8")) or {}
    except yaml.YAMLError as problem:
        raise ExportError(f"{LIFECYCLE}: not valid YAML: {problem}") from problem
    if not isinstance(doc, dict):
        raise ExportError(f"{LIFECYCLE}: the file must be a mapping with a controls key")
    records = doc.get("controls") or {}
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


def _unique(ids: list[str], what: str, where: str) -> None:
    seen: set[str] = set()
    dupes = sorted({i for i in ids if i in seen or seen.add(i)})
    if dupes:
        raise ExportError(f"{where}: repeated {what} {', '.join(dupes)}")


def crosswalks(root: Path, known: set[str]) -> list[dict]:
    """Read every crosswalk file, rejecting malformed files, unknown controls and repeated items.

    Each file must match the schema's ``standard`` definition first, so a missing field, a wrong
    type or an unquoted number (YAML reads ``1.10`` as a float) is reported by file and path.
    """
    schema = json.loads((root / STANDARDS_SCHEMA).read_text(encoding="utf-8"))
    validator = jsonschema.Draft202012Validator({"$defs": schema["$defs"],
                                                 "$ref": "#/$defs/standard"})
    standards = []
    for path in sorted((root / CROSSWALKS).glob("*.yaml")):
        where = check_docs.rel(root, path)
        try:
            doc = load_yaml(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as problem:
            raise ExportError(f"{where}: not valid YAML: {problem}") from problem
        error = next(iter(sorted(validator.iter_errors(doc), key=lambda e: list(e.path))), None)
        if error is not None:
            at = "/".join(str(p) for p in error.path) or "top level"
            raise ExportError(f"{where}: {at}: {error.message}")
        if path.stem != doc["id"]:
            raise ExportError(f"{where}: id '{doc['id']}' must match the file name")
        groups = doc.get("groups") or []
        _unique([g["id"] for g in groups], "group", where)
        group_ids = {g["id"] for g in groups}
        for item in doc["items"]:
            if (groups or "group" in item) and item.get("group") not in group_ids:
                raise ExportError(f"{where}: item {item['id']} has no known group")
            unknown = sorted(set(item["controls"]) - known)
            if unknown:
                raise ExportError(f"{where}: item {item['id']} maps unknown control(s) "
                                  + ", ".join(unknown))
            _unique(item["controls"], f"control under {item['id']}:", where)
        _unique([i["id"] for i in doc["items"]], "item", where)
        standards.append(doc)
    return standards


PACK_ID = re.compile(r"^[A-Z0-9]+-[A-Z0-9-]+$")


def _shape(value, kind: type, what: str, where: str):
    """Return value (None as an empty kind) or fail when it is not of the expected kind."""
    if value is None:
        return kind()
    if not isinstance(value, kind):
        raise ExportError(f"{where}: {what} must be a {'mapping' if kind is dict else 'list'}")
    return value


def packs(root: Path, known: set[str], standards: list[dict]) -> None:
    """Check the references in every control pack in profiles/ against the catalogue and crosswalks.

    The packs are not exported, but tooling ships them: an overlay or profile naming a control
    that does not exist, or a mapping to an item a crosswalk does not list, must fail here.
    The full pack schema (fields, overlay keys, loosening) is the tooling's to enforce.
    """
    listed = {s["id"]: {i["id"] for i in s["items"]} for s in standards}
    for path in sorted((root / PROFILES).glob("*.pack.yaml")):
        where = check_docs.rel(root, path)
        try:
            doc = load_yaml(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as problem:
            raise ExportError(f"{where}: not valid YAML: {problem}") from problem
        doc = _shape(doc, dict, "the pack", where)
        name = doc.get("pack")
        if name != path.name.removesuffix(".pack.yaml"):
            raise ExportError(f"{where}: pack '{name}' must match the file name")
        prefix = str(name).upper().replace("-", "") + "-"
        controls = [_shape(c, dict, "each control", where)
                    for c in _shape(doc.get("controls"), list, "controls", where)]
        own = [c.get("id") for c in controls]
        for cid in own:
            if not isinstance(cid, str) or not PACK_ID.match(cid):
                raise ExportError(f"{where}: pack control id {cid!r} "
                                  f"must look like {prefix}AREA-01")
            if not cid.startswith(prefix) or cid in known:
                raise ExportError(f"{where}: pack control {cid} must start with {prefix} "
                                  "and not be a catalogue control")
        _unique(own, "pack control", where)
        for c in controls:
            for std, ids in _shape(c.get("mappings"), dict, f"{c['id']} mappings", where).items():
                ids = _shape(ids, list, f"{c['id']} {std} mapping", where)
                unknown = sorted({str(i) for i in ids} - listed[std]) if std in listed else []
                if unknown:
                    raise ExportError(f"{where}: {c['id']} maps {std} item(s) "
                                      f"{', '.join(unknown)}, which its crosswalk does not list")
        usable = known | set(own)
        for cid in _shape(doc.get("overlays"), dict, "overlays", where):
            if cid not in usable:
                raise ExportError(f"{where}: overlay for {cid}, which is not a known control")
        for profile, body in _shape(doc.get("profiles"), dict, "profiles", where).items():
            body = _shape(body, dict, f"profile {profile}", where)
            for key in ("select", "critical"):
                names = _shape(body.get(key), list, f"profile {profile} {key}", where)
                unknown = sorted({str(n) for n in names} - usable)
                if unknown:
                    raise ExportError(f"{where}: profile {profile} {key} names unknown control(s) "
                                      + ", ".join(unknown))


def join_mappings(controls: list[dict], standards: list[dict]) -> None:
    """Make control mappings and crosswalk items agree, in both directions, in place.

    A control's mapping to a standard that has a crosswalk must name items the crosswalk lists.
    """
    by_id = {s["id"]: s for s in standards}
    order = {c["id"]: n for n, c in enumerate(controls)}
    for control in controls:
        for taxonomy, items in control["mappings"].items():
            standard = by_id.get(taxonomy)
            if standard is None:
                continue
            listed = {i["id"]: i for i in standard["items"]}
            unknown = [i for i in items if i not in listed]
            if unknown:
                raise ExportError(f"{control['id']} is mapped to {taxonomy} item(s) "
                                  f"{', '.join(unknown)}, which {CROSSWALKS}/{taxonomy}.yaml "
                                  "does not list")
            for item_id in items:
                if control["id"] not in listed[item_id]["controls"]:
                    listed[item_id]["controls"].append(control["id"])
    by_control = {c["id"]: c for c in controls}
    for standard in standards:
        for item in standard["items"]:
            item["controls"].sort(key=order.__getitem__)
            for control_id in item["controls"]:
                mapped = by_control[control_id]["mappings"].setdefault(standard["id"], [])
                if item["id"] not in mapped:
                    mapped.append(item["id"])
    item_order = {s["id"]: {i["id"]: n for n, i in enumerate(s["items"])} for s in standards}
    for control in controls:
        for taxonomy, items in control["mappings"].items():
            if taxonomy in item_order:
                items.sort(key=item_order[taxonomy].__getitem__)


def build(root: Path) -> tuple[dict, dict]:
    """Assemble the catalogue and the standards documents.

    They come from the Markdown sources, the lifecycle file and the crosswalks.
    """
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
    standards = crosswalks(root, set(defined))
    join_mappings(controls, standards)
    packs(root, set(defined), standards)
    retired = [{"id": old, "replaced_by": new or None}
               for old, new in sorted(check_docs.retired_ids(root).items())]
    return {"format_version": FORMAT_VERSION, "catalogue_version": version,
            "generated_by": "scripts/export_catalogue.py", "tiers": list(check_docs.TIERS),
            "controls": controls, "retired": retired}, {
                "format_version": FORMAT_VERSION, "catalogue_version": version,
                "generated_by": "scripts/export_catalogue.py", "standards": standards}


def _validated(doc: dict, root: Path, schema_path: str) -> str:
    schema = json.loads((root / schema_path).read_text(encoding="utf-8"))
    try:
        jsonschema.validate(doc, schema)
    except jsonschema.ValidationError as error:
        raise ExportError(f"export does not match {schema_path}: {error.message}") from error
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


def render(root: Path) -> dict[str, str]:
    """Build, validate against the schemas and serialise both exports, keyed by output path."""
    catalogue, standards = build(root)
    return {OUTPUT: _validated(catalogue, root, SCHEMA),
            STANDARDS_OUTPUT: _validated(standards, root, STANDARDS_SCHEMA)}


PENDING_RE = re.compile(r'("catalogue_version": "[^"+]+)\+unreleased"')


def same_apart_from_pending(committed: str, current: str) -> bool:
    """Whether two exports differ at most in the '+unreleased' mark on the catalogue version.

    Whether changes are pending depends on which pull requests have merged, not on the change
    being checked: a fragment merged before a release-preparation PR, or a release merged
    before a feature PR, flips the mark without either PR touching the other. The mark is
    refreshed by the next export; everything else must match exactly.
    """
    return PENDING_RE.sub(r'\1"', committed) == PENDING_RE.sub(r'\1"', current)


def _matches(committed: str, current: str, exact: bool) -> bool:
    return committed == current if exact else same_apart_from_pending(committed, current)


def main(argv: list[str] | None = None) -> int:
    """Write the exports, or with ``--check`` compare them with the committed files."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent,
                        help="repository root (default: this script's repository)")
    parser.add_argument("--check", action="store_true",
                        help="fail when a committed export differs from a fresh one")
    parser.add_argument("--exact", action="store_true",
                        help="with --check, do not tolerate a changed '+unreleased' mark (the "
                             "release gate: a published version must be the exact export)")
    args = parser.parse_args(argv)
    if args.exact and not args.check:
        parser.error("--exact only applies with --check")
    try:
        texts = render(args.root)
    except ExportError as error:
        print(f"FAIL catalogue: {error}")
        return 1
    count = len(json.loads(texts[OUTPUT])["controls"])
    standards = len(json.loads(texts[STANDARDS_OUTPUT])["standards"])
    if args.check:
        stale = [rel for rel, text in texts.items()
                 if not (args.root / rel).is_file()
                 or not _matches((args.root / rel).read_text(encoding="utf-8"), text,
                                 exact=args.exact)]
        if stale:
            print(f"FAIL catalogue: {', '.join(stale)} stale. "
                  "Run: python3 scripts/export_catalogue.py")
            return 1
        print(f"PASS catalogue: {OUTPUT} and {STANDARDS_OUTPUT} match the documents "
              f"({count} controls, {standards} standards)")
        return 0
    for rel, text in texts.items():
        out = args.root / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    print(f"wrote {count} controls to {OUTPUT} and {standards} standards to {STANDARDS_OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
