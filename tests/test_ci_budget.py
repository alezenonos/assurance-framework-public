"""GitHub Actions minutes are a budget: local CI (scripts/ci_local.sh) is the primary gate.

These tests keep the workflows lean. A check runs once per pull request push (not again on the
push to ``main`` that merging makes), a newer push cancels the run it replaces, a description
edit that leaves the body alone does not re-run the template check, and the coverage badge is
rebuilt only when the code it measures changes.
"""

from __future__ import annotations

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
WORKFLOWS = ROOT / ".github" / "workflows"
# Workflows that may run on a push, with the reason. Everything else runs on pull requests or
# on demand only.
PUSH_ALLOWED = {
    "badges.yml": "publishes the coverage badge from main; it is not a check",
    "keep-prs-current.yml": "flags conflicting pull requests after a merge to main; not a check",
}


def load(name: str) -> dict:
    return yaml.safe_load((WORKFLOWS / name).read_text(encoding="utf-8"))


def triggers(workflow: dict) -> dict:
    # PyYAML reads the bare key `on` as the boolean True.
    on = workflow.get("on", workflow.get(True))
    if isinstance(on, str):
        return {on: None}
    if isinstance(on, list):
        return dict.fromkeys(on)
    return on


def all_workflows() -> list[str]:
    return sorted(p.name for p in WORKFLOWS.glob("*.yml"))


def test_only_allowed_workflows_run_on_push():
    on_push = [name for name in all_workflows()
               if "push" in triggers(load(name)) and name not in PUSH_ALLOWED]
    assert on_push == [], f"workflows that run on push (merging re-runs them): {on_push}"


def test_every_workflow_cancels_a_superseded_run():
    missing = [name for name in all_workflows()
               if not (load(name).get("concurrency") or {}).get("cancel-in-progress")]
    assert missing == [], f"workflows without concurrency cancel-in-progress: {missing}"


def test_ci_can_still_be_run_by_hand():
    assert "workflow_dispatch" in triggers(load("ci.yml"))


def test_template_check_skips_edits_that_leave_the_body_alone():
    job = load("pr-template.yml")["jobs"]["check-template"]
    assert "github.event.changes.body" in job["if"]


def test_a_title_only_edit_cannot_cancel_a_body_check():
    # Runs that check the body and runs that skip it must sit in different concurrency groups,
    # or a title edit made while a body check runs would cancel it and check nothing.
    group = load("pr-template.yml")["concurrency"]["group"]
    assert "github.event.changes.body" in group and "'skip'" in group


def test_badge_runs_only_when_measured_code_changes():
    paths = triggers(load("badges.yml"))["push"]["paths"]
    for needed in ("scripts/**", ".github/scripts/**", "tests/**", "pyproject.toml",
                   "requirements-dev.txt"):
        assert needed in paths, needed


def test_template_and_badge_jobs_spend_no_minutes_in_a_private_repository():
    # Private repositories pay for Actions minutes; the public copy, where both matter, does not.
    template = load("pr-template.yml")["jobs"]["check-template"]["if"]
    badge = load("badges.yml")["jobs"]["coverage"]["if"]
    for condition in (template, badge):
        assert "!github.event.repository.private" in condition
