"""The opt-in pre-push hook (.githooks/pre-push) runs local CI on the commit being pushed."""

from __future__ import annotations

import os
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOOK = ROOT / ".githooks" / "pre-push"
ZERO = "0" * 40


def run_hook(tmp_path: Path, stdin: str, **env: str) -> subprocess.CompletedProcess:
    # A stand-in for scripts/ci_local.sh that records it ran and exits with $FAKE_STATUS.
    (tmp_path / "scripts").mkdir(exist_ok=True)
    fake = tmp_path / "scripts" / "ci_local.sh"
    fake.write_text('#!/usr/bin/env bash\necho "ran ci_local $*"\nexit "${FAKE_STATUS:-0}"\n')
    fake.chmod(0o755)
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    email = "t" + "@" + "example.invalid"  # assembled, so no literal address is published
    git = ["git", "-C", str(tmp_path), "-c", "user.name=t", "-c", f"user.email={email}"]
    subprocess.run([*git, "commit", "-q", "--allow-empty", "-m", "c"], check=True)
    head = subprocess.run([*git, "rev-parse", "HEAD"], check=True, capture_output=True,
                          text=True).stdout.strip()
    return subprocess.run([str(HOOK), "origin", "url"], cwd=tmp_path,
                          input=stdin.replace("HEAD", head), capture_output=True, text=True,
                          env={**os.environ, **env})


def test_runs_local_ci_on_a_push_of_head(tmp_path):
    result = run_hook(tmp_path, f"refs/heads/b HEAD refs/heads/b {ZERO}\n")
    assert result.returncode == 0, result.stderr
    assert "ran ci_local" in result.stdout


def test_a_failing_local_ci_blocks_the_push(tmp_path):
    result = run_hook(tmp_path, f"refs/heads/b HEAD refs/heads/b {ZERO}\n", FAKE_STATUS="1")
    assert result.returncode == 1
    assert "--no-verify" in result.stderr


def test_skip_variable_skips_and_says_so(tmp_path):
    result = run_hook(tmp_path, f"refs/heads/b HEAD refs/heads/b {ZERO}\n", SKIP_LOCAL_CI="1")
    assert result.returncode == 0
    assert "ran ci_local" not in result.stdout and "skipped" in result.stderr


def test_a_branch_deletion_runs_nothing(tmp_path):
    result = run_hook(tmp_path, f"(delete) {ZERO} refs/heads/b {'1' * 40}\n")
    assert result.returncode == 0
    assert "ran ci_local" not in result.stdout


def test_a_push_of_another_commit_is_not_reported_as_checked(tmp_path):
    result = run_hook(tmp_path, f"refs/heads/b {'2' * 40} refs/heads/b {ZERO}\n")
    assert result.returncode == 0
    assert "ran ci_local" not in result.stdout and "not HEAD" in result.stderr
