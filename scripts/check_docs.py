#!/usr/bin/env python3
"""Documentation integrity checks for the assurance framework; the CI gate for its docs.

The framework is a set of Markdown documents whose value depends on cross-references
holding: a control ID cited in a profile must exist in the catalogue, every catalogue
control must be reachable from the control-to-protocol map, and links between documents
must resolve. This module makes those checks the CI gate for the documentation.

Invariants:

* Control IDs match ``L[0-6]-[A-Z]+-NN`` and are defined only as the first column of a
  table row in ``controls/*.md``.
* Design proposals under ``docs/superpowers/``, when present, may cite IDs that do not
  exist yet; they are exempt from the undefined-reference check and from nothing else.
* Every control row in ``controls/*.md`` ends with its Default: C (blocks on a critical
  path) or R (criticality decided from risk).
* Every defined control has exactly one row in ``methodology/baselines.md``, valued REQUIRED
  or OPTIONAL per risk tier R1-R4, and REQUIRED never drops at a higher tier.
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

SKIP_PARTS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".pytest_cache"}
PROPOSAL_DIRS = ("docs/superpowers",)
CONTROL_MAP = "playbook/control-map.md"
BASELINES = "methodology/baselines.md"
TIERS = ("R1", "R2", "R3", "R4")
BASELINE_VALUES = ("REQUIRED", "OPTIONAL")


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


def scan_fences(text: str) -> tuple[list[str], bool]:
    """Split ``text`` into the lines outside fenced code blocks and an unclosed-fence flag.

    Follows CommonMark: a fence opens with three or more backticks or tildes, and only a
    line of the same character, at least as long and with nothing after it, closes it.
    So a longer fence can show a shorter one, and a tilde fence can show backticks.
    """
    outside: list[str] = []
    opener = ""
    for line in text.splitlines():
        match = FENCE_OPEN_RE.match(line)
        if not opener:
            if match:
                opener = match.group(1)
            else:
                outside.append(line)
        elif (match and match.group(1)[0] == opener[0] and len(match.group(1)) >= len(opener)
              and not line[match.end():].strip()):
            opener = ""
    return outside, bool(opener)


def outside_fences(text: str) -> list[str]:
    """Return the lines of ``text`` that are not inside fenced code blocks."""
    return scan_fences(text)[0]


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
            if control_id not in defined:
                problems.append(f"undefined control ID {control_id} referenced in {path_rel}")

    control_map = root / CONTROL_MAP
    if not control_map.is_file():
        problems.append(f"{CONTROL_MAP} not found")
    else:
        mapped = set(ID_RE.findall(control_map.read_text(encoding="utf-8")))
        for control_id in sorted(set(defined) - mapped):
            problems.append(f"{control_id} is not listed in the control map ({CONTROL_MAP})")
    return problems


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
    expected = ("ID", *TIERS)
    if not headers:
        problems.append(f"{BASELINES} has no table header starting '| ID '")
    for header in headers:
        found = tuple(cell.strip() for cell in header.strip().strip("|").split("|"))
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
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")][1:]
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
    """Check every control row in ``controls/*.md`` ends with a Default of C or R."""
    problems = []
    for path in sorted((root / "controls").glob("*.md")):
        for line in outside_fences(path.read_text(encoding="utf-8")):
            match = ROW_ID_RE.match(line)
            if not match:
                continue
            last = line.strip().strip("|").split("|")[-1].strip()
            if last not in ("C", "R"):
                problems.append(
                    f"{match.group(1)} in {rel(root, path)} has no Default of C or R "
                    f"(last column is '{last[:30]}')"
                )
    return problems


CHECKS: dict[str, Callable[[Path], list[str]]] = {
    "ids": check_ids,
    "links": check_links,
    "fences": check_fences,
    "yaml": check_yaml,
    "baseline": check_baseline,
    "defaults": check_defaults,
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
