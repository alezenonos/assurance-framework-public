import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import coverage_badge  # noqa: E402


def report(tmp_path: Path, percent: float) -> Path:
    path = tmp_path / "coverage.json"
    path.write_text(json.dumps({"totals": {"percent_covered": percent}}), encoding="utf-8")
    return path


@pytest.mark.parametrize(
    ("percent", "message", "color"),
    [
        (100.0, "100%", "brightgreen"),
        (90.0, "90%", "brightgreen"),
        (89.96, "90%", "green"),
        (80.0, "80%", "green"),
        (79.9, "80%", "yellow"),
        (70.0, "70%", "yellow"),
        (69.9, "70%", "red"),
        (0.0, "0%", "red"),
    ],
)
def test_badge_rounds_the_message_but_colours_by_the_exact_value(tmp_path, percent, message, color):
    badge = coverage_badge.badge(report(tmp_path, percent))
    assert badge == {"schemaVersion": 1, "label": "coverage", "message": message, "color": color}


def test_main_writes_a_shields_endpoint_file(tmp_path):
    out = tmp_path / "badge" / "coverage.json"
    assert coverage_badge.main([str(report(tmp_path, 93.4)), str(out)]) == 0
    assert json.loads(out.read_text(encoding="utf-8"))["message"] == "93%"


def test_main_without_two_paths_is_a_usage_error(capsys):
    assert coverage_badge.main([]) == 2
    assert "Usage" in capsys.readouterr().err


def test_missing_total_is_an_error_not_a_zero(tmp_path):
    path = tmp_path / "coverage.json"
    path.write_text("{}", encoding="utf-8")
    with pytest.raises(KeyError):
        coverage_badge.badge(path)
