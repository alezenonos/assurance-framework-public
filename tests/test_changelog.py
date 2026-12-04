"""scripts/changelog.py: pull requests add changelog fragments; a release folds them in."""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("changelog", ROOT / "scripts" / "changelog.py")
changelog = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(changelog)

LOG = """# Changelog

Intro.

## [Unreleased]

Pending changes are files in [`changelog.d/`](changelog.d/), one per pull request.

### Fixed
- An old fix.

## [0.1.0] - 2026-01-01

### Added
- The start.
"""


def _repo(tmp_path, **frags):
    (tmp_path / "CHANGELOG.md").write_text(LOG)
    (tmp_path / "changelog.d").mkdir()
    (tmp_path / "changelog.d" / "README.md").write_text("How to write a fragment.\n")
    for name, text in frags.items():
        (tmp_path / "changelog.d" / name).write_text(text)
    return tmp_path


def test_release_folds_fragments_and_existing_entries_under_the_version(tmp_path):
    root = _repo(tmp_path, **{"lean.added.md": "- **`lean`:** signals.\n  More detail.\n",
                              "conflicts.fixed.md": "- Fewer conflicts.\n"})
    assert changelog.main(["release", "0.2.0", "2026-12-04"], root) == 0
    text = (root / "CHANGELOG.md").read_text()
    assert text.startswith("# Changelog\n\nIntro.\n\n## [Unreleased]\n\nPending changes are")
    assert ("## [0.2.0] - 2026-12-04\n\n### Added\n- **`lean`:** signals.\n  More detail.\n\n"
            "### Fixed\n- An old fix.\n- Fewer conflicts.\n\n## [0.1.0] - 2026-01-01\n") in text
    assert [p.name for p in (root / "changelog.d").iterdir()] == ["README.md"]


def test_check_rejects_a_bad_name_or_text_that_is_not_entries(tmp_path, capsys):
    root = _repo(tmp_path, **{"x.misc.md": "- a\n", "y.added.md": "prose\n",
                              "z.changed.md": "- fine\n"})
    assert changelog.main(["check"], root) == 1
    err = capsys.readouterr().err
    assert "x.misc.md: name it" in err and "y.added.md: write one or more" in err
    assert "z.changed" not in err
    assert changelog.main(["release", "0.2.0", "2026-12-04"], root) == 1
    assert (root / "CHANGELOG.md").read_text() == LOG


def test_preview_shows_the_next_release_and_nothing_pending_refuses_to_release(tmp_path, capsys):
    root = _repo(tmp_path, **{"a.security.md": "- Safer.\n"})
    assert changelog.main(["preview"], root) == 0
    assert capsys.readouterr().out == "### Fixed\n- An old fix.\n\n### Security\n- Safer.\n"
    (root / "CHANGELOG.md").write_text(LOG.replace("### Fixed\n- An old fix.\n", ""))
    (root / "changelog.d" / "a.security.md").unlink()
    assert changelog.main(["release", "0.2.0", "2026-12-04"], root) == 1
    assert changelog.main(["bogus"], root) == 2


def test_this_repository_uses_fragments():
    assert changelog.check(ROOT) == []
    assert "changelog.d/" in (ROOT / "CHANGELOG.md").read_text().split("## [0.")[0]


def test_releasing_the_same_version_again_adds_to_its_section(tmp_path):
    root = _repo(tmp_path, **{"a.added.md": "- First.\n"})
    assert changelog.main(["release", "0.2.0", "2026-12-04"], root) == 0
    (root / "changelog.d" / "b.added.md").write_text("- Merged while preparing.\n")
    (root / "changelog.d" / "c.security.md").write_text("- Safer.\n")
    assert changelog.main(["release", "0.2.0", "2026-12-09"], root) == 0
    text = (root / "CHANGELOG.md").read_text()
    assert text.count("## [0.2.0]") == 1 and "2026-12-09" not in text
    assert ("## [0.2.0] - 2026-12-04\n\n### Added\n- First.\n- Merged while preparing.\n\n"
            "### Fixed\n- An old fix.\n\n### Security\n- Safer.\n\n## [0.1.0]") in text
