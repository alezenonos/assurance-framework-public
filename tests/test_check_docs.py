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
FAMILY_HEAD = "| Family | Meaning | Layers |\n|---|---|---|\n"
GLOSSARY = (
    "# Glossary\n" + FAMILY_HEAD
    + "| SEM | Semantics | L0 |\n"
    + "| `ID` | Identity | L2 |\n"
)
RETIRED = "\n## Retired IDs\n| Retired ID | Replaced by | Since |\n|---|---|---|\n"


def make_repo(tmp_path: Path, files: dict[str, str]) -> Path:
    """Write ``files`` (relative path -> text) under ``tmp_path`` and return it."""
    base = {
        "controls/README.md": CONTROLS,
        "playbook/control-map.md": CONTROL_MAP,
        "GLOSSARY.md": GLOSSARY,
    }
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
    root = make_repo(tmp_path, {"docs/specs/d.md": "Proposes L1-COM-08.\n"})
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
        "| L0-SEM-01 | Name | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |\n"
        "| L2-ID-01 | Name | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    result = run_cli("--root", str(baseline_repo(tmp_path, rows)))
    assert result.returncode == 0
    for name in check_docs.CHECKS:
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


BASELINE_HEAD = "| ID | Control | R1 | R2 | R3 | R4 |\n|---|---|---|---|---|---|\n"


def baseline_repo(tmp_path: Path, rows: str) -> Path:
    return make_repo(tmp_path, {"methodology/baselines.md": "# Baselines\n" + BASELINE_HEAD + rows})


def test_baseline_passes_complete_table(tmp_path):
    rows = (
        "| L0-SEM-01 | Name | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |\n"
        "| L2-ID-01 | Name | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    assert check_docs.check_baseline(baseline_repo(tmp_path, rows)) == []


def test_baseline_flags_missing_control(tmp_path):
    rows = "| L2-ID-01 | Name | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    problems = check_docs.check_baseline(baseline_repo(tmp_path, rows))
    assert any("L0-SEM-01" in p and "no baseline row" in p for p in problems)


def test_baseline_flags_undefined_control(tmp_path):
    rows = (
        "| L0-SEM-01 | Name | OPTIONAL | OPTIONAL | OPTIONAL | REQUIRED |\n"
        "| L2-ID-01 | Name | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
        "| L3-NEW-09 | Name | OPTIONAL | OPTIONAL | OPTIONAL | OPTIONAL |\n"
    )
    problems = check_docs.check_baseline(baseline_repo(tmp_path, rows))
    assert any("L3-NEW-09" in p and "not a defined control" in p for p in problems)


def test_baseline_flags_duplicate_row(tmp_path):
    rows = (
        "| L0-SEM-01 | Name | OPTIONAL | OPTIONAL | OPTIONAL | REQUIRED |\n"
        "| L0-SEM-01 | Name | OPTIONAL | OPTIONAL | OPTIONAL | REQUIRED |\n"
        "| L2-ID-01 | Name | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    problems = check_docs.check_baseline(baseline_repo(tmp_path, rows))
    assert any("L0-SEM-01" in p and "more than one" in p for p in problems)


def test_baseline_flags_unknown_value(tmp_path):
    rows = (
        "| L0-SEM-01 | Name | Required | REQUIRED | REQUIRED | REQUIRED |\n"
        "| L2-ID-01 | Name | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    problems = check_docs.check_baseline(baseline_repo(tmp_path, rows))
    assert any("Required" in p and "L0-SEM-01" in p for p in problems)


def test_baseline_flags_required_dropping(tmp_path):
    rows = (
        "| L0-SEM-01 | Name | REQUIRED | OPTIONAL | REQUIRED | REQUIRED |\n"
        "| L2-ID-01 | Name | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    problems = check_docs.check_baseline(baseline_repo(tmp_path, rows))
    assert any("L0-SEM-01" in p and "R2" in p for p in problems)


def test_baseline_flags_missing_file(tmp_path):
    problems = check_docs.check_baseline(make_repo(tmp_path, {}))
    assert any("methodology/baselines.md" in p for p in problems)


def test_baseline_flags_wrong_header(tmp_path):
    rows = (
        "| L0-SEM-01 | Name | REQUIRED | REQUIRED | REQUIRED | OPTIONAL |\n"
        "| L2-ID-01 | Name | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    text = "# Baselines\n| ID | R4 | R3 | R2 | R1 |\n|---|---|---|---|---|\n" + rows
    root = make_repo(tmp_path, {"methodology/baselines.md": text})
    assert any("header" in p for p in check_docs.check_baseline(root))


def test_baseline_flags_wrong_column_count(tmp_path):
    rows = (
        "| L0-SEM-01 | Name | OPTIONAL | REQUIRED | REQUIRED |\n"
        "| L2-ID-01 | Name | REQUIRED | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    problems = check_docs.check_baseline(baseline_repo(tmp_path, rows))
    assert any("L0-SEM-01" in p and "columns" in p for p in problems)
    assert any("L2-ID-01" in p and "columns" in p for p in problems)


def test_baseline_flags_drop_across_an_invalid_cell(tmp_path):
    rows = (
        "| L0-SEM-01 | Name | REQUIRED | Required | OPTIONAL | REQUIRED |\n"
        "| L2-ID-01 | Name | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    problems = check_docs.check_baseline(baseline_repo(tmp_path, rows))
    assert any("L0-SEM-01" in p and "R3" in p and "OPTIONAL" in p for p in problems)


def test_defaults_passes_when_every_row_has_c_or_d(tmp_path):
    extra = "| ID | Control | Check | Default |\n|---|---|---|---|\n| L4-NEW-09 | New | x | D |\n"
    assert check_docs.check_defaults(make_repo(tmp_path, {"controls/extra.md": extra})) == []


def test_defaults_flags_the_retired_values_r_and_p(tmp_path):
    for value in ("R", "P"):
        extra = (
            "| ID | Control | Check | Default |\n|---|---|---|---|\n"
            f"| L4-NEW-09 | New | x | {value} |\n"
        )
        root = make_repo(tmp_path / value, {"controls/extra.md": extra})
        problems = check_docs.check_defaults(root)
        assert any("L4-NEW-09" in p and "C or D" in p for p in problems)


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


AGENT_HEAD = "| ID | Control | ASI | Default |\n|---|---|---|---|\n"


def agent_section(control_id: str, labels: tuple[str, ...] = ()) -> str:
    labels = labels or ("Proves", "Test", "Fails if", "Sources")
    body = "".join(f"**{label}:** text.\n\n" for label in labels)
    return f"### {control_id} Name\n{body}"


def agent_repo(tmp_path: Path, text: str) -> Path:
    return make_repo(tmp_path, {"controls/agent-controls.md": text})


def test_fields_passes_complete_file(tmp_path):
    text = (
        "# Agent controls\n" + AGENT_HEAD
        + "| L1-EXP-06 | Exposure | ASI02 LA | C |\n| L2-INT-09 | Intent | ASI01 | C |\n"
        + "## Runtime gates\n" + agent_section("L1-EXP-06") + agent_section("L2-INT-09")
    )
    assert check_docs.check_fields(agent_repo(tmp_path, text)) == []


def test_fields_passes_when_file_absent(tmp_path):
    assert check_docs.check_fields(make_repo(tmp_path, {})) == []


def test_fields_flags_row_without_subsection(tmp_path):
    text = (
        AGENT_HEAD + "| L1-EXP-06 | Exposure | ASI02 | C |\n| L2-INT-09 | Intent | ASI01 | C |\n"
        + agent_section("L1-EXP-06")
    )
    problems = check_docs.check_fields(agent_repo(tmp_path, text))
    assert len(problems) == 1
    assert "L2-INT-09" in problems[0] and "subsection" in problems[0]


def test_fields_flags_subsection_without_row(tmp_path):
    text = (
        AGENT_HEAD + "| L1-EXP-06 | Exposure | ASI02 | C |\n"
        + agent_section("L1-EXP-06") + agent_section("L2-INT-09")
    )
    problems = check_docs.check_fields(agent_repo(tmp_path, text))
    assert len(problems) == 1
    assert "L2-INT-09" in problems[0] and "summary table" in problems[0]


def test_fields_flags_duplicate_subsection(tmp_path):
    text = (
        AGENT_HEAD + "| L1-EXP-06 | Exposure | ASI02 | C |\n"
        + agent_section("L1-EXP-06") + agent_section("L1-EXP-06")
    )
    problems = check_docs.check_fields(agent_repo(tmp_path, text))
    assert any("L1-EXP-06" in p and "2" in p for p in problems)


def test_fields_flags_missing_label(tmp_path):
    text = (
        AGENT_HEAD + "| L1-EXP-06 | Exposure | ASI02 | C |\n"
        + agent_section("L1-EXP-06", ("Proves", "Test", "Sources"))
        + "## Next section\n**Fails if:** belongs to no control.\n"
    )
    problems = check_docs.check_fields(agent_repo(tmp_path, text))
    assert len(problems) == 1
    assert "L1-EXP-06" in problems[0] and "Fails if" in problems[0]


def test_fields_ignores_example_inside_code_fence(tmp_path):
    text = (
        AGENT_HEAD + "| L1-EXP-06 | Exposure | ASI02 | C |\n" + agent_section("L1-EXP-06")
        + "```\n### L2-INT-09 Example only\n```\n"
    )
    assert check_docs.check_fields(agent_repo(tmp_path, text)) == []


def test_claims_flags_compliance_wording(tmp_path):
    root = agent_repo(tmp_path, "# Agent controls\nThese controls are OWASP compliant.\n")
    problems = check_docs.check_claims(root)
    assert len(problems) == 1
    assert "agent-controls.md:2" in problems[0] and "compliant" in problems[0]


def test_claims_flags_each_word_in_appendix(tmp_path):
    text = (
        "Conformance is shown here. A certified mapping.\n"
        "| ASI01 | Certification follows | x |\n"
    )
    root = make_repo(tmp_path, {"controls/agent-controls-owasp.md": text})
    problems = check_docs.check_claims(root)
    assert len(problems) == 3
    assert all("agent-controls-owasp.md" in p for p in problems)


def test_claims_accepts_negated_sentences(tmp_path):
    text = (
        "This is not a compliance claim. It implies no certification. "
        "It never asserts conformance. Mapped without any certified status.\n"
    )
    assert check_docs.check_claims(agent_repo(tmp_path, text)) == []


def test_claims_negation_counts_only_in_its_own_sentence(tmp_path):
    text = "Nothing is adopted, not yet. The set is OWASP compliant.\n"
    problems = check_docs.check_claims(agent_repo(tmp_path, text))
    assert len(problems) == 1 and "compliant" in problems[0]


def test_claims_negation_needs_a_whole_word(tmp_path):
    text = "Notification of compliance is sent.\n"
    assert len(check_docs.check_claims(agent_repo(tmp_path, text))) == 1


def test_claims_reads_only_agent_controls_files(tmp_path):
    root = make_repo(
        tmp_path,
        {
            "controls/regulated-controls.md": "Legal compliance obligations are tracked.\n",
            "README.md": "Compliance is out of scope.\n",
        },
    )
    assert check_docs.check_claims(root) == []


def test_fields_flags_empty_field(tmp_path):
    body = (
        "### L1-EXP-06 Name\n**Proves:** text.\n\n**Test:** text.\n\n"
        "**Fails if:**\n\n**Sources:** x.\n"
    )
    text = AGENT_HEAD + "| L1-EXP-06 | Exposure | ASI02 | C |\n" + body
    problems = check_docs.check_fields(agent_repo(tmp_path, text))
    assert len(problems) == 1
    assert "L1-EXP-06" in problems[0] and "Fails if" in problems[0] and "empty" in problems[0]


def test_fields_accepts_label_followed_by_bullets(tmp_path):
    body = (
        "### L1-EXP-06 Name\n**Proves:** text.\n\n**Test:**\n- step.\n\n"
        "**Fails if:**\n- condition;\n\n**Sources:** x.\n"
    )
    text = AGENT_HEAD + "| L1-EXP-06 | Exposure | ASI02 | C |\n" + body
    assert check_docs.check_fields(agent_repo(tmp_path, text)) == []


def test_claims_flags_verb_forms(tmp_path):
    text = "These controls conform to OWASP. The set complies with ACS. It certifies agents.\n"
    assert len(check_docs.check_claims(agent_repo(tmp_path, text))) == 3


def test_claims_negation_must_govern_the_claim(tmp_path):
    text = "Not reviewed by OWASP, yet the set is fully compliant with it.\n"
    assert len(check_docs.check_claims(agent_repo(tmp_path, text))) == 1


def test_claims_accepts_other_denials(tmp_path):
    text = (
        "It cannot be read as a compliance claim. This isn't a compliance claim. "
        "It makes neither a compliance nor a certification claim. None of this is certification.\n"
    )
    assert check_docs.check_claims(agent_repo(tmp_path, text)) == []


def test_claims_ignores_link_targets_and_inline_code(tmp_path):
    text = "See [the rules](rules/compliance.md) and the `certified` flag.\n"
    assert check_docs.check_claims(agent_repo(tmp_path, text)) == []


def test_claims_contrast_word_ends_the_negation(tmp_path):
    text = "Not tested, but compliant. Never audited; certified anyway.\n"
    assert len(check_docs.check_claims(agent_repo(tmp_path, text))) == 2


def test_links_ignore_link_examples_in_double_backtick_code(tmp_path):
    root = make_repo(tmp_path, {"README.md": "Write ``[example](missing.md)`` for a link.\n"})
    assert check_docs.check_links(root) == []


def test_claims_ignore_words_in_double_backtick_code(tmp_path):
    text = "Set the ``compliant`` flag only in tests.\n"
    assert check_docs.check_claims(agent_repo(tmp_path, text)) == []


SUMMARY = (
    "# Agent controls\n" + AGENT_HEAD
    + "| L0-TIER-08 | Tiers | ASI01 ASI02 LA | C |\n"
    + "| L1-EXP-06 | Exposure | ASI01 LA | C |\n"
    + "| L4-STR-18 | Strata | — | C |\n"
)
TABLE_E_HEAD = "| Risk | Name | Controls |\n|---|---|---|\n"


def owasp_repo(tmp_path: Path, appendix: str, summary: str = SUMMARY) -> Path:
    return make_repo(
        tmp_path,
        {"controls/agent-controls.md": summary, "controls/agent-controls-owasp.md": appendix},
    )


def test_table_e_passes_matching_rows_in_any_order(tmp_path):
    appendix = (
        "## Table E\n" + TABLE_E_HEAD
        + "| ASI01 | Goal | L1-EXP-06, L0-TIER-08 |\n"
        + "| ASI02 | Tools | L0-TIER-08 |\n"
        + "| LA | Least agency | L0-TIER-08, L1-EXP-06 |\n"
    )
    assert check_docs.check_table_e(owasp_repo(tmp_path, appendix)) == []


def test_table_e_passes_when_either_file_is_absent(tmp_path):
    assert check_docs.check_table_e(make_repo(tmp_path, {})) == []
    root = make_repo(tmp_path, {"controls/agent-controls.md": SUMMARY})
    assert check_docs.check_table_e(root) == []


def test_table_e_flags_a_missing_and_an_extra_control(tmp_path):
    appendix = (
        TABLE_E_HEAD
        + "| ASI01 | Goal | L1-EXP-06 |\n"
        + "| ASI02 | Tools | L0-TIER-08, L1-EXP-06 |\n"
        + "| LA | Least agency | L0-TIER-08, L1-EXP-06 |\n"
    )
    problems = check_docs.check_table_e(owasp_repo(tmp_path, appendix))
    assert len(problems) == 2
    assert any("ASI01" in p and "L0-TIER-08" in p and "missing" in p for p in problems)
    assert any("ASI02" in p and "L1-EXP-06" in p and "not tagged" in p for p in problems)


def test_table_e_flags_missing_and_extra_risk_rows(tmp_path):
    appendix = (
        TABLE_E_HEAD
        + "| ASI01 | Goal | L1-EXP-06, L0-TIER-08 |\n"
        + "| ASI02 | Tools | L0-TIER-08 |\n"
        + "| ASI03 | Identity | L1-EXP-06 |\n"
    )
    problems = check_docs.check_table_e(owasp_repo(tmp_path, appendix))
    assert len(problems) == 2
    assert any("LA" in p and "no Table E row" in p for p in problems)
    assert any("ASI03" in p and "no control" in p for p in problems)


def test_table_e_flags_duplicate_risk_row(tmp_path):
    appendix = (
        TABLE_E_HEAD
        + "| ASI01 | Goal | L1-EXP-06, L0-TIER-08 |\n"
        + "| ASI01 | Goal | L1-EXP-06, L0-TIER-08 |\n"
        + "| ASI02 | Tools | L0-TIER-08 |\n"
        + "| LA | Least agency | L0-TIER-08, L1-EXP-06 |\n"
    )
    problems = check_docs.check_table_e(owasp_repo(tmp_path, appendix))
    assert len(problems) == 1 and "ASI01" in problems[0] and "more than one" in problems[0]


def test_table_e_flags_missing_table(tmp_path):
    problems = check_docs.check_table_e(owasp_repo(tmp_path, "# Appendix\nNo tables.\n"))
    assert len(problems) == 1 and "Table E" in problems[0]


TABLE_A_HEAD = (
    "| ASI | Item | Our paraphrase | Page | Controls | Disposition | Rationale |\n"
    "|---|---|---|---|---|---|---|\n"
)
ITEM_COUNTS = {1: 9, 2: 8, 3: 9, 4: 9, 5: 7, 6: 9, 7: 9, 8: 10, 9: 9, 10: 7}
ALL_RISKS = " ".join(f"ASI{n:02d}" for n in ITEM_COUNTS)
TAGGED_SUMMARY = (
    "# Agent controls\n" + AGENT_HEAD
    + f"| L1-EXP-06 | Exposure | {ALL_RISKS} LA | C |\n"
    + "| L2-INT-09 | Intent | ASI01 | C |\n"
)
Row = tuple[str, str, str, str]


def full_rows() -> list[Row]:
    return [
        (f"ASI{asi:02d}", f"{asi:02d}.{n}", "L1-EXP-06", "Verified")
        for asi, count in ITEM_COUNTS.items()
        for n in range(1, count + 1)
    ]


def table_a(rows: list[Row], totals: str | None = None) -> str:
    body = "".join(f"| {a} | {i} | x | 1 | {c} | {d} | y |\n" for a, i, c, d in rows)
    if totals is None:
        counts = [sum(r[3] == d for r in rows) for d in check_docs.DISPOSITIONS]
        totals = "Totals: " + ", ".join(
            f"{n} {d}" for n, d in zip(counts, check_docs.DISPOSITIONS, strict=True)
        ) + "."
    return "## Table A\n" + TABLE_A_HEAD + body + "\n" + totals + "\n"


def check_a(tmp_path: Path, rows: list[Row], totals: str | None = None) -> list[str]:
    root = owasp_repo(tmp_path, table_a(rows, totals), TAGGED_SUMMARY)
    return check_docs.check_table_a(root)


def test_table_a_passes_86_rows_with_allowed_dispositions(tmp_path):
    rows = full_rows()
    for index, disposition in ((0, "Recommendation"), (1, "Deviation"), (2, "Not applicable")):
        rows[index] = rows[index][:3] + (disposition,)
    assert check_a(tmp_path, rows) == []


def test_table_a_passes_when_appendix_absent(tmp_path):
    assert check_docs.check_table_a(make_repo(tmp_path, {})) == []


def test_table_a_flags_wrong_row_count_overall_and_per_risk(tmp_path):
    problems = check_a(tmp_path, full_rows()[:-1])
    assert len(problems) == 3
    assert any("missing" in p and "10.7" in p for p in problems)
    assert any("85" in p and "86" in p for p in problems)
    assert any("ASI10" in p and "6" in p and "7" in p for p in problems)


def test_table_a_flags_unknown_disposition_and_duplicate_item(tmp_path):
    rows = full_rows()
    rows[1] = ("ASI01", "01.1", "L1-EXP-06", "Verified")
    rows[5] = rows[5][:3] + ("Partial",)
    problems = check_a(tmp_path, rows)
    assert len(problems) == 3
    assert any("missing" in p and "01.2" in p for p in problems)
    assert any("01.6" in p and "Partial" in p for p in problems)
    assert any("01.1" in p and "more than once" in p for p in problems)


def test_table_a_flags_bad_item_format_and_wrong_prefix(tmp_path):
    rows = full_rows()
    rows[9] = ("ASI02", "02-1", "L1-EXP-06", "Verified")
    rows[25] = ("ASI03", "04.10", "L1-EXP-06", "Verified")
    problems = check_a(tmp_path, rows)
    assert any("02-1" in p and "format" in p for p in problems)
    assert any("missing" in p and "02.1" in p for p in problems)
    assert any("04.10" in p and "ASI03" in p for p in problems)


def test_table_a_flags_totals_that_do_not_match(tmp_path):
    totals = "Totals: 85 Verified, 1 Recommendation, 0 Deviation, 0 Not applicable."
    problems = check_a(tmp_path, full_rows(), totals)
    assert len(problems) == 1 and "Totals" in problems[0]


def test_table_a_flags_missing_totals_line(tmp_path):
    problems = check_a(tmp_path, full_rows(), "No totals here.")
    assert len(problems) == 1 and "Totals" in problems[0]


def test_table_a_flags_counted_control_without_the_risk_tag(tmp_path):
    rows = full_rows()
    rows[10] = ("ASI02", "02.2", "L2-INT-09", "Verified")
    rows[11] = ("ASI02", "02.3", "L1-EXP-06 [L2-INT-09]", "Verified")
    problems = check_a(tmp_path, rows)
    assert len(problems) == 1
    assert "02.2" in problems[0] and "L2-INT-09" in problems[0] and "ASI02" in problems[0]


def test_table_a_flags_missing_table(tmp_path):
    problems = check_docs.check_table_a(owasp_repo(tmp_path, "# Appendix\n"))
    assert len(problems) == 1 and "Table A" in problems[0]


def test_table_rows_respects_escaped_pipes_and_code_spans():
    lines = ["| A | B |", "|---|---|", r"| a \| b | `x | y` |", "| | |", "after"]
    rows = check_docs.table_rows(lines, ("A", "B"))
    assert rows == [[r"a \| b", "`x | y`"], ["", ""]]


def sources_repo(tmp_path: Path, rows: list[Row]) -> Path:
    def section(control_id: str, sources: str) -> str:
        return (f"### {control_id} Name\n**Proves:** p.\n\n**Test:** t.\n\n"
                f"**Fails if:** f.\n\n**Sources:** {sources}\n\n")
    summary = (
        TAGGED_SUMMARY
        + section("L1-EXP-06", "Top 10 v12.6: ASI01 items 1 and 2 (p. 10); ASI02 item 3 "
                               "(p. 14). Related, not mapped: ASI01 item 3 (p. 10). Other: x.")
        + section("L2-INT-09", "Top 10 v12.6: ASI01 items 1 to 3 (p. 10). Other: y.")
    )
    return owasp_repo(tmp_path, table_a(rows), summary)


SOURCE_ROWS: list[Row] = [
    ("ASI01", "01.1", "L1-EXP-06, L2-INT-09", "Verified"),
    ("ASI01", "01.2", "L1-EXP-06, L2-INT-09", "Verified"),
    ("ASI01", "01.3", "L2-INT-09 [L1-EXP-06]", "Verified"),
    ("ASI02", "02.3", "L1-EXP-06", "Verified"),
]


def test_sources_passes_when_rows_and_citations_agree(tmp_path):
    assert check_docs.check_sources(sources_repo(tmp_path, SOURCE_ROWS)) == []


def test_sources_passes_when_either_file_is_absent(tmp_path):
    assert check_docs.check_sources(make_repo(tmp_path, {})) == []


def test_sources_flags_counted_control_that_does_not_cite_the_item(tmp_path):
    rows = list(SOURCE_ROWS)
    rows[2] = ("ASI01", "01.3", "L2-INT-09, L1-EXP-06", "Verified")
    problems = check_docs.check_sources(sources_repo(tmp_path, rows))
    assert len(problems) == 1
    assert "01.3" in problems[0] and "L1-EXP-06" in problems[0] and "cite" in problems[0]


def test_sources_flags_cited_item_the_control_is_not_counted_for(tmp_path):
    rows = list(SOURCE_ROWS)
    rows[1] = ("ASI01", "01.2", "L1-EXP-06", "Verified")
    problems = check_docs.check_sources(sources_repo(tmp_path, rows))
    assert len(problems) == 1
    assert "01.2" in problems[0] and "L2-INT-09" in problems[0] and "Table A" in problems[0]


def test_cited_items_parses_each_phrasing_and_skips_related():
    text = (
        "origin: x. Top 10 v12.6: ASI03 items 1, 5 and 9 (p. 17); ASI04 items 1 to 3 (p. 20); "
        "ASI08 item 10 (p. 32). Related, not mapped: ASI06 item 1 (p. 25). Securing v2: y."
    )
    assert check_docs.cited_items(text) == {
        "03.1", "03.5", "03.9", "04.1", "04.2", "04.3", "08.10",
    }


def test_table_a_flags_item_outside_the_expected_set(tmp_path):
    rows = full_rows()
    index = next(i for i, row in enumerate(rows) if row[1] == "01.9")
    rows[index] = ("ASI01", "01.10") + rows[index][2:]
    problems = check_a(tmp_path, rows)
    assert any("01.10" in p and "not one of" in p for p in problems)
    assert any("01.9" in p and "missing" in p for p in problems)


def test_baseline_flags_a_table_without_the_control_column(tmp_path):
    text = (
        "# Baselines\n| ID | R1 | R2 | R3 | R4 |\n|---|---|---|---|---|\n"
        "| L0-SEM-01 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |\n"
        "| L2-ID-01 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    root = make_repo(tmp_path, {"methodology/baselines.md": text})
    problems = check_docs.check_baseline(root)
    assert any("header" in p and "Control" in p for p in problems)


def test_baseline_accepts_tables_split_by_layer(tmp_path):
    text = (
        "# Baselines\n## L0\n" + BASELINE_HEAD
        + "| L0-SEM-01 | [Agreed semantics](x.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |\n"
        + "## L2\n" + BASELINE_HEAD
        + "| L2-ID-01 | Entity integrity | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    root = make_repo(tmp_path, {"methodology/baselines.md": text})
    assert check_docs.check_baseline(root) == []


def test_glossary_passes_when_families_match(tmp_path):
    assert check_docs.check_glossary(make_repo(tmp_path, {})) == []


def test_glossary_flags_a_catalogue_family_without_an_entry(tmp_path):
    extra = "| ID | Control | Check | Default |\n|---|---|---|---|\n| L4-NEW-09 | New | x | C |\n"
    problems = check_docs.check_glossary(make_repo(tmp_path, {"controls/extra.md": extra}))
    assert any("NEW" in p and "L4-NEW-09" in p and "GLOSSARY.md" in p for p in problems)


def test_glossary_flags_an_entry_for_a_family_no_control_uses(tmp_path):
    glossary = GLOSSARY + "| GEO | Geography | L4 |\n"
    problems = check_docs.check_glossary(make_repo(tmp_path, {"GLOSSARY.md": glossary}))
    assert any("GEO" in p and "no control" in p for p in problems)


def test_glossary_flags_a_family_listed_twice(tmp_path):
    glossary = GLOSSARY + "| SEM | Semantics again | L0 |\n"
    problems = check_docs.check_glossary(make_repo(tmp_path, {"GLOSSARY.md": glossary}))
    assert any("SEM" in p and "more than once" in p for p in problems)


def test_glossary_flags_missing_file_and_missing_table(tmp_path):
    root = make_repo(tmp_path, {})
    (root / "GLOSSARY.md").unlink()
    assert any("GLOSSARY.md not found" in p for p in check_docs.check_glossary(root))
    root = make_repo(tmp_path, {"GLOSSARY.md": "# Glossary\nNo table.\n"})
    assert any("family table" in p for p in check_docs.check_glossary(root))


def test_glossary_ignores_families_cited_only_in_prose(tmp_path):
    root = make_repo(tmp_path, {"README.md": "L9 is not a layer; L4-OLD-01 is prose.\n"})
    assert check_docs.check_glossary(root) == []


def test_ids_accepts_a_retired_id_listed_in_the_glossary(tmp_path):
    glossary = GLOSSARY + RETIRED + "| L2-OLD-01 | L2-ID-01 | v0.2.0 |\n"
    root = make_repo(tmp_path, {"GLOSSARY.md": glossary, "notes.md": "Old: L2-OLD-01.\n"})
    assert check_docs.check_ids(root) == []


def test_ids_flags_a_retired_id_not_listed(tmp_path):
    root = make_repo(tmp_path, {"GLOSSARY.md": GLOSSARY + RETIRED, "notes.md": "L2-OLD-01\n"})
    assert any("L2-OLD-01" in p and "undefined" in p for p in check_docs.check_ids(root))


def test_ids_flags_a_retired_id_that_is_still_defined(tmp_path):
    glossary = GLOSSARY + RETIRED + "| L2-ID-01 | L0-SEM-01 | v0.2.0 |\n"
    problems = check_docs.check_ids(make_repo(tmp_path, {"GLOSSARY.md": glossary}))
    assert any("L2-ID-01" in p and "retired" in p and "defined" in p for p in problems)


def test_ids_flags_a_retired_id_replaced_by_an_undefined_id(tmp_path):
    glossary = GLOSSARY + RETIRED + "| L2-OLD-01 | L2-NEW-02 | v0.2.0 |\n"
    problems = check_docs.check_ids(make_repo(tmp_path, {"GLOSSARY.md": glossary}))
    assert any("L2-OLD-01" in p and "L2-NEW-02" in p for p in problems)


def test_baseline_reads_rows_with_escaped_pipes_and_code_spans(tmp_path):
    text = (
        "# Baselines\n" + BASELINE_HEAD
        + "| L0-SEM-01 | Agreed \\| semantics | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |\n"
        + "| L2-ID-01 | `a|b` identity | REQUIRED | REQUIRED | REQUIRED | REQUIRED |\n"
    )
    root = make_repo(tmp_path, {"methodology/baselines.md": text})
    assert check_docs.check_baseline(root) == []


def test_glossary_reports_an_empty_row_without_crashing(tmp_path):
    glossary = GLOSSARY + "|\n"
    problems = check_docs.check_glossary(make_repo(tmp_path, {"GLOSSARY.md": glossary}))
    assert any("empty" in p for p in problems)


def test_glossary_flags_layers_that_do_not_match_the_controls(tmp_path):
    glossary = (
        "# Glossary\n" + FAMILY_HEAD + "| SEM | Semantics | L0, L1 |\n| ID | Identity | L3 |\n"
    )
    problems = check_docs.check_glossary(make_repo(tmp_path, {"GLOSSARY.md": glossary}))
    assert any("SEM" in p and "L1" in p for p in problems)
    assert any("ID" in p and "L2" in p and "L3" in p for p in problems)
