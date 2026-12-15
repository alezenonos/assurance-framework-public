"""STATUS.md lists every public claim with a known status and a link to its evidence."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STATUSES = ("Checkable", "Written", "Offered, not shown here", "Early access", "Planned",
            "Not offered", "Not yet", "No")


def _claim_rows() -> list[list[str]]:
    rows, header = [], None
    for line in (ROOT / "STATUS.md").read_text().splitlines():
        if not line.startswith("|"):
            header = None
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if header is None:
            header = cells
        elif not set(line) <= set("|- ") and header == ["Claim", "Status", "Evidence"]:
            rows.append(cells)
    return rows


def test_every_claim_has_a_known_status_and_evidence():
    rows = _claim_rows()
    assert len(rows) >= 20
    for claim, status, evidence in rows:
        assert status.startswith(STATUSES), f"{claim}: unknown status {status!r}"
        assert re.search(r"\]\([^)]+\)", evidence), f"{claim}: no evidence link"


def test_a_checkable_claim_names_the_command_that_checks_it():
    for claim, status, _ in _claim_rows():
        if status.startswith("Checkable"):
            assert "`" in status, f"{claim}: a checkable claim needs its command"


def test_the_readme_does_not_hardcode_a_draft_version():
    # It said "v0.4 draft" two releases after v0.4; the version now comes from the catalogue.
    readme = (ROOT / "README.md").read_text()
    assert not re.search(r"v0\.\d+(\.\d+)? draft", readme)
    assert "STATUS.md" in readme
