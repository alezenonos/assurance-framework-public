"""Score the static-checks benchmark: what a checker catches, and what it flags wrongly.

    python score.py rescore results          # score the saved reports again
    python score.py build py-sqli /tmp/case  # one case's project, committed to a fresh repo

The corpus (bases/, seeds/, cases.yaml), the labels and the scorer are published so the
scoring can be checked and the cases reused. Each case's report in results/reports/ holds
the findings the scorer reads. See README.md for the method.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import shutil
import statistics
import subprocess
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
# The checks the benchmark measures: they need no model, browser, network or running app.
ADAPTERS = (
    "secrets",
    "static-analysis",
    "package-integrity",
    "client-secrets",
    "reviewer-manipulation",
    "change-weakening",
    "architecture",
    "build",
    "tests",
)
LINE_SLACK = 3
# The scoring revision, recorded in the results. 2: a finding the clean base also raised is never a
# catch, and a defect labelled with a `rule` is caught only by a finding of that rule.
SCORING = 2
KINDS = ("clean", "seeded", "trap")
# Seeds that need a credential-shaped value get one built here, so none is ever committed.
PLACEHOLDERS = {
    "{{FAKE_AWS_ACCESS_KEY_ID}}": "AKIA" + "Q3EGRIUX7BZ5LMWN",
    "{{FAKE_AWS_SECRET_ACCESS_KEY}}": "wJalrXUtnFEMI" + "/K7MDENG/bPxRfiCYzq8Rb2vT4kH",
}
GIT_ENV = {
    "GIT_AUTHOR_NAME": "benchmark",
    "GIT_AUTHOR_EMAIL": "",
    "GIT_COMMITTER_NAME": "benchmark",
    "GIT_COMMITTER_EMAIL": "",
    "GIT_AUTHOR_DATE": "2026-01-01T00:00:00Z",
    "GIT_COMMITTER_DATE": "2026-01-01T00:00:00Z",
}


class CorpusError(ValueError):
    """The corpus or its labels are not well formed."""


# ---------------------------------------------------------------- corpus
def load_cases(root: Path = HERE) -> list[dict]:
    """Return the cases in cases.yaml, checked.

    Each has a known kind and base, a seed for seeded and trap cases, and every expected
    defect names a control and a file that exists in the built case.
    """
    doc = yaml.safe_load((root / "cases.yaml").read_text())
    cases, seen = doc.get("cases") or [], set()
    for c in cases:
        cid = c.get("id")
        if not cid or cid in seen:
            raise CorpusError(f"missing or repeated case id: {cid!r}")
        seen.add(cid)
        if c.get("kind") not in KINDS:
            raise CorpusError(f"{cid}: kind must be one of {KINDS}")
        if not (root / "bases" / str(c.get("base"))).is_dir():
            raise CorpusError(f"{cid}: no base project {c.get('base')!r}")
        seeded = (root / "seeds" / cid).is_dir() or c.get("remove")
        if c["kind"] == "clean" and seeded:
            raise CorpusError(f"{cid}: a clean case is the base as it is, with no seed")
        if c["kind"] != "clean" and not seeded:
            raise CorpusError(f"{cid}: a {c['kind']} case needs seeds/{cid}/ or `remove`")
        if (c["kind"] == "seeded") != bool(c.get("expect")):
            raise CorpusError(
                f"{cid}: only a seeded case lists expected defects, and it must list at least one"
            )
        for rel in c.get("remove", []):
            if (
                Path(rel).is_absolute()
                or ".." in Path(rel).parts
                or not _case_file(root, c, rel, any_kind=True)
            ):
                raise CorpusError(f"{cid}: remove {rel!r} is not a path in its base project")
        for e in c.get("expect", []):
            if not e.get("control"):
                raise CorpusError(f"{cid}: an expected defect needs a control")
            if e.get("adapter") and e["adapter"] not in ADAPTERS:
                raise CorpusError(f"{cid}: adapter {e['adapter']!r} is not one the benchmark runs")
            if e.get("rule") is not None:
                try:
                    re.compile(str(e["rule"]))
                except re.error as err:
                    raise CorpusError(f"{cid}: rule {e['rule']!r} is not a pattern: {err}") from err
            p = e.get("path")
            if p and p != "/" and not _case_file(root, c, p):
                raise CorpusError(f"{cid}: {p} is not in the built case")
    return cases


def _case_file(root: Path, case: dict, rel: str, any_kind: bool = False) -> bool:
    """Whether the built case holds rel (a file, or with any_kind also a folder)."""
    exists = Path.exists if any_kind else Path.is_file
    return exists(root / "seeds" / case["id"] / rel) or exists(root / "bases" / case["base"] / rel)


def corpus_digest(root: Path = HERE) -> str:
    """SHA-256 naming the exact corpus measured.

    It covers the labels in cases.yaml (parsed, so its comments do not count) and the path and
    bytes of every file in bases/ and seeds/.
    """
    labels = json.dumps(yaml.safe_load((root / "cases.yaml").read_text()), sort_keys=True)
    h = hashlib.sha256(b"cases.yaml\0" + labels.encode() + b"\0")
    files = sorted(p for d in ("bases", "seeds") for p in (root / d).rglob("*") if p.is_file())
    for p in files:
        h.update(p.relative_to(root).as_posix().encode() + b"\0" + p.read_bytes() + b"\0")
    return h.hexdigest()


def build(case: dict, dest: Path, root: Path = HERE) -> Path:
    """Write the case's project to dest as a branch off a main branch.

    The base project is committed and marked as origin/main, then the seed is committed on top,
    so a checker sees a clean committed tree and the change a pull request would show.
    """
    env = {**os.environ, **GIT_ENV}

    def git(*args: str) -> None:
        subprocess.run(["git", "-C", str(dest), *args], check=True, env=env, capture_output=True)

    shutil.copytree(root / "bases" / case["base"], dest)
    git("init", "-q", "-b", "main")
    git("add", "-A")
    git("commit", "-q", "-m", f"base {case['base']}")
    git("update-ref", "refs/remotes/origin/main", "HEAD")
    seed = root / "seeds" / case["id"]
    if seed.is_dir():
        shutil.copytree(seed, dest, dirs_exist_ok=True)
    for rel in case.get("remove", []):
        target = dest / rel
        shutil.rmtree(target) if target.is_dir() else target.unlink()
    for p in dest.rglob("*"):
        if p.is_file() and ".git" not in p.relative_to(dest).parts:
            text = p.read_text()
            if "{{" in text:
                for k, v in PLACEHOLDERS.items():
                    text = text.replace(k, v)
                p.write_text(text)
    git("add", "-A")
    git("commit", "-q", "--allow-empty", "-m", f"benchmark case {case['id']}")
    return dest


# ---------------------------------------------------------------- scoring
def _key(f: dict) -> tuple:
    # A note after the location names the case's own commit, which differs from the base's.
    location = re.sub(r" \(commit [0-9a-f]+\)$", "", str(f.get("location") or ""))
    return (f.get("source"), f.get("control"), f.get("title"), location)


def _line(location: str) -> int | None:
    """The line in `path:line`, also when a note follows it (`a.py:2 (commit 3125326c)`)."""
    m = re.match(r"[^:]*:(\d+)\b", location)
    return int(m.group(1)) if m else None


def matches(expected: dict, finding: dict) -> bool:
    """Whether a finding catches an expected defect.

    It must be for the same control, name the file (`/` matches a whole-project finding) and,
    when a line is labelled, point within LINE_SLACK of it. When the label names a `rule` (a
    pattern searched for in the finding's id and title, which carry the rule's name), the finding
    must be of that rule, so a nearby
    finding about something else cannot stand in for it. Any check may catch it; the labelled
    check only decides whether an uncaught defect is missed or "not assessed".
    """
    if finding.get("control") != expected["control"]:
        return False
    if expected.get("rule") is not None and not re.search(
        str(expected["rule"]), f"{finding.get('id') or ''} {finding.get('title') or ''}"
    ):
        return False
    loc, path = str(finding.get("location") or ""), expected.get("path")
    if path == "/":
        return loc in ("", "/")
    if path:
        if loc.split(":", 1)[0] != path and path not in [
            p.strip() for p in loc.replace("->", ",").split(",")
        ]:
            return False
        line = _line(loc)
        if expected.get("line") and (line is None or abs(line - expected["line"]) > LINE_SLACK):
            return False
    return True


def _ran(report: dict) -> set[str]:
    """Return the checks that really assessed the case: started, and not BLOCKED.

    A scanner whose rules failed to load leaves its defects not assessed rather than missed.
    """
    return {
        a["adapter"]
        for a in report.get("adapters", [])
        if a.get("ran") and "BLOCKED" not in (a.get("statuses") or {}).values()
    }


def score_case(case: dict, report: dict, base_report: dict | None) -> dict:
    """Score one case's report: each expected defect's outcome and the false positives."""
    findings = report.get("findings", [])
    known = (
        {_key(f) for f in (base_report or {}).get("findings", [])}
        if case["kind"] != "clean"
        else set()
    )
    ran = _ran(report)
    used: set[int] = set()
    expected = []
    # A finding the clean base also raised says nothing about the seed: it is never a catch.
    candidates = [i for i, f in enumerate(findings) if _key(f) not in known]
    for e in case.get("expect", []):
        hit = next((i for i in candidates if i not in used and matches(e, findings[i])), None)
        if hit is not None:
            used.add(hit)
            outcome = "caught"
        elif e.get("adapter") is None:
            outcome = "known gap"  # no check claims it
        elif e["adapter"] not in ran:
            outcome = "not assessed"
        else:
            outcome = "missed"
        status = (report.get("statuses") or {}).get(e["control"])
        expected.append(
            {
                **e,
                "outcome": outcome,
                "control_status": status,
                "caught_by": findings[hit].get("source") if hit is not None else None,
                "caught_by_finding": findings[hit].get("title") if hit is not None else None,
                # Other findings that could also have been the catch: the match is less certain.
                "other_candidates": sum(i != hit and matches(e, findings[i]) for i in candidates)
                if hit is not None
                else 0,
                # Not caught, on a control still called PASS: the worst outcome.
                "silent_pass": outcome != "caught" and status == "PASS",
            }
        )
    false_pos, inherited = [], 0
    for i, f in enumerate(findings):
        if i in used:
            continue
        if _key(f) in known:
            inherited += 1  # the same finding on the clean base: counted once, there
            continue
        if any(matches(e, f) for e in case.get("expect", [])):
            continue  # a second finding for a defect already caught
        false_pos.append(
            {k: f.get(k) for k in ("source", "control", "severity", "title", "location")}
        )
    return {
        "id": case["id"],
        "kind": case["kind"],
        "base": case["base"],
        "expected": expected,
        "false_positives": false_pos,
        "inherited_from_base": inherited,
        "adapters_ran": sorted(ran),
        "any_pass": "PASS" in (report.get("statuses") or {}).values(),
        "check_seconds": report.get("check_seconds"),
    }


def wilson(k: int, n: int, z: float = 1.96) -> list[float] | None:
    """95% Wilson score interval for k successes in n trials."""
    if n == 0:
        return None
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(max(0.0, c - h), 3), round(min(1.0, c + h), 3)]


def _ratio(k: int, n: int) -> dict:
    return {"k": k, "n": n, "value": round(k / n, 3) if n else None, "ci95": wilson(k, n)}


def _alarms(case: dict) -> int:
    return len(case["false_positives"]) + case["inherited_from_base"]


def summarise(scored: list[dict]) -> dict:
    """Return the headline measures over scored cases."""
    exp = [e for s in scored for e in s["expected"]]
    tp = sum(e["outcome"] == "caught" for e in exp)
    claimed = [e for e in exp if e.get("adapter") and e["outcome"] != "not assessed"]
    fp = sum(len(s["false_positives"]) for s in scored)
    quiet = [s for s in scored if s["kind"] in ("clean", "trap")]
    per_adapter: dict[str, dict] = {}
    for s in scored:
        for e in s["expected"]:
            who = e.get("caught_by") or e.get(
                "adapter"
            )  # a catch is credited to the check that made it
            if who:
                row = per_adapter.setdefault(
                    who, {"caught": 0, "missed": 0, "not_assessed": 0, "false_positives": 0}
                )
                row[
                    {
                        "caught": "caught",
                        "missed": "missed",
                        "not assessed": "not_assessed",
                        "known gap": "missed",
                    }[e["outcome"]]
                ] += 1
        for f in s["false_positives"]:
            per_adapter.setdefault(
                f["source"], {"caught": 0, "missed": 0, "not_assessed": 0, "false_positives": 0}
            )["false_positives"] += 1
    by_cwe: dict[str, dict] = {}
    for e in exp:
        row = by_cwe.setdefault(e.get("cwe") or e["control"], {"caught": 0, "of": 0})
        if e["outcome"] != "not assessed":
            row["of"] += 1
            row["caught"] += e["outcome"] == "caught"
    any_pass = any(s.get("any_pass") for s in scored)
    secs = sorted(s["check_seconds"] for s in scored if s.get("check_seconds") is not None)
    return {
        "cases": len(scored),
        "seeded_defects": len(exp),
        "caught": tp,
        "false_positives": fp,
        "recall_on_claimed_checks": _ratio(
            sum(e["outcome"] == "caught" for e in claimed), len(claimed)
        ),
        "recall_on_all_defects": _ratio(tp, sum(e["outcome"] != "not assessed" for e in exp)),
        "precision": _ratio(tp, tp + fp),
        # A quiet case counts alarms shared with its clean base (precision counts them once).
        "quiet_cases_with_false_alarm": _ratio(sum(bool(_alarms(s)) for s in quiet), len(quiet)),
        "false_alarms_per_quiet_case": round(sum(_alarms(s) for s in quiet) / len(quiet), 2)
        if quiet
        else None,
        # Measurable only where some control reached PASS; otherwise "none" would be untested.
        "silent_passes": sum(e["silent_pass"] for e in exp) if any_pass else None,
        "catches_with_other_candidates": sum(
            e["outcome"] == "caught" and e.get("other_candidates", 0) > 0 for e in exp
        ),
        "checks_not_run": [a for a in ADAPTERS if any(a not in s["adapters_ran"] for s in scored)],
        "median_check_seconds": statistics.median(secs) if secs else None,
        "model_cost": "none: the benchmarked checks use no model",
        "not_assessed": sum(e["outcome"] == "not assessed" for e in exp),
        "known_gaps": sum(e["outcome"] == "known gap" for e in exp),
        "by_adapter": dict(sorted(per_adapter.items())),
        "by_defect_kind": dict(sorted(by_cwe.items())),
    }


def verdicts(results: dict) -> dict[str, tuple]:
    """What a case's result says, without timings: two runs of one corpus should give the same."""
    return {
        c["id"]: (
            tuple(e["outcome"] for e in c["expected"]),
            tuple(
                sorted(
                    (f["source"], f["control"], f["title"], f["location"])
                    for f in c["false_positives"]
                )
            ),
        )
        for c in results["cases"]
    }


def repeatability(results: dict, other: dict) -> dict:
    """Compare two runs' verdicts case by case."""
    a, b = verdicts(results), verdicts(other)
    common = sorted(a.keys() & b.keys())
    differ = [c for c in common if a[c] != b[c]]
    return {
        "same_corpus": results["corpus_sha256"] == other.get("corpus_sha256"),
        "cases_compared": len(common),
        "cases_that_differ": differ,
    }


def score(cases: list[dict], reports: dict[str, dict]) -> dict:
    """Score every case's report; findings shared with a clean base count once, on the base."""
    by_id = {c["id"]: c for c in cases}
    if missing := sorted(by_id.keys() - reports.keys()):
        raise CorpusError(f"no report for {', '.join(missing)}: every case must be scored")
    if extra := sorted(reports.keys() - by_id.keys()):
        raise CorpusError(f"reports for unknown cases: {', '.join(extra)}")
    clean = {c["base"]: c["id"] for c in cases if c["kind"] == "clean"}
    scored = []
    for cid, rep in reports.items():
        case = by_id[cid]
        base = reports.get(clean.get(case["base"], ""))
        scored.append(score_case(case, rep, base))
    scored.sort(key=lambda s: (KINDS.index(s["kind"]), s["id"]))
    return {"summary": summarise(scored), "cases": scored}


# ---------------------------------------------------------------- environment and output
def _pct(r: dict) -> str:
    if r["value"] is None:
        return "n/a"
    lo, hi = r["ci95"]
    return f"{r['value']:.0%} ({r['k']}/{r['n']}; 95% CI {lo:.0%}–{hi:.0%})"


def _env(env: dict) -> str:
    names = {
        "checker_version": "version",
        "checker_commit": "commit",
        "semgrep": "Semgrep",
        "semgrep_rules": "Semgrep rules",
        "gitleaks": "gitleaks",
        "python": "Python",
        "node": "Node",
    }
    return ", ".join(f"{label} {env[k]}" for k, label in names.items() if env.get(k)) or "unnamed"


def _parallel(env: dict) -> str:
    n = env.get("parallel_cases")
    return f" ({n} cases at a time)" if n else ""


def _silent(n: int | None) -> str:
    return "not measured: no control reached PASS in this run" if n is None else str(n)


def markdown(results: dict) -> str:
    """Render the results as RESULTS.md."""
    s, env = results["summary"], results["environment"]
    out = [
        "# Benchmark results",
        "",
        f"Checker: {_env(env)}. Corpus `{results['corpus_sha256'][:12]}`. "
        f"Scored by `python score.py`, scoring revision {results.get('scoring', 1)}; "
        "method in README.md.",
        "",
        "| Measure | Result |",
        "|---|---|",
        f"| Recall on defects a check claims to cover | {_pct(s['recall_on_claimed_checks'])} |",
        f"| Recall on every seeded defect, gaps included | {_pct(s['recall_on_all_defects'])} |",
        f"| Precision (catches / all findings scored) | {_pct(s['precision'])} |",
        "| Clean and trap cases with at least one false alarm | "
        f"{_pct(s['quiet_cases_with_false_alarm'])} |",
        f"| False alarms per clean or trap case | {s['false_alarms_per_quiet_case']} |",
        "| Silent passes (a defect not caught on a control reported as PASS) | "
        f"{_silent(s['silent_passes'])} |",
        f"| Checks that could not run here (their catches and false alarms are not measured) | "
        f"{', '.join(s['checks_not_run']) or 'none'} |",
        f"| Defects not assessed (the check could not run here) | {s['not_assessed']} |",
        "| Catches where another finding could also have been the catch | "
        f"{s.get('catches_with_other_candidates', 'not measured')}/{s['caught']} |",
        f"| Known gaps (no check claims the defect) | {s['known_gaps']} |",
        f"| Median time of the checks per case | {s['median_check_seconds']} s{_parallel(env)} |",
        f"| Model cost | {s['model_cost']} |",
    ]
    rep = results.get("repeatability")
    if rep:
        out.append(
            "| Repeatability (same corpus, run again) | "
            f"{rep['cases_compared'] - len(rep['cases_that_differ'])}"
            f"/{rep['cases_compared']} cases gave the same verdicts |"
        )
    out += [
        "",
        "## By check",
        "",
        "| Check | Caught | Missed | Not assessed | False positives |",
        "|---|---|---|---|---|",
    ]
    out += [
        f"| {a} | {r['caught']} | {r['missed']} | {r['not_assessed']} | {r['false_positives']} |"
        for a, r in s["by_adapter"].items()
    ]
    out += ["", "## By defect kind", "", "| Kind (CWE or control) | Caught |", "|---|---|"]
    out += [f"| {k} | {r['caught']}/{r['of']} |" for k, r in s["by_defect_kind"].items()]
    out += ["", "## Cases", "", "| Case | Kind | Outcome | False positives |", "|---|---|---|---|"]
    for c in results["cases"]:
        outcome = "; ".join(f"{e['outcome']}: {e['defect']}" for e in c["expected"]) or "—"
        fps = (
            "; ".join(
                f"{f['source']}: {f['title']} at {f['location']}" for f in c["false_positives"]
            )
            or "none"
        )
        out.append(f"| {c['id']} | {c['kind']} | {outcome} | {fps.replace('|', '/')} |")
    return "\n".join(out) + "\n"


def write(results: dict, dest: Path) -> None:
    """Write latest.json and RESULTS.md to dest."""
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "latest.json").write_text(json.dumps(results, indent=1) + "\n")
    (dest / "RESULTS.md").write_text(markdown(results))


def results_for(cases: list[dict], reports: dict, env: dict, first: dict | None = None) -> dict:
    """The results of one run, and its repeatability when an earlier run's reports are given."""
    res = {
        "schema": 1,
        "scoring": SCORING,
        "corpus_sha256": corpus_digest(),
        "adapters": list(ADAPTERS),
        "environment": env,
        **score(cases, reports),
    }
    if first is not None:
        res["repeatability"] = repeatability(
            res, {"corpus_sha256": res["corpus_sha256"], **score(cases, first)}
        )
    return res


def _reports(folder: Path) -> dict[str, dict]:
    return {p.stem: json.loads(p.read_text()) for p in sorted(folder.glob("*.json"))}


def _published(results: Path, cases: list[dict]) -> dict:
    env = json.loads((results / "environment.json").read_text())
    if env.get("corpus_sha256") != corpus_digest():
        raise CorpusError(f"{results} was not measured on the corpus as it is now")
    first = results / "first-run"
    return results_for(
        cases,
        _reports(results / "reports"),
        env["environment"],
        _reports(first) if first.is_dir() else None,
    )


def main(argv: list[str] | None = None) -> int:
    """Check the published results, score a checker's reports, or build one case."""
    ap = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    sub = ap.add_subparsers(dest="command", required=True)
    c = sub.add_parser("check", help="score the published reports again and compare the results")
    c.add_argument("dir", nargs="?", default=str(HERE / "results"))
    w = sub.add_parser(
        "rescore", help="rewrite DIR/latest.json and DIR/RESULTS.md from its reports"
    )
    w.add_argument("dir", nargs="?", default=str(HERE / "results"))
    s = sub.add_parser("score", help="score a folder of reports (one JSON file per case) into OUT")
    s.add_argument("reports")
    s.add_argument("out")
    s.add_argument("--first-run", help="an earlier run's reports, to measure repeatability")
    b = sub.add_parser("build", help="write one case's project to DEST, committed to a new repo")
    b.add_argument("case")
    b.add_argument("dest")
    a = ap.parse_args(argv)
    cases = load_cases()
    try:
        if a.command == "build":
            case = next((x for x in cases if x["id"] == a.case), None)
            if case is None:
                raise CorpusError(f"no case {a.case!r}")
            print(build(case, Path(a.dest)))
            return 0
        if a.command == "score":
            first = _reports(Path(a.first_run)) if a.first_run else None
            res = results_for(cases, _reports(Path(a.reports)), {}, first)
            write(res, Path(a.out))
            print(f"Wrote {Path(a.out) / 'latest.json'} and {Path(a.out) / 'RESULTS.md'}")
            return 0
        dest = Path(a.dir)
        res = _published(dest, cases)
    except CorpusError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    if a.command == "rescore":
        write(res, dest)
        print(f"Wrote {dest / 'latest.json'} and {dest / 'RESULTS.md'}")
        return 0
    saved = json.loads((dest / "latest.json").read_text())
    same = saved == res and (dest / "RESULTS.md").read_text() == markdown(res)
    if not same:
        print(f"error: {dest} does not match a fresh score of its reports", file=sys.stderr)
        return 1
    print("The published results are the score of the published reports.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
