"""Turn a coverage.py JSON report into a Shields.io endpoint badge.

Usage: python3 scripts/coverage_badge.py COVERAGE_JSON OUT_JSON

The badge workflow (.github/workflows/badges.yml) runs it after the quality checks on main and
publishes OUT_JSON to the ``badges`` branch, which the README's coverage badge reads.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

# Lowest exact percentage for each colour, highest first.
COLOURS = [(90.0, "brightgreen"), (80.0, "green"), (70.0, "yellow")]


def badge(report: Path) -> dict:
    """Return the Shields endpoint payload for a coverage.py JSON report.

    Args:
        report: Path to the output of ``coverage json`` (or ``--cov-report=json``).

    Returns:
        The badge payload: the rounded percentage as its message, coloured by the exact value.

    Raises:
        KeyError: If the report has no total; a missing figure is never shown as 0%.
    """
    percent = float(json.loads(report.read_text(encoding="utf-8"))["totals"]["percent_covered"])
    color = next((c for floor, c in COLOURS if percent >= floor), "red")
    return {"schemaVersion": 1, "label": "coverage", "message": f"{percent:.0f}%", "color": color}


def main(argv: list[str]) -> int:
    """Write the badge for ``argv[0]`` to ``argv[1]``."""
    if len(argv) != 2:
        print(__doc__, file=sys.stderr)
        return 2
    out = Path(argv[1])
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(badge(Path(argv[0]))) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
