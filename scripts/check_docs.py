#!/usr/bin/env python3
"""Documentation integrity checks for the assurance framework; the CI gate for its docs.

The framework is a set of Markdown documents whose value depends on cross-references
holding: a control ID cited in a profile must exist in the catalogue, every catalogue
control must be reachable from the control-to-protocol map, and links between documents
must resolve. This module makes those checks the CI gate for the documentation.

Invariants:

* Control IDs match ``L[0-6]-[A-Z]+-NN`` and are defined only as the first column of a
  table row in ``controls/*.md``.
* Design documents under ``docs/``, when present, may cite IDs that do not
  exist yet; they are exempt from the undefined-reference check and from nothing else.
* Every control row in ``controls/*.md`` ends with its Default: C (presumed critical) or D
  (decide per instance), as the decision policy defines them.
* A retired control ID may be cited only if ``GLOSSARY.md``'s Retired IDs table lists it; a
  retired ID is never defined again, and its replacement is a defined control.
* Every defined control has exactly one row in ``methodology/baselines.md``, whose tables have
  the header ``ID | Control | R1 | R2 | R3 | R4``, valued REQUIRED or OPTIONAL per risk tier,
  and REQUIRED never drops at a higher tier.
* ``GLOSSARY.md`` has a family table with one row for each control family (the middle
  segment of a defined ID, such as SEM in L0-SEM-01), and no row for a family no control uses;
  each row's Layers cell names exactly the layers of that family's controls.
* In ``controls/agent-controls.md``, when present, every summary-table ID has exactly one
  ``### <ID>`` subsection and every such subsection has a summary-table row; each subsection
  carries the four fields **Proves**, **Test**, **Fails if** and **Sources**.
* No sentence in ``controls/agent-controls*.md`` claims compliance, conformance or
  certification unless the same sentence denies it.
* In ``controls/agent-controls-owasp.md``, when present, Table A has one row for each of the 86
  Top 10 prevention items with an allowed disposition, and Table E lists, for each risk tag
  (ASI01 to ASI10, LA), exactly the controls whose summary-table ASI cell carries that tag.
  A control counted for a Table A item cites that item in its Sources field, and every item a
  control cites as mapped counts that control in Table A.
* Every check reports each problem it finds; a check with no problems prints ``PASS``.

Usage::

    check_docs.py [--root PATH] [CHECK ...]     # default: every check

Exit status: 0 when every check passes, 1 when any fails, 2 for an unknown check name.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from collections.abc import Callable, Iterator
from pathlib import Path
from urllib.parse import unquote

import yaml

ID_RE = re.compile(r"\bL[0-6]-[A-Z]+-\d{2}\b")
LOOSE_ID_RE = re.compile(r"\bL\d-[A-Z0-9]+-\d+\b")
ROW_ID_RE = re.compile(r"^\|\s*(L[0-6]-[A-Z]+-\d{2})\s*\|", re.MULTILINE)
LINK_RE = re.compile(r"\[[^\]]*\]\(\s*(<[^>]*>|[^)\s]+)(?:\s+\"[^\"]*\")?\s*\)")
REF_DEF_RE = re.compile(r"^ {0,3}\[(?!\^)[^\]]+\]:\s*(<[^>]*>|\S+)")
INLINE_CODE_RE = re.compile(r"(`+)(.+?)\1")
SCHEME_RE = re.compile(r"^[a-z][a-z0-9+.-]*:")
HEADING_RE = re.compile(r"^ {0,3}#{1,6}\s+(.+?)\s*#*\s*$")
FENCE_OPEN_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
MD_LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")
HTML_TAG_RE = re.compile(r"<[^>]+>")
SLUG_DROP_RE = re.compile(r"[^\w\- ]", re.UNICODE)
SECTION_ID_RE = re.compile(r"^ {0,3}###\s+(L[0-6]-[A-Z]+-\d{2})\b")
SECTION_END_RE = re.compile(r"^ {0,3}#{1,3}\s")
CLAIM_RE = re.compile(
    r"\b(compl(?:y|ies|ied|iant|iance)|conform(?:s|ed|ing|ant|ance)?"
    r"|certif(?:y|ies|ied|ication))\b",
    re.IGNORECASE,
)
NEGATION_RE = re.compile(r"\b(not|no|never|without|cannot|none|nor|neither)\b|n't\b", re.IGNORECASE)
CONTRAST_RE = re.compile(r"\b(?:yet|but|however|although|though)\b|;", re.IGNORECASE)
NEGATION_WINDOW = 8
LINK_TARGET_RE = re.compile(r"\]\([^)]*\)")
SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+|\|")

SKIP_PARTS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache"}
PROPOSAL_DIRS = ("docs/",)
CONTROL_MAP = "playbook/control-map.md"
BASELINES = "methodology/baselines.md"
TIERS = ("R1", "R2", "R3", "R4")
BASELINE_HEADER = ("ID", "Control", *TIERS)
BASELINE_VALUES = ("REQUIRED", "OPTIONAL")
DEFAULTS = ("C", "D")
GLOSSARY = "GLOSSARY.md"
FAMILY_HEADER = ("Family", "Meaning", "Layers")
RETIRED_HEADER = ("Retired ID", "Replaced by", "Since")
LAYER_RE = re.compile(r"\bL[0-6]\b")
AGENT_CONTROLS = "controls/agent-controls.md"
AGENT_FIELDS = ("Proves", "Test", "Fails if", "Sources")
AGENT_OWASP = "controls/agent-controls-owasp.md"
RISK_TAG_RE = re.compile(r"\b(?:ASI\d{2}|LA)\b")
TABLE_E_HEADER = ("Risk", "Name", "Controls")
TABLE_A_HEADER = ("ASI", "Item", "Our paraphrase", "Page", "Controls", "Disposition", "Rationale")
DISPOSITIONS = ("Verified", "Recommendation", "Deviation", "Not applicable")
TOP10_ITEMS = 86
TOP10_ITEMS_PER_RISK = {
    "ASI01": 9, "ASI02": 8, "ASI03": 9, "ASI04": 9, "ASI05": 7,
    "ASI06": 9, "ASI07": 9, "ASI08": 10, "ASI09": 9, "ASI10": 7,
}
ITEM_RE = re.compile(r"\d{2}\.\d+")
BRACKETED_RE = re.compile(r"\[[^\]]*\]")
TOTALS_RE = re.compile(r"^Totals:(.*)$", re.MULTILINE)
CITATION_RE = re.compile(r"\bASI(\d{2}) items? (\d+(?:(?:, | and | to )\d+)*)")
RELATED_RE = re.compile(r"Related, not mapped:.*?\)\.")


def repo_files(root: Path, suffixes: tuple[str, ...]) -> Iterator[Path]:
    """Yield files under ``root`` with one of ``suffixes``, never entering tool or VCS folders."""
    found = []
    for folder, dirnames, filenames in os.walk(root):
        dirnames[:] = [name for name in dirnames if name not in SKIP_PARTS]
        found.extend(Path(folder) / name for name in filenames if Path(name).suffix in suffixes)
    yield from sorted(found)


def rel(root: Path, path: Path) -> str:
    """Return ``path`` relative to ``root`` with forward slashes, for messages."""
    return path.relative_to(root).as_posix()


def scan_fences(text: str) -> tuple[list[tuple[int, str]], bool]:
    """Split ``text`` into numbered lines outside fenced code blocks and an unclosed-fence flag.

    Follows CommonMark: a fence opens with three or more backticks or tildes, and only a
    line of the same character, at least as long and with nothing after it, closes it.
    So a longer fence can show a shorter one, and a tilde fence can show backticks.
    Line numbers start at 1.
    """
    outside: list[tuple[int, str]] = []
    opener = ""
    for number, line in enumerate(text.splitlines(), start=1):
        match = FENCE_OPEN_RE.match(line)
        if not opener:
            if match:
                opener = match.group(1)
            else:
                outside.append((number, line))
        elif (match and match.group(1)[0] == opener[0] and len(match.group(1)) >= len(opener)
              and not line[match.end():].strip()):
            opener = ""
    return outside, bool(opener)


def outside_fences(text: str) -> list[str]:
    """Return the lines of ``text`` that are not inside fenced code blocks."""
    return [line for _, line in scan_fences(text)[0]]


def defined_ids(root: Path) -> dict[str, list[str]]:
    """Map each control ID defined in ``controls/*.md`` to the files that define it."""
    found: dict[str, list[str]] = {}
    for path in sorted((root / "controls").glob("*.md")):
        for line in outside_fences(path.read_text(encoding="utf-8")):
            match = ROW_ID_RE.match(line)
            if match:
                found.setdefault(match.group(1), []).append(rel(root, path))
    return found


def check_ids(root: Path) -> list[str]:
    """Check control IDs are unique, defined where cited, and listed in the control map."""
    problems: list[str] = []
    defined = defined_ids(root)
    for control_id, files in sorted(defined.items()):
        if len(files) > 1:
            problems.append(f"duplicate definition of {control_id} in {', '.join(files)}")
    retired = retired_ids(root)
    for old, new in sorted(retired.items()):
        if old in defined:
            problems.append(f"retired ID {old} is listed in {GLOSSARY} but still defined in "
                            f"{', '.join(defined[old])}")
        if new not in defined:
            problems.append(f"retired ID {old} is replaced by {new or '(nothing)'}, which is "
                            f"not a defined control")

    for path in repo_files(root, (".md", ".yaml", ".yml")):
        path_rel = rel(root, path)
        text = path.read_text(encoding="utf-8")
        for token in sorted(set(LOOSE_ID_RE.findall(text))):
            if not ID_RE.fullmatch(token):
                problems.append(
                    f"malformed control ID {token} in {path_rel} (expected L[0-6]-LETTERS-NN)"
                )
        if path_rel.startswith(PROPOSAL_DIRS):
            continue
        for control_id in sorted(set(ID_RE.findall(text))):
            if control_id not in defined and control_id not in retired:
                problems.append(f"undefined control ID {control_id} referenced in {path_rel}")

    control_map = root / CONTROL_MAP
    if not control_map.is_file():
        problems.append(f"{CONTROL_MAP} not found")
    else:
        mapped = set(ID_RE.findall(control_map.read_text(encoding="utf-8")))
        for control_id in sorted(set(defined) - mapped):
            problems.append(f"{control_id} is not listed in the control map ({CONTROL_MAP})")
    return problems


def retired_ids(root: Path) -> dict[str, str]:
    """Map each retired ID in ``GLOSSARY.md``'s Retired IDs table to the ID that replaced it.

    Returns an empty mapping when the glossary or the table is absent.
    """
    path = root / GLOSSARY
    if not path.is_file():
        return {}
    rows = table_rows(outside_fences(path.read_text(encoding="utf-8")), RETIRED_HEADER) or []
    retired: dict[str, str] = {}
    for cells in rows:
        old = ID_RE.findall(cells[0]) if cells else []
        new = ID_RE.findall(cells[1]) if len(cells) > 1 else []
        if old:
            retired[old[0]] = new[0] if new else ""
    return retired


def github_slug(heading: str) -> str:
    """Return the anchor GitHub generates for a heading's text."""
    text = MD_LINK_RE.sub(r"\1", heading)
    text = HTML_TAG_RE.sub("", text)
    return SLUG_DROP_RE.sub("", text.lower()).replace(" ", "-")


def anchors(path: Path) -> set[str]:
    """Return every heading anchor in a Markdown file, with GitHub's duplicate suffixes."""
    seen: dict[str, int] = {}
    result: set[str] = set()
    for line in outside_fences(path.read_text(encoding="utf-8")):
        match = HEADING_RE.match(line)
        if not match:
            continue
        slug = github_slug(match.group(1))
        count = seen.get(slug, 0)
        result.add(slug if count == 0 else f"{slug}-{count}")
        seen[slug] = count + 1
    return result


def link_targets(text: str) -> Iterator[str]:
    """Yield inline and reference-definition link targets outside code, angle brackets removed."""
    for line in outside_fences(text):
        line = INLINE_CODE_RE.sub("", line)
        targets = LINK_RE.findall(line)
        definition = REF_DEF_RE.match(line)
        if definition:
            targets.append(definition.group(1))
        for target in targets:
            yield target[1:-1] if target.startswith("<") and target.endswith(">") else target


def check_links(root: Path) -> list[str]:
    """Check every relative Markdown link and ``#anchor`` resolves inside the repository.

    A target starting with ``/`` is relative to the repository root, as GitHub renders it.
    """
    problems: list[str] = []
    cache: dict[Path, set[str]] = {}
    top = root.resolve()
    for path in repo_files(root, (".md",)):
        for target in link_targets(path.read_text(encoding="utf-8")):
            if SCHEME_RE.match(target):
                continue
            file_part, _, anchor = (unquote(part) for part in target.partition("#"))
            if not file_part:
                dest = path.resolve()
            elif file_part.startswith("/"):
                dest = (top / file_part.lstrip("/")).resolve()
            else:
                dest = (path.parent / file_part).resolve()
            where = f"{rel(root, path)} -> {target}"
            if not dest.is_relative_to(top):
                problems.append(f"link leaves the repository {where}")
            elif not dest.exists():
                problems.append(f"broken link {where}")
            elif anchor and dest.suffix == ".md":
                if anchor not in cache.setdefault(dest, anchors(dest)):
                    problems.append(f"missing anchor {where}")
    return problems


def check_fences(root: Path) -> list[str]:
    """Check every Markdown file has balanced code fences."""
    problems = []
    for path in repo_files(root, (".md",)):
        if scan_fences(path.read_text(encoding="utf-8"))[1]:
            problems.append(f"unclosed code fence in {rel(root, path)}")
    return problems


def check_yaml(root: Path) -> list[str]:
    """Check every YAML file parses."""
    problems = []
    for path in repo_files(root, (".yaml", ".yml")):
        try:
            yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as error:
            first = str(error).splitlines()[0]
            problems.append(f"invalid YAML in {rel(root, path)}: {first}")
    return problems


def check_baseline(root: Path) -> list[str]:
    """Check the baseline table: one row per defined control, allowed values, never dropping.

    A control REQUIRED at one risk tier must stay REQUIRED at every higher tier.
    """
    path = root / BASELINES
    if not path.is_file():
        return [f"{BASELINES} not found"]
    problems: list[str] = []
    seen: dict[str, int] = {}
    lines = outside_fences(path.read_text(encoding="utf-8"))
    headers = [line for line in lines if line.lstrip().startswith("| ID ")]
    expected = BASELINE_HEADER
    if not headers:
        problems.append(f"{BASELINES} has no table header starting '| ID '")
    for header in headers:
        found = tuple(split_row(header))
        if found != expected:
            problems.append(
                f"{BASELINES} header is {' | '.join(found)}; expected {' | '.join(expected)}"
            )
    for line in lines:
        match = ROW_ID_RE.match(line)
        if not match:
            continue
        control_id = match.group(1)
        seen[control_id] = seen.get(control_id, 0) + 1
        cells = split_row(line)[2:]
        if len(cells) != len(TIERS):
            problems.append(f"{control_id}: expected {len(TIERS)} tier columns, found {len(cells)}")
            continue
        required_from = ""
        for tier, value in zip(TIERS, cells, strict=True):
            if value not in BASELINE_VALUES:
                problems.append(f"{control_id}: {tier} value '{value}' is not REQUIRED or OPTIONAL")
            elif value == "REQUIRED":
                required_from = required_from or tier
            elif required_from:
                problems.append(f"{control_id}: REQUIRED at {required_from} but OPTIONAL at {tier}")
    defined = defined_ids(root)
    for control_id, count in sorted(seen.items()):
        if count > 1:
            problems.append(f"{control_id} has more than one baseline row")
        if control_id not in defined:
            problems.append(f"{control_id} has a baseline row but is not a defined control")
    for control_id in sorted(set(defined) - set(seen)):
        problems.append(f"{control_id} has no baseline row in {BASELINES}")
    return problems


def check_defaults(root: Path) -> list[str]:
    """Check every control row in ``controls/*.md`` ends with a Default of C or D."""
    problems = []
    for path in sorted((root / "controls").glob("*.md")):
        for line in outside_fences(path.read_text(encoding="utf-8")):
            match = ROW_ID_RE.match(line)
            if not match:
                continue
            last = line.strip().strip("|").split("|")[-1].strip()
            if last not in DEFAULTS:
                problems.append(
                    f"{match.group(1)} in {rel(root, path)} has no Default of C or D "
                    f"(last column is '{last[:30]}')"
                )
    return problems


FIELD_LABEL_RE = re.compile(r"^\s*(?:[-*]\s+)?\*\*[^*]+:?\*\*")


def field_label_present(lines: list[str], label: str) -> bool:
    """Return whether a bold field label such as ``**Proves:**`` starts any of ``lines``."""
    return field_content(lines, label) is not None


def field_content(lines: list[str], label: str) -> str | None:
    """Return the text of field ``label`` in ``lines``, or ``None`` when the label is absent.

    The text is what follows the label on its line plus the lines after it, up to the next
    bold field label; an empty string means the label is present but the field is empty.
    """
    pattern = re.compile(rf"^\s*(?:[-*]\s+)?\*\*{re.escape(label)}:?\*\*(.*)$")
    for index, line in enumerate(lines):
        match = pattern.match(line)
        if not match:
            continue
        parts = [match.group(1)]
        for following in lines[index + 1:]:
            if FIELD_LABEL_RE.match(following):
                break
            parts.append(following)
        return " ".join(part.strip() for part in parts).strip()
    return None


def check_fields(root: Path) -> list[str]:
    """Check the agent controls pair summary rows with complete ``### <ID>`` subsections.

    A subsection runs from its heading to the next heading of level one to three. The check
    passes when ``controls/agent-controls.md`` does not exist.
    """
    path = root / AGENT_CONTROLS
    if not path.is_file():
        return []
    lines = outside_fences(path.read_text(encoding="utf-8"))
    rows = [m.group(1) for m in map(ROW_ID_RE.match, lines) if m]
    sections = agent_sections(lines)
    problems: list[str] = []
    for control_id in rows:
        if control_id not in sections:
            problems.append(f"{control_id} is in the summary table but has no ### subsection "
                            f"in {AGENT_CONTROLS}")
    for control_id, bodies in sections.items():
        if control_id not in rows:
            problems.append(f"### {control_id} subsection has no summary table row "
                            f"in {AGENT_CONTROLS}")
        if len(bodies) > 1:
            problems.append(f"{control_id} has {len(bodies)} ### subsections in {AGENT_CONTROLS}")
        for body in bodies:
            contents = {label: field_content(body, label) for label in AGENT_FIELDS}
            missing = [label for label, text in contents.items() if text is None]
            empty = [label for label, text in contents.items() if text == ""]
            if missing:
                problems.append(f"{control_id} subsection lacks {', '.join(missing)}")
            if empty:
                problems.append(f"{control_id} subsection has empty {', '.join(empty)}")
    return problems


def claim_is_denied(before: str) -> bool:
    """Return whether a negation governs a claim word, given the sentence text before it."""
    clause = CONTRAST_RE.split(before)[-1]
    window = " ".join(clause.split()[-NEGATION_WINDOW:])
    return bool(NEGATION_RE.search(window))


def check_claims(root: Path) -> list[str]:
    """Check ``controls/agent-controls*.md`` for compliance, conformance or certification claims.

    A sentence is read within one line; each table cell is its own sentence. Link targets and
    inline code are ignored. A claim word (compliant, complies, conformance, certified and so
    on) passes only when a negation (``not``, ``no``, ``never``, ``without``, ``cannot``,
    ``none``, ``nor``, ``neither`` or ``n't``) governs it: one of the eight words before it,
    with no ``yet``, ``but``, ``however``, ``although``, ``though`` or ``;`` in between, as
    in "this is not a compliance claim".
    """
    problems: list[str] = []
    for path in sorted((root / "controls").glob("agent-controls*.md")):
        for number, line in scan_fences(path.read_text(encoding="utf-8"))[0]:
            text = INLINE_CODE_RE.sub("", LINK_TARGET_RE.sub("]", line))
            for sentence in SENTENCE_SPLIT_RE.split(text):
                for claim in CLAIM_RE.finditer(sentence):
                    if not claim_is_denied(sentence[:claim.start()]):
                        problems.append(f"{rel(root, path)}:{number}: '{claim.group(1)}' in a "
                                        f"sentence that does not deny the claim: "
                                        f"{sentence.strip()[:80]}")
    return problems


def split_row(line: str) -> list[str]:
    """Split a Markdown table row into stripped cells.

    Splits only on pipes that are not escaped with a backslash and not inside a backtick code
    span; the optional leading and trailing pipes do not make cells of their own.
    """
    cells: list[str] = []
    current: list[str] = []
    fence = ""
    index = 0
    text = line.strip()
    while index < len(text):
        char = text[index]
        if char == "\\" and index + 1 < len(text):
            current.append(text[index:index + 2])
            index += 2
            continue
        if char == "`":
            run = len(text[index:]) - len(text[index:].lstrip("`"))
            ticks = text[index:index + run]
            fence = "" if fence == ticks else (fence or ticks)
            current.append(ticks)
            index += run
            continue
        if char == "|" and not fence:
            cells.append("".join(current))
            current = []
        else:
            current.append(char)
        index += 1
    cells.append("".join(current))
    if text.startswith("|"):
        cells = cells[1:]
    if text.endswith("|") and not text.endswith("\\|") and cells:
        cells = cells[:-1]
    return [cell.strip() for cell in cells]


def is_separator(cells: list[str]) -> bool:
    """Return whether ``cells`` form a table separator row such as ``|---|:--:|``."""
    return bool(cells) and all(cell and set(cell) <= set(":-") for cell in cells)


def table_rows(lines: list[str], header: tuple[str, ...]) -> list[list[str]] | None:
    """Return the body rows of the first table in ``lines`` whose header cells are ``header``.

    Each row is a list of stripped cells (see ``split_row``). Only the line straight after the
    header is treated as the separator, so a row of empty cells is kept. The table ends at the
    first line that does not start with ``|``. Returns ``None`` when no such header exists.
    """
    for index, line in enumerate(lines):
        if not line.lstrip().startswith("|") or tuple(split_row(line)) != header:
            continue
        body = lines[index + 1:]
        if body and is_separator(split_row(body[0])):
            body = body[1:]
        rows = []
        for following in body:
            if not following.lstrip().startswith("|"):
                break
            rows.append(split_row(following))
        return rows
    return None


def summary_by_risk(root: Path) -> dict[str, set[str]]:
    """Invert the agent-controls summary table: map each ASI or LA tag to its control IDs."""
    by_risk: dict[str, set[str]] = {}
    for line in outside_fences((root / AGENT_CONTROLS).read_text(encoding="utf-8")):
        match = ROW_ID_RE.match(line)
        if not match:
            continue
        cells = split_row(line)
        for tag in RISK_TAG_RE.findall(cells[2] if len(cells) > 2 else ""):
            by_risk.setdefault(tag, set()).add(match.group(1))
    return by_risk


def check_table_e(root: Path) -> list[str]:
    """Check the appendix's Table E equals the inverted ASI tags of the agent-controls summary.

    Each Table E row names a risk (ASI01 to ASI10 or LA) and the controls whose summary-table
    ASI cell carries that tag; order does not matter. Every tagged risk needs exactly one row,
    and no row may name a risk no control is tagged with. The check passes when either
    ``controls/agent-controls.md`` or ``controls/agent-controls-owasp.md`` does not exist.
    """
    appendix = root / AGENT_OWASP
    if not appendix.is_file() or not (root / AGENT_CONTROLS).is_file():
        return []
    rows = table_rows(outside_fences(appendix.read_text(encoding="utf-8")), TABLE_E_HEADER)
    if rows is None:
        return [f"{AGENT_OWASP} has no Table E header '| {' | '.join(TABLE_E_HEADER)} |'"]
    expected = summary_by_risk(root)
    problems: list[str] = []
    seen: set[str] = set()
    for cells in rows:
        risk = cells[0]
        if risk in seen:
            problems.append(f"Table E has more than one row for {risk}")
            continue
        seen.add(risk)
        listed = set(ID_RE.findall(cells[2] if len(cells) > 2 else ""))
        if risk not in expected:
            problems.append(f"Table E row {risk} names a risk no control is tagged with "
                            f"in {AGENT_CONTROLS}")
            continue
        for control_id in sorted(expected[risk] - listed):
            problems.append(f"Table E row {risk} is missing {control_id}, which is tagged "
                            f"{risk} in {AGENT_CONTROLS}")
        for control_id in sorted(listed - expected[risk]):
            problems.append(f"Table E row {risk} lists {control_id}, which is not tagged "
                            f"{risk} in {AGENT_CONTROLS}")
    for risk in sorted(set(expected) - seen):
        problems.append(f"{risk} is tagged in {AGENT_CONTROLS} but has no Table E row")
    return problems


def counted_controls(cell: str) -> set[str]:
    """Return the control IDs in a Controls cell that are not inside ``[brackets]``."""
    return set(ID_RE.findall(BRACKETED_RE.sub("", cell)))


def table_a(root: Path) -> list[list[str]] | None:
    """Return the body rows of the appendix's Table A, or ``None`` when it has no Table A."""
    lines = outside_fences((root / AGENT_OWASP).read_text(encoding="utf-8"))
    return table_rows(lines, TABLE_A_HEADER)


def check_table_a(root: Path) -> list[str]:
    """Check Table A gives each OWASP Top 10 prevention item one allowed disposition.

    Table A must have exactly 86 rows (the prevention items of Top 10 v12.6), as many per risk
    as the source lists, each item number (``NN.N``, prefixed by its row's ASI number) exactly
    once and only the numbers the source defines, and each Disposition one of Verified,
    Recommendation, Deviation or Not applicable. A
    ``Totals:`` line must state the computed count of each disposition. When
    ``controls/agent-controls.md`` exists, every control counted for an item (not bracketed)
    must carry the row's ASI tag in the summary table. The check passes when
    ``controls/agent-controls-owasp.md`` does not exist.
    """
    appendix = root / AGENT_OWASP
    if not appendix.is_file():
        return []
    rows = table_a(root)
    if rows is None:
        return [f"{AGENT_OWASP} has no Table A header '| {' | '.join(TABLE_A_HEADER)} |'"]
    problems: list[str] = []
    if len(rows) != TOP10_ITEMS:
        problems.append(f"Table A has {len(rows)} rows; expected {TOP10_ITEMS}")
    tagged = summary_by_risk(root) if (root / AGENT_CONTROLS).is_file() else None
    per_risk: dict[str, int] = {}
    seen: set[str] = set()
    counts = dict.fromkeys(DISPOSITIONS, 0)
    for cells in rows:
        cells = cells + [""] * (len(TABLE_A_HEADER) - len(cells))
        risk, item, controls, disposition = cells[0], cells[1], cells[4], cells[5]
        per_risk[risk] = per_risk.get(risk, 0) + 1
        if item in seen:
            problems.append(f"Table A lists item {item} more than once")
        seen.add(item)
        if not ITEM_RE.fullmatch(item):
            problems.append(f"Table A item '{item}' does not have the format NN.N")
        elif f"ASI{item.split('.')[0]}" != risk:
            problems.append(f"Table A item {item} is in the {risk} row; its prefix names "
                            f"another risk")
        if disposition in counts:
            counts[disposition] += 1
        else:
            problems.append(f"Table A item {item} has disposition '{disposition}'; expected "
                            f"one of {', '.join(DISPOSITIONS)}")
        if tagged is not None:
            for control_id in sorted(counted_controls(controls) - tagged.get(risk, set())):
                problems.append(f"Table A item {item} counts {control_id}, which is not tagged "
                                f"{risk} in {AGENT_CONTROLS}; bracket it or fix the tag")
    expected_items = {f"{risk[3:]}.{number}" for risk, count in TOP10_ITEMS_PER_RISK.items()
                      for number in range(1, count + 1)}
    for item in sorted(seen - expected_items):
        if ITEM_RE.fullmatch(item):
            problems.append(f"Table A item {item} is not one of the Top 10 v12.6 prevention items")
    for item in sorted(expected_items - seen):
        problems.append(f"Table A is missing Top 10 v12.6 prevention item {item}")
    for risk, expected in TOP10_ITEMS_PER_RISK.items():
        if per_risk.get(risk, 0) != expected:
            problems.append(f"Table A has {per_risk.get(risk, 0)} rows for {risk}; the source "
                            f"lists {expected}")
    stated = TOTALS_RE.search(appendix.read_text(encoding="utf-8"))
    computed = ", ".join(f"{count} {name}" for name, count in counts.items())
    if not stated:
        problems.append(f"{AGENT_OWASP} has no 'Totals:' line; expected 'Totals: {computed}.'")
    elif stated.group(1).strip().rstrip(".") != computed:
        problems.append(f"Table A Totals line says '{stated.group(1).strip()}'; computed "
                        f"'{computed}'")
    return problems


def cited_items(sources: str) -> set[str]:
    """Return the Top 10 items (``NN.N``) a Sources text cites as mapped.

    Reads the normalised phrasings ``ASInn item N``, ``ASInn items N and M``, ``ASInn items
    N, M and K`` and ``ASInn items N to M``. Text from ``Related, not mapped:`` up to the end
    of its sentence (the first ``).``) is ignored, as are risks cited without an item.
    """
    found: set[str] = set()
    for risk, listing in CITATION_RE.findall(RELATED_RE.sub("", sources)):
        for part in re.split(r", | and ", listing):
            first, _, last = part.partition(" to ")
            for number in range(int(first), int(last or first) + 1):
                found.add(f"{risk}.{number}")
    return found


def agent_sections(lines: list[str]) -> dict[str, list[list[str]]]:
    """Map each ``### <ID>`` subsection in ``lines`` to its bodies (one per occurrence).

    A subsection runs from its heading to the next heading of level one to three.
    """
    sections: dict[str, list[list[str]]] = {}
    current: list[str] | None = None
    for line in lines:
        match = SECTION_ID_RE.match(line)
        if match:
            current = []
            sections.setdefault(match.group(1), []).append(current)
        elif SECTION_END_RE.match(line):
            current = None
        elif current is not None:
            current.append(line)
    return sections


def check_sources(root: Path) -> list[str]:
    """Check Table A and the agent controls' Sources lines cite the same Top 10 items.

    A control counted for a Table A item (not bracketed) must cite that item in its Sources
    field, outside any ``Related, not mapped`` part; and every item a control cites as mapped
    must have a Table A row that counts that control. The check passes when either file is
    absent or the appendix has no Table A (``table_a`` reports that).
    """
    if not (root / AGENT_OWASP).is_file() or not (root / AGENT_CONTROLS).is_file():
        return []
    rows = table_a(root)
    if rows is None:
        return []
    lines = outside_fences((root / AGENT_CONTROLS).read_text(encoding="utf-8"))
    cited = {
        control_id: cited_items(field_content(bodies[0], "Sources") or "")
        for control_id, bodies in agent_sections(lines).items()
    }
    counted: dict[str, set[str]] = {}
    problems: list[str] = []
    for cells in rows:
        if len(cells) < len(TABLE_A_HEADER):
            continue
        item = cells[1]
        counted[item] = counted_controls(cells[4])
        for control_id in sorted(counted[item]):
            if control_id in cited and item not in cited[control_id]:
                problems.append(f"Table A item {item} counts {control_id}, but its Sources do "
                                f"not cite ASI{item.replace('.', ' item ')}")
    for control_id, items in sorted(cited.items()):
        for item in sorted(items):
            if control_id not in counted.get(item, set()):
                problems.append(f"{control_id} Sources cite ASI{item.replace('.', ' item ')} "
                                f"({item}), but Table A does not count {control_id} for it")
    return problems


def family(control_id: str) -> str:
    """Return the family of a control ID: its middle segment, such as ``SEM`` in L0-SEM-01."""
    return control_id.split("-")[1]


def check_glossary(root: Path) -> list[str]:
    """Check ``GLOSSARY.md``'s family table lists exactly the families of the defined controls.

    The table is the first one whose header is ``Family | Meaning | Layers``; a family cell may
    be wrapped in backticks. Each family in the catalogue needs exactly one row, each row must
    name a family that at least one defined control uses, and its Layers cell must name exactly
    the layers (L0 to L6) of that family's controls. An empty row is reported.
    """
    path = root / GLOSSARY
    if not path.is_file():
        return [f"{GLOSSARY} not found"]
    rows = table_rows(outside_fences(path.read_text(encoding="utf-8")), FAMILY_HEADER)
    if rows is None:
        return [f"{GLOSSARY} has no family table with header '| {' | '.join(FAMILY_HEADER)} |'"]
    problems: list[str] = []
    listed: dict[str, set[str]] = {}
    for number, cells in enumerate(rows, start=1):
        name = cells[0].strip("`").strip() if cells else ""
        if not name:
            problems.append(f"row {number} of the {GLOSSARY} family table is empty")
            continue
        if name in listed:
            problems.append(f"family {name} is listed more than once in {GLOSSARY}")
        listed[name] = set(LAYER_RE.findall(cells[2] if len(cells) > 2 else ""))
    used: dict[str, list[str]] = {}
    for control_id in defined_ids(root):
        used.setdefault(family(control_id), []).append(control_id)
    for name, ids in sorted(used.items()):
        if name not in listed:
            problems.append(f"family {name} (used by {', '.join(sorted(ids))}) has no row in "
                            f"the {GLOSSARY} family table")
            continue
        layers = {control_id.split("-")[0] for control_id in ids}
        if listed[name] != layers:
            problems.append(f"family {name} lists layers {', '.join(sorted(listed[name])) or '-'} "
                            f"in {GLOSSARY}; its controls are in {', '.join(sorted(layers))}")
    for name in sorted(set(listed) - set(used)):
        problems.append(f"{GLOSSARY} lists family {name}, but no control in controls/*.md uses it")
    return problems


CHECKS: dict[str, Callable[[Path], list[str]]] = {
    "ids": check_ids,
    "links": check_links,
    "fences": check_fences,
    "yaml": check_yaml,
    "baseline": check_baseline,
    "defaults": check_defaults,
    "fields": check_fields,
    "claims": check_claims,
    "table_a": check_table_a,
    "table_e": check_table_e,
    "sources": check_sources,
    "glossary": check_glossary,
}


def main(argv: list[str] | None = None) -> int:
    """Run the named checks (all by default) and print one line per result."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent,
                        help="repository root (default: this script's repository)")
    parser.add_argument("checks", nargs="*", metavar="CHECK",
                        help=f"checks to run: {', '.join(CHECKS)} (default: all)")
    args = parser.parse_args(argv)

    unknown = [name for name in args.checks if name not in CHECKS]
    if unknown:
        print(f"unknown check(s): {', '.join(unknown)}; known: {', '.join(CHECKS)}",
              file=sys.stderr)
        return 2

    failed = False
    for name in args.checks or list(CHECKS):
        problems = CHECKS[name](args.root)
        if problems:
            failed = True
            for problem in problems:
                print(f"FAIL {name}: {problem}")
        else:
            print(f"PASS {name}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
