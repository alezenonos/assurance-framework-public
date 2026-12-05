"""Local CI must run what GitHub Actions runs: every workflow step goes through scripts/checks.sh.

scripts/ci_local.sh runs ``scripts/checks.sh`` (group ``all``) on a clean checkout. A workflow
step that runs a command of its own is a check local CI never sees, so these tests fail on one.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
WORKFLOWS = ROOT / ".github" / "workflows"
CHECKS = ROOT / "scripts" / "checks.sh"

# Steps that set up tools rather than check anything.
SETUP = {
    "pip install -r requirements-dev.txt",
    'scripts/setup_browser_tests.sh "$RUNNER_TEMP/browser"',
}
# Steps local CI cannot run, with the reason. The PR template check reads the PR description,
# which exists only on GitHub.
EXEMPT = {
    "pr-template.yml": "reads the pull request description, which exists only on GitHub",
    "badges.yml": "publishes the coverage badge from main after scripts/checks.sh quality; "
                  "it checks nothing CI does not",
    "keep-prs-current.yml": "flags conflicting pull requests after a merge; checks nothing",
}


def run_steps(workflow: Path) -> list[str]:
    data = yaml.safe_load(workflow.read_text(encoding="utf-8"))
    return [step["run"].strip() for job in data["jobs"].values() for step in job["steps"]
            if "run" in step]


def test_every_workflow_check_runs_through_checks_sh():
    stray = []
    for workflow in sorted(WORKFLOWS.glob("*.yml")):
        if workflow.name in EXEMPT:
            continue
        for run in run_steps(workflow):
            if run not in SETUP and not run.startswith("scripts/checks.sh"):
                stray.append(f"{workflow.name}: {run}")
    assert stray == [], "workflow steps local CI does not run: " + "; ".join(stray)


def test_every_group_a_workflow_runs_is_part_of_all():
    groups_in_all = subprocess.run([str(CHECKS), "--groups"], check=True, capture_output=True,
                                   text=True).stdout.split()
    for workflow in sorted(WORKFLOWS.glob("*.yml")):
        for run in run_steps(workflow):
            if run.startswith("scripts/checks.sh"):
                group = (run.split()[1:] or ["all"])[0]
                assert group == "all" or group in groups_in_all, f"{workflow.name}: {group}"


def copy_checks(tmp_path: Path) -> Path:
    (tmp_path / "scripts").mkdir()
    shutil.copy(CHECKS, tmp_path / "scripts" / "checks.sh")
    return tmp_path / "scripts" / "checks.sh"


def test_extra_group_passes_and_says_so_without_checks_d(tmp_path):
    result = subprocess.run([str(copy_checks(tmp_path)), "extra"], capture_output=True,
                            text=True)
    assert result.returncode == 0, result.stderr
    assert "none in this checkout" in result.stdout


def test_extra_group_runs_every_check_in_order_and_fails_on_one(tmp_path):
    script = copy_checks(tmp_path)
    (tmp_path / "checks.d").mkdir()
    for name, body in [("10-ok.sh", "echo ran-10"), ("20-bad.sh", "echo ran-20; exit 3"),
                       ("30-late.sh", "echo ran-30")]:
        path = tmp_path / "checks.d" / name
        path.write_text(f"#!/usr/bin/env bash\n{body}\n")
        path.chmod(0o755)
    result = subprocess.run([str(script), "extra"], capture_output=True, text=True)
    assert result.returncode == 3
    assert "ran-10" in result.stdout and "ran-20" in result.stdout
    assert "ran-30" not in result.stdout
