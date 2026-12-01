"""Tests for scripts/check_docs.py, each on a small synthetic repository."""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "scripts" / "check_docs.py"
_spec = importlib.util.spec_from_file_location("check_docs", SCRIPT)
check_docs = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check_docs)

CONTROLS = """# Controls
| ID | Control | Pass | Default |
|---|---|---|---|
| L0-SEM-01 | Semantics | Owner-approved glossary | C |
| L2-ID-01 | Identity | Wrong IDs rejected | C |
"""
CONTROL_MAP = "| Protocol | Controls |\n|---|---|\n| Spec | L0-SEM-01, L2-ID-01 |\n"


def make_repo(tmp_path: Path, files: dict[str, str]) -> Path:
    """Write ``files`` (relative path -> text) under ``tmp_path`` and return it."""
    base = {"controls/README.md": CONTROLS, "playbook/control-map.md": CONTROL_MAP}
    base.update(files)
    for rel, text in base.items():
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return tmp_path


def test_ids_passes_clean_repo(tmp_path):
    root = make_repo(tmp_path, {"README.md": "Uses L0-SEM-01 and L2-ID-01.\n"})
    assert check_docs.check_ids(root) == []


def test_ids_flags_duplicate(tmp_path):
    root = make_repo(tmp_path, {"controls/extra.md": "| L2-ID-01 | Again | x | C |\n"})
    problems = check_docs.check_ids(root)
    assert any("duplicate" in p and "L2-ID-01" in p for p in problems)


def test_ids_flags_undefined_reference(tmp_path):
    root = make_repo(tmp_path, {"README.md": "See L9-XX-99 and L4-NEW-07.\n"})
    problems = check_docs.check_ids(root)
    assert any("L4-NEW-07" in p and "undefined" in p for p in problems)


def test_ids_flags_undefined_reference_in_yaml(tmp_path):
    root = make_repo(tmp_path, {"profiles/x.yaml": "controls: [L5-NEW-03]\n"})
    assert any("L5-NEW-03" in p for p in check_docs.check_ids(root))


def test_ids_ignores_proposal_docs(tmp_path):
    root = make_repo(tmp_path, {"docs/superpowers/specs/d.md": "Proposes L1-COM-08.\n"})
    assert check_docs.check_ids(root) == []


def test_ids_flags_missing_from_control_map(tmp_path):
    root = make_repo(tmp_path, {"playbook/control-map.md": "| Spec | L0-SEM-01 |\n"})
    problems = check_docs.check_ids(root)
    assert any("L2-ID-01" in p and "control map" in p for p in problems)


def test_ids_finds_definitions(tmp_path):
    root = make_repo(tmp_path, {})
    assert set(check_docs.defined_ids(root)) == {"L0-SEM-01", "L2-ID-01"}


def test_links_flags_missing_file(tmp_path):
    root = make_repo(tmp_path, {"README.md": "[gone](docs/missing.md)\n"})
    problems = check_docs.check_links(root)
    assert any("docs/missing.md" in p for p in problems)


def test_links_flags_bad_anchor(tmp_path):
    root = make_repo(
        tmp_path,
        {"a.md": "# Title\n## Real section\n", "README.md": "[x](a.md#no-such-section)\n"},
    )
    problems = check_docs.check_links(root)
    assert any("no-such-section" in p for p in problems)


def test_links_accepts_heading_anchor(tmp_path):
    root = make_repo(
        tmp_path,
        {
            "controls/agent.md": "### L1-EXP-06 Least-agency exposure\n## Proves, tests & fails\n",
            "README.md": (
                "[a](controls/agent.md#l1-exp-06-least-agency-exposure) "
                "[b](controls/agent.md#proves-tests--fails)\n"
            ),
        },
    )
    assert check_docs.check_links(root) == []


def test_links_accepts_same_file_and_duplicate_anchors(tmp_path):
    root = make_repo(
        tmp_path, {"README.md": "## Notes\n## Notes\n[x](#notes) [y](#notes-1)\n"}
    )
    assert check_docs.check_links(root) == []


def test_links_ignores_external_and_code_fences(tmp_path):
    text = "[w](https://example.org/x.md)\n```\n[not a link](nowhere.md)\n```\n"
    root = make_repo(tmp_path, {"README.md": text})
    assert check_docs.check_links(root) == []


def test_slug_matches_github_rules():
    assert check_docs.github_slug("L1-EXP-06 Least-agency exposure") == (
        "l1-exp-06-least-agency-exposure"
    )
    assert check_docs.github_slug("What's **new** in `v2`?") == "whats-new-in-v2"


def test_fences_flags_unclosed_fence(tmp_path):
    root = make_repo(tmp_path, {"README.md": "```\ncode\n"})
    problems = check_docs.check_fences(root)
    assert any("unclosed" in p and "README.md" in p for p in problems)


def test_fences_passes_balanced(tmp_path):
    root = make_repo(tmp_path, {"README.md": "```mermaid\nflowchart\n```\n"})
    assert check_docs.check_fences(root) == []


def test_yaml_flags_invalid(tmp_path):
    root = make_repo(tmp_path, {"profiles/bad.yaml": "a: [unclosed\n"})
    problems = check_docs.check_yaml(root)
    assert any("bad.yaml" in p for p in problems)


def test_yaml_passes_valid(tmp_path):
    root = make_repo(tmp_path, {"profiles/ok.yaml": "a: [1, 2]\n"})
    assert check_docs.check_yaml(root) == []


def run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args], capture_output=True, text=True, check=False
    )


def test_cli_unknown_check_exits_2(tmp_path):
    result = run_cli("--root", str(make_repo(tmp_path, {})), "nonsense")
    assert result.returncode == 2
    assert "nonsense" in result.stderr


def test_cli_fail_exits_1_and_names_problem(tmp_path):
    root = make_repo(tmp_path, {"README.md": "[gone](missing.md)\n"})
    result = run_cli("--root", str(root), "links")
    assert result.returncode == 1
    assert "FAIL links:" in result.stdout and "missing.md" in result.stdout


def test_cli_pass_exits_0_and_reports_each_check(tmp_path):
    rows = (
        "| L0-SEM-01 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |\n"
        "| L2-ID-01 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    result = run_cli("--root", str(baseline_repo(tmp_path, rows)))
    assert result.returncode == 0
    for name in ("ids", "links", "fences", "yaml", "baseline", "defaults"):
        assert f"PASS {name}" in result.stdout


def test_fences_accepts_longer_fence_containing_shorter(tmp_path):
    text = "````md\n```\nexample\n```\n````\n"
    root = make_repo(tmp_path, {"README.md": text})
    assert check_docs.check_fences(root) == []


def test_fences_accepts_tilde_fence_containing_backticks(tmp_path):
    root = make_repo(tmp_path, {"README.md": "~~~\n```\n~~~\n"})
    assert check_docs.check_fences(root) == []


def test_links_still_checked_after_nested_fence(tmp_path):
    text = "````md\n```\n````\n[gone](missing.md)\n"
    root = make_repo(tmp_path, {"README.md": text})
    assert any("missing.md" in p for p in check_docs.check_links(root))


def test_links_resolves_repo_root_relative(tmp_path):
    root = make_repo(tmp_path, {"docs/a.md": "[map](/playbook/control-map.md)\n"})
    assert check_docs.check_links(root) == []


def test_links_flags_target_outside_repo(tmp_path):
    (tmp_path / "outside.md").write_text("x", encoding="utf-8")
    repo = tmp_path / "repo"
    root = make_repo(repo, {"README.md": "[out](../outside.md) [abs](/etc/hostname)\n"})
    problems = check_docs.check_links(root)
    assert any("../outside.md" in p for p in problems)
    assert any("/etc/hostname" in p for p in problems)


def test_links_accepts_percent_encoded_and_angle_brackets(tmp_path):
    root = make_repo(
        tmp_path,
        {
            "my file.md": "## Big idea\n",
            "README.md": "[a](my%20file.md#big-idea) [b](<my file.md>)\n",
        },
    )
    assert check_docs.check_links(root) == []


def test_links_ignores_inline_code(tmp_path):
    root = make_repo(tmp_path, {"README.md": "Write `[x](nowhere.md)` to link.\n"})
    assert check_docs.check_links(root) == []


def test_links_checks_reference_definitions(tmp_path):
    root = make_repo(tmp_path, {"README.md": "See [ref].\n\n[ref]: missing-ref.md\n"})
    assert any("missing-ref.md" in p for p in check_docs.check_links(root))


def test_ids_flags_malformed_id(tmp_path):
    root = make_repo(tmp_path, {"README.md": "See L2-A11Y-01 and L1-AB-100.\n"})
    problems = check_docs.check_ids(root)
    assert any("malformed" in p and "L2-A11Y-01" in p for p in problems)
    assert any("malformed" in p and "L1-AB-100" in p for p in problems)


def test_repo_files_skips_tool_folders(tmp_path):
    root = make_repo(tmp_path, {".venv/lib/x.md": "[gone](nowhere.md)\n"})
    assert all(".venv" not in str(p) for p in check_docs.repo_files(root, (".md",)))


BASELINE_HEAD = "| ID | R1 | R2 | R3 | R4 |\n|---|---|---|---|---|\n"


def baseline_repo(tmp_path: Path, rows: str) -> Path:
    return make_repo(tmp_path, {"methodology/baselines.md": "# Baselines\n" + BASELINE_HEAD + rows})


def test_baseline_passes_complete_table(tmp_path):
    rows = (
        "| L0-SEM-01 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |\n"
        "| L2-ID-01 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    assert check_docs.check_baseline(baseline_repo(tmp_path, rows)) == []


def test_baseline_flags_missing_control(tmp_path):
    rows = "| L2-ID-01 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    problems = check_docs.check_baseline(baseline_repo(tmp_path, rows))
    assert any("L0-SEM-01" in p and "no baseline row" in p for p in problems)


def test_baseline_flags_undefined_control(tmp_path):
    rows = (
        "| L0-SEM-01 | OPTIONAL | OPTIONAL | OPTIONAL | REQUIRED |\n"
        "| L2-ID-01 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
        "| L3-NEW-09 | OPTIONAL | OPTIONAL | OPTIONAL | OPTIONAL |\n"
    )
    problems = check_docs.check_baseline(baseline_repo(tmp_path, rows))
    assert any("L3-NEW-09" in p and "not a defined control" in p for p in problems)


def test_baseline_flags_duplicate_row(tmp_path):
    rows = (
        "| L0-SEM-01 | OPTIONAL | OPTIONAL | OPTIONAL | REQUIRED |\n"
        "| L0-SEM-01 | OPTIONAL | OPTIONAL | OPTIONAL | REQUIRED |\n"
        "| L2-ID-01 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    problems = check_docs.check_baseline(baseline_repo(tmp_path, rows))
    assert any("L0-SEM-01" in p and "more than one" in p for p in problems)


def test_baseline_flags_unknown_value(tmp_path):
    rows = (
        "| L0-SEM-01 | Required | REQUIRED | REQUIRED | REQUIRED |\n"
        "| L2-ID-01 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    problems = check_docs.check_baseline(baseline_repo(tmp_path, rows))
    assert any("Required" in p and "L0-SEM-01" in p for p in problems)


def test_baseline_flags_required_dropping(tmp_path):
    rows = (
        "| L0-SEM-01 | REQUIRED | OPTIONAL | REQUIRED | REQUIRED |\n"
        "| L2-ID-01 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    problems = check_docs.check_baseline(baseline_repo(tmp_path, rows))
    assert any("L0-SEM-01" in p and "R2" in p for p in problems)


def test_baseline_flags_missing_file(tmp_path):
    problems = check_docs.check_baseline(make_repo(tmp_path, {}))
    assert any("methodology/baselines.md" in p for p in problems)


def test_baseline_flags_wrong_header(tmp_path):
    rows = (
        "| L0-SEM-01 | REQUIRED | REQUIRED | REQUIRED | OPTIONAL |\n"
        "| L2-ID-01 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    text = "# Baselines\n| ID | R4 | R3 | R2 | R1 |\n|---|---|---|---|---|\n" + rows
    root = make_repo(tmp_path, {"methodology/baselines.md": text})
    assert any("header" in p for p in check_docs.check_baseline(root))


def test_baseline_flags_wrong_column_count(tmp_path):
    rows = (
        "| L0-SEM-01 | OPTIONAL | REQUIRED | REQUIRED |\n"
        "| L2-ID-01 | REQUIRED | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    problems = check_docs.check_baseline(baseline_repo(tmp_path, rows))
    assert any("L0-SEM-01" in p and "columns" in p for p in problems)
    assert any("L2-ID-01" in p and "columns" in p for p in problems)


def test_baseline_flags_drop_across_an_invalid_cell(tmp_path):
    rows = (
        "| L0-SEM-01 | REQUIRED | Required | OPTIONAL | REQUIRED |\n"
        "| L2-ID-01 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    problems = check_docs.check_baseline(baseline_repo(tmp_path, rows))
    assert any("L0-SEM-01" in p and "R3" in p and "OPTIONAL" in p for p in problems)


def test_defaults_passes_when_every_row_has_c_or_r(tmp_path):
    assert check_docs.check_defaults(make_repo(tmp_path, {})) == []


def test_defaults_flags_missing_column(tmp_path):
    extra = "| ID | Control | Check |\n|---|---|---|\n| L4-NEW-09 | New | Some check |\n"
    problems = check_docs.check_defaults(make_repo(tmp_path, {"controls/extra.md": extra}))
    assert any("L4-NEW-09" in p and "Default" in p for p in problems)


def test_defaults_flags_unknown_value(tmp_path):
    extra = (
        "| ID | Control | Check | Default |\n|---|---|---|---|\n"
        "| L4-NEW-09 | New | x | Maybe |\n"
    )
    problems = check_docs.check_defaults(make_repo(tmp_path, {"controls/extra.md": extra}))
    assert any("L4-NEW-09" in p and "Maybe" in p for p in problems)


def test_ids_ignores_definitions_inside_code_fences(tmp_path):
    example = "```markdown\n| L4-XYZ-99 | Example | x | C |\n```\n"
    root = make_repo(tmp_path, {"controls/example.md": example})
    assert "L4-XYZ-99" not in check_docs.defined_ids(root)


def test_links_ignores_footnote_definitions(tmp_path):
    root = make_repo(tmp_path, {"README.md": "Claim.[^1]\n\n[^1]: See the 2025 review.\n"})
    assert check_docs.check_links(root) == []
