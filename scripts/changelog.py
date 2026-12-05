#!/usr/bin/env python3
"""Changelog fragments: one file per pull request, folded into CHANGELOG.md at release.

Every pull request used to add a line at the top of CHANGELOG.md's [Unreleased] section, so
any two open pull requests conflicted there after each merge. Instead, a pull request adds
``changelog.d/<topic>.<type>.md`` holding its ``- `` entries, where <type> is one of added,
changed, deprecated, removed, fixed or security. New files never conflict.

    changelog.py check                 # fragment names and contents are valid
    changelog.py preview               # print [Unreleased] as the next release will show it
    changelog.py release VERSION DATE  # fold [Unreleased] and the fragments into a version

``release`` rewrites CHANGELOG.md and deletes the fragments; commit both.
"""

from __future__ import annotations

import datetime as dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TYPES = ("added", "changed", "deprecated", "removed", "fixed", "security")
NAME = re.compile(r"^[a-z0-9][a-z0-9-]*\.(" + "|".join(TYPES) + r")\.md$")
UNRELEASED = "## [Unreleased]"
POINTER = ("Pending changes are files in [`changelog.d/`](changelog.d/), one per pull request; "
           "`python3 {tool} preview` shows them as a section.")


def fragments(root: Path) -> list[Path]:
    """The fragment files, in name order (the folder's README is not one)."""
    folder = root / "changelog.d"
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.glob("*.md") if p.name != "README.md")


def check(root: Path) -> list[str]:
    """Problems with the fragments: a bad name, or text that is not a list of entries."""
    errors = []
    for path in fragments(root):
        if not NAME.match(path.name):
            errors.append(f"{path.name}: name it <topic>.<type>.md, type one of {', '.join(TYPES)}")
            continue
        lines = [ln for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
        if not lines or not lines[0].startswith("- ") or any(
                not ln.startswith(("- ", "  ")) for ln in lines):
            errors.append(f"{path.name}: write one or more '- ' entries "
                          "(continuation lines indented)")
    return errors


def _split(changelog: str) -> tuple[str, list[str], str]:
    """(text up to the [Unreleased] heading, the section's lines, the rest from the next one)."""
    body_start = changelog.index(UNRELEASED) + len(UNRELEASED)
    nxt = changelog.find("\n## [", body_start)
    end = len(changelog) if nxt == -1 else nxt + 1
    body = changelog[body_start:end].strip("\n").splitlines()
    return changelog[:body_start] + "\n", body, changelog[end:]


def _parse(lines: list[str]) -> tuple[list[str], dict[str, list[str]]]:
    """A section's free text and its entries by type."""
    intro: list[str] = []
    by_type: dict[str, list[str]] = {t: [] for t in TYPES}
    current = None
    for line in lines:
        if line.startswith("### "):
            current = line[4:].strip().lower()
            by_type.setdefault(current, [])
        elif current:
            if line.strip():
                by_type[current].append(line)
        elif line.strip() and not line.startswith("Pending changes are files in"):
            intro.append(line)
    return intro, by_type


def _sections(lines: list[str], root: Path) -> tuple[list[str], dict[str, list[str]]]:
    """The section's free text and its entries by type, with the fragments' entries appended."""
    intro, by_type = _parse(lines)
    for path in fragments(root):
        text = path.read_text(encoding="utf-8")
        by_type[path.name.split(".")[-2]] += [ln for ln in text.splitlines() if ln.strip()]
    return intro, by_type


def render(intro: list[str], by_type: dict[str, list[str]]) -> str:
    """The section's text: free text first, then one heading per type that has entries."""
    parts = ["\n".join(intro)] if intro else []
    parts += [f"### {kind.capitalize()}\n" + "\n".join(entries)
              for kind, entries in by_type.items() if entries]
    return "\n\n".join(parts)


def preview(root: Path) -> str:
    """[Unreleased] as the next release will show it."""
    _, lines, _ = _split((root / "CHANGELOG.md").read_text(encoding="utf-8"))
    return render(*_sections(lines, root))


def release(root: Path, version: str, date: str, tool: str) -> None:
    """Move [Unreleased] and the fragments under the version, then delete the fragments.

    Run again for the same version (a fragment merged while the release was being prepared),
    it adds to that version's section and keeps its date instead of writing a second heading.
    """
    path = root / "CHANGELOG.md"
    head, lines, rest = _split(path.read_text(encoding="utf-8"))
    intro, by_type = _sections(lines, root)
    heading = f"## [{version}] - {date}"
    if rest.startswith(f"## [{version}]"):
        heading, _, rest = rest.partition("\n")
        nxt = rest.find("\n## [")
        end = len(rest) if nxt == -1 else nxt + 1
        old_intro, old = _parse(rest[:end].strip("\n").splitlines())
        rest = rest[end:]
        intro = old_intro + [line for line in intro if line not in old_intro]
        by_type = {kind: old.get(kind, []) + by_type.get(kind, []) for kind in {**old, **by_type}}
    body = render(intro, by_type)
    path.write_text(f"{head}\n{POINTER.format(tool=tool)}\n\n{heading}\n\n{body}\n\n{rest}",
                    encoding="utf-8")
    for frag in fragments(root):
        frag.unlink()


VERSION = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+")
HEADING = re.compile(r"^## \[([0-9]+\.[0-9]+\.[0-9]+)\]", re.MULTILINE)


def _key(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def release_problem(root: Path, version: str, date: str) -> str | None:
    """Why ``release VERSION DATE`` must not run, or None.

    The version must be X.Y.Z (the catalogue export reads only such headings) and not older
    than the newest release, and the date a real YYYY-MM-DD. A version that is already
    released may be released again only while it is the newest section, to fold in a
    fragment merged during its preparation; adding to an older section would rewrite a
    published release.
    """
    try:
        valid_date = (re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", date)
                      and dt.date.fromisoformat(date))
    except ValueError:
        valid_date = False
    if not VERSION.fullmatch(version) or not valid_date:
        return f"usage: release X.Y.Z YYYY-MM-DD, not {version!r} {date!r}"
    _, _, rest = _split((root / "CHANGELOG.md").read_text(encoding="utf-8"))
    if f"\n## [{version}]" in f"\n{rest}" and not rest.startswith(f"## [{version}]"):
        return f"{version} is already released and is not the newest section; release a new version"
    newest = HEADING.search(rest)
    if newest and _key(version) < _key(newest.group(1)):
        return f"{version} is older than the newest release {newest.group(1)}"
    if not preview(root).strip():
        return "nothing to release"
    return None


def main(argv: list[str], root: Path = ROOT) -> int:
    """Run one command; 0 on success, 1 when it fails, 2 for a usage error."""
    command, args = (argv[0], argv[1:]) if argv else ("", [])
    if (command, len(args)) not in {("check", 0), ("preview", 0), ("release", 2)}:
        print(__doc__, file=sys.stderr)
        return 2
    if command == "preview":
        print(preview(root))
        return 0
    errors = check(root)
    for e in errors:
        print(f"changelog.d/{e}", file=sys.stderr)
    if command == "check" or errors:
        print(f"changelog: {len(fragments(root))} fragment(s), {'FAIL' if errors else 'PASS'}")
        return 1 if errors else 0
    version, date = args
    problem = release_problem(root, version, date)
    if problem:
        print(f"changelog: {problem}", file=sys.stderr)
        return 2 if problem.startswith("usage") else 1
    release(root, *args, tool=Path(__file__).resolve().relative_to(ROOT).as_posix())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
