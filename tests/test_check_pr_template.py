"""Tests for .github/scripts/check_pr_template.py against this repository's PR template."""

from __future__ import annotations

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / ".github" / "scripts" / "check_pr_template.py"
TEMPLATE = (ROOT / ".github" / "PULL_REQUEST_TEMPLATE.md").read_text(encoding="utf-8")
_spec = importlib.util.spec_from_file_location("check_pr_template", SCRIPT)
check = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(check)

MUST_TICK = ["Single focused change?"]


def body(tested: str = "Ran scripts/ci_local.sh on abc1234: PASS.", tick: str = "x") -> str:
    """A description that follows the template, with the 'How was it tested?' text given."""
    return f"""## What problem does this PR solve?
Links were not checked.

## What does this PR change?
Adds a checker.

## How was it tested?
{tested}

## Alternatives considered
Manual review only.

## Known limits
None known.

## Single focused change?
- [{tick}] This PR is one self-contained change (not several unrelated ones)
- Related PRs/issues: none

## Review
- [ ] A human has reviewed the complete diff before merge
"""


def problems(text: str) -> list[str]:
    return check.validate(text, TEMPLATE, MUST_TICK)


def test_template_has_the_expected_sections():
    required, prose = check.template_rules(TEMPLATE)
    assert len(required) >= 7, "template parsing looks broken"
    assert "How was it tested?" in prose and "Single focused change?" not in prose


def test_compliant_body_passes():
    assert problems(body()) == []


def test_missing_section_is_reported():
    text = body().replace("## Known limits\nNone known.\n", "")
    assert any("Known limits" in p for p in problems(text))


def test_empty_prose_section_is_reported():
    text = body(tested="<!-- left the hint -->")
    assert any("How was it tested?" in p and "empty" in p for p in problems(text))


def test_unticked_required_box_is_reported():
    assert any("must have its checkbox ticked" in p for p in problems(body(tick=" ")))


def test_unknown_must_tick_section_is_a_configuration_error():
    found = check.validate(body(), TEMPLATE, ["No such section"])
    assert any("not a section of the template" in p for p in found)


def test_empty_body_is_reported():
    assert any("empty" in p for p in problems("   "))


def test_header_inside_fence_is_content():
    tested = "```\n## Alternatives considered\n```\nRan the suite."
    text = body(tested=tested).replace("## Alternatives considered\nManual review only.\n", "")
    assert any("Alternatives considered" in p for p in problems(text))


def test_longer_fence_containing_shorter_does_not_hide_sections():
    tested = "````text\n```python\nprint(1)\n```\n````\nRan the suite."
    assert problems(body(tested=tested)) == []


def test_tilde_fence_containing_backticks_does_not_hide_sections():
    tested = "~~~\n```\n~~~\nRan the suite."
    assert problems(body(tested=tested)) == []


def test_header_with_closing_hashes_matches():
    text = body().replace("## Review\n", "## Review ##\n")
    assert problems(text) == []


def test_indented_code_line_is_not_a_header():
    tested = "Output:\n\n    ## Known limits\n\nRan the suite."
    text = body(tested=tested).replace("## Known limits\nNone known.\n", "")
    assert any("Known limits" in p for p in problems(text))


def test_four_backtick_block_with_inner_three_backtick_line():
    # Reproduction from a review: the inner fence must not close the outer one.
    tested = "````text\n```python\n````\nRan the suite."
    assert problems(body(tested=tested)) == []


def test_ticked_box_inside_code_block_does_not_count():
    text = body(tick=" ").replace(
        "- Related PRs/issues: none\n", "- Related PRs/issues: none\n```\n- [x] done\n```\n"
    )
    assert any("must have its checkbox ticked" in p for p in problems(text))
