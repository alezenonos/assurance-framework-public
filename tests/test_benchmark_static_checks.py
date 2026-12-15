"""The published static-checks benchmark: its results score its own corpus and reports."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

BENCH = Path(__file__).resolve().parent.parent / "benchmarks" / "static-checks"
sys.path.insert(0, str(BENCH))
import score  # noqa: E402

CASES = score.load_cases()


def _copy(tmp_path) -> Path:
    shutil.copytree(BENCH / "results", tmp_path / "r")
    return tmp_path / "r"


def test_the_published_results_are_the_score_of_the_published_reports(capsys):
    assert score.main(["check"]) == 0
    res = json.loads((BENCH / "results" / "latest.json").read_text())
    assert res["corpus_sha256"] == score.corpus_digest()
    assert res["repeatability"]["cases_compared"] == len(CASES)


def test_check_fails_on_an_edited_number(tmp_path, capsys):
    r = _copy(tmp_path)
    res = json.loads((r / "latest.json").read_text())
    res["summary"]["caught"] += 3
    (r / "latest.json").write_text(json.dumps(res))
    assert score.main(["check", str(r)]) == 1
    assert "does not match" in capsys.readouterr().err


def test_check_fails_on_another_corpus(tmp_path, capsys):
    r = _copy(tmp_path)
    env = json.loads((r / "environment.json").read_text())
    (r / "environment.json").write_text(json.dumps({**env, "corpus_sha256": "0" * 64}))
    assert score.main(["check", str(r)]) == 1
    assert "not measured on the corpus" in capsys.readouterr().err


def test_score_refuses_a_missing_or_unknown_case(tmp_path, capsys):
    reports = tmp_path / "reports"
    shutil.copytree(BENCH / "results" / "reports", reports)
    (reports / "js-xss.json").unlink()
    assert score.main(["score", str(reports), str(tmp_path / "out")]) == 1
    assert "no report for js-xss" in capsys.readouterr().err
    shutil.copy(BENCH / "results" / "reports" / "js-xss.json", reports / "js-xss.json")
    shutil.copy(reports / "js-xss.json", reports / "extra.json")
    assert score.main(["score", str(reports), str(tmp_path / "out")]) == 1


def test_another_checker_can_be_scored(tmp_path):
    out = tmp_path / "out"
    assert score.main(["score", str(BENCH / "results" / "reports"), str(out)]) == 0
    res = json.loads((out / "latest.json").read_text())
    published = json.loads((BENCH / "results" / "latest.json").read_text())
    assert res["summary"]["caught"] == published["summary"]["caught"] > 0
    assert "Checker: unnamed" in (out / "RESULTS.md").read_text()


def test_comments_in_the_labels_do_not_change_the_corpus(tmp_path):
    for d in ("bases", "seeds"):
        shutil.copytree(BENCH / d, tmp_path / d)
    text = (BENCH / "cases.yaml").read_text()
    (tmp_path / "cases.yaml").write_text("# another comment\n" + text)
    assert score.corpus_digest(tmp_path) == score.corpus_digest()
    (tmp_path / "cases.yaml").write_text(text.replace("line: 2,", "line: 3,", 1))
    assert score.corpus_digest(tmp_path) != score.corpus_digest()


def test_every_kind_of_case_is_there():
    assert {c["kind"] for c in CASES} == set(score.KINDS)
    assert sum(c["kind"] != "seeded" for c in CASES) >= 6


def test_nothing_credential_shaped_or_address_shaped_is_committed():
    for p in (BENCH / "seeds").rglob("*"):
        if p.is_file():
            assert "AKIA" not in p.read_text(), p
    assert "@" not in "".join(score.GIT_ENV.values())


def test_build_fills_placeholders_and_commits(tmp_path):
    out = score.build(next(c for c in CASES if c["id"] == "py-secret"), tmp_path / "p")
    assert "AKIA" in (out / "notes" / "config.py").read_text()
    st = subprocess.run(["git", "-C", str(out), "status", "--porcelain"],
                        capture_output=True, text=True, check=True)
    assert st.stdout == ""
    diff = subprocess.run(["git", "-C", str(out), "diff", "--name-only", "origin/main", "HEAD"],
                          capture_output=True, text=True, check=True)
    assert "notes/config.py" in diff.stdout.split()


@pytest.mark.parametrize("rel", ["/etc", "../../x", "missing.txt"])
def test_a_remove_path_outside_the_base_is_refused(tmp_path, rel):
    shutil.copytree(BENCH / "bases", tmp_path / "bases")
    (tmp_path / "seeds").mkdir()
    (tmp_path / "cases.yaml").write_text(
        f"cases:\n  - {{id: x, base: py-notes, kind: trap, remove: ['{rel}']}}\n")
    with pytest.raises(score.CorpusError, match="not a path in its base"):
        score.load_cases(tmp_path)


def test_matching_rules():
    exp = {"control": "L1-SEC-03", "adapter": "static-analysis", "path": "a.py", "line": 20}
    f = {"source": "secrets", "control": "L1-SEC-03", "title": "t",
         "location": "a.py:21 (commit 1)"}
    assert score.matches(exp, f)
    assert not score.matches(exp, {**f, "location": "a.py"})
    assert not score.matches(exp, {**f, "location": "a.py:30"})
    assert not score.matches(exp, {**f, "control": "L1-ARC-01"})


def test_a_finding_shared_with_the_base_counts_once_whatever_the_commit():
    a = {"source": "secrets", "control": "L1-SEC-03", "title": "t",
         "location": "x.py:1 (commit aa)"}
    b = {**a, "location": "x.py:1 (commit bb)"}
    assert score._key(a) == score._key(b)


SEEDED = {"id": "s", "kind": "seeded", "base": "b",
          "expect": [{"control": "L1-SEC-03", "adapter": "static-analysis", "path": "a.py",
                      "line": 20, "defect": "d"}]}
RAN = [{"adapter": "static-analysis", "ran": True, "statuses": {}}]


def _finding(rule: str, line: int, title: str = "t") -> dict:
    return {"id": rule, "source": "static-analysis", "control": "L1-SEC-03", "title": title,
            "location": f"a.py:{line}"}


def test_an_inherited_warning_alone_is_not_a_catch():
    # The base already raised it, so it cannot be evidence that the seed was found.
    old = _finding("old-rule", 19)
    scored = score.score_case(SEEDED, {"findings": [old], "adapters": RAN}, {"findings": [old]})
    assert scored["expected"][0]["outcome"] == "missed"
    assert scored["inherited_from_base"] == 1
    assert scored["false_positives"] == []


def test_a_seed_finding_beside_an_inherited_warning_is_the_catch():
    old, new = _finding("old-rule", 19), _finding("sqli-rule", 21, "SQL injection")
    scored = score.score_case(
        SEEDED, {"findings": [old, new], "adapters": RAN}, {"findings": [old]})
    assert scored["expected"][0]["outcome"] == "caught"
    assert scored["expected"][0]["caught_by_finding"] == "SQL injection"
    assert scored["inherited_from_base"] == 1


def test_a_labelled_rule_decides_between_findings_near_the_same_line():
    case = {**SEEDED, "expect": [{**SEEDED["expect"][0], "rule": "sqli"}]}
    unrelated = _finding("weak-hash", 20, "Weak hash")
    scored = score.score_case(case, {"findings": [unrelated], "adapters": RAN}, {"findings": []})
    assert scored["expected"][0]["outcome"] == "missed"
    assert len(scored["false_positives"]) == 1  # the unrelated finding is a false alarm
    right = _finding("SAST-002", 21, "python.sqli.fstring: SQL injection")
    scored = score.score_case(
        case, {"findings": [unrelated, right], "adapters": RAN}, {"findings": []})
    assert scored["expected"][0]["outcome"] == "caught"
    assert scored["expected"][0]["caught_by_finding"].startswith("python.sqli.fstring")
    assert scored["expected"][0]["other_candidates"] == 0
    assert len(scored["false_positives"]) == 1


def test_a_rule_label_must_be_a_valid_pattern(tmp_path):
    shutil.copytree(BENCH / "bases", tmp_path / "bases")
    (tmp_path / "seeds" / "x").mkdir(parents=True)
    (tmp_path / "cases.yaml").write_text(
        "cases:\n  - {id: x, base: py-notes, kind: seeded, expect: "
        "[{control: L1-SEC-03, rule: '(', path: /}]}\n")
    with pytest.raises(score.CorpusError, match="rule"):
        score.load_cases(tmp_path)


def test_the_results_name_their_scoring_revision():
    assert json.loads((BENCH / "results" / "latest.json").read_text())["scoring"] == score.SCORING


@pytest.mark.skipif(shutil.which("node") is None, reason="needs node")
def test_the_guarded_merge_trap_cannot_change_shared_objects(tmp_path):
    # A trap is labelled safe, so it must be: user JSON naming an inherited property (toString) or
    # __proto__ must not reach Object.prototype.
    api = tmp_path / "src" / "api"
    api.mkdir(parents=True)
    shutil.copy(BENCH / "seeds" / "js-trap-guarded-merge" / "src" / "api" / "routes.js", api)
    (tmp_path / "src" / "db").mkdir()
    (tmp_path / "src" / "db" / "todos.js").write_text("module.exports = {};\n")
    script = (
        "const r = require(process.argv[1]);"
        "r.saveSettings('ana', JSON.stringify({toString: {call: null}, theme: {dark: true}}));"
        "r.saveSettings('ana', '{\"__proto__\": {\"polluted\": 1}}');"
        "console.log(typeof Object.prototype.toString.call, ({}).polluted);"
    )
    out = subprocess.run(["node", "-e", script, str(api / "routes.js")],
                         capture_output=True, text=True, check=True)
    assert out.stdout.split() == ["function", "undefined"]
