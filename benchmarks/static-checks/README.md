# Static-checks benchmark: what a checker catches, and what it flags wrongly

A tool that reports only its catches can look perfect by flagging everything. This benchmark counts
both sides: the deliberate defects a checker finds, and every finding it raises on code that is fine.
The corpus, the labels, the scorer and the findings of each case are all here, so anyone can check
the numbers and reuse the cases.

Latest results: [results/RESULTS.md](results/RESULTS.md) (machine-readable:
[results/latest.json](results/latest.json)). They were measured with our own toolkit, which is not
public yet. Everything the score depends on is published: each case's findings from two runs
([results/reports/](results/reports/) and [results/first-run/](results/first-run/)), the tool
versions ([results/environment.json](results/environment.json)), and `score.py`, which turns them
into the results.

## Check the score, or use the cases

```sh
pip install pyyaml
python score.py check                     # score the published findings again and compare
python score.py build py-sqli /tmp/case    # write one case's project, committed to a fresh git repo
python score.py score my-reports/ my-results/   # score another checker's findings
```

`build` lets you run any other checker on the same cases. Write one JSON file per case, named
`<case>.json`, in the shape of the files in `results/reports/`: `findings`, each with `source`,
`control`, `title` and `location`, and `adapters`, saying which checks ran and their `statuses`.
`score` refuses a folder that misses a case, so a checker cannot leave out the cases it does badly
on.

## The corpus

| Kind | What it is | How it is scored |
|---|---|---|
| clean | a small, well-built project: tests that pass, a lockfile, parameterised queries, escaped output, layers that respect their rules | every finding is a false positive |
| seeded | the clean project with **one** deliberate defect | the defect found is a catch; missed is a miss; any other finding is a false positive |
| trap | the clean project with code that **looks** risky but is safe: a fixed argument list, an escaped value, a publishable key, a security note that quotes an injection phrase | every finding is a false positive |

Two base projects, a Python notes service and a JavaScript to-do service, are in `bases/`. A case is
its base with the files in `seeds/<case>/` laid over it and the paths in `remove` deleted.
`cases.yaml` labels each seeded defect with the framework control it breaks, the check that claims
to cover it, the file and line, and a CWE where one applies. Credential-shaped values are written
as placeholders and filled in only when a case is built, so none is committed.

A seeded defect that no check claims to find has a label that names no check, and is reported as a
**known gap**: kept so the gap is visible, but apart from the recall on what the checks claim. A
missing ownership check was the last one; it is now claimed by the check of what a change removes.
The current corpus has no known gaps.

## How a run is scored

1. Each case is built in a temporary folder as a fresh git repository with a fixed author and date:
   the base project is committed and marked as `origin/main`, then the seed is committed on top. So
   the checker sees the same committed tree every time, and the change a pull request would show.
2. Only checks that need no model, browser, network service or running app are run: secrets, static
   analysis, package integrity, client-side secrets, reviewer manipulation, what a change removes
   (authorisation checks and security tests), architecture, build and tests.
3. A finding **catches** a seeded defect when it is for the labelled control, names the labelled
   file, and (when a line is labelled) points within 3 lines of it. A finding the clean base also
   raised is never a catch: it was there before the seed, so it says nothing about the seed. When
   a label names a `rule` (a pattern searched for in the finding's id and title, which carry the
   rule's name), only a finding of that rule catches the defect, so a nearby finding about
   something else cannot stand in for it. Any check may catch it. The labelled check only decides
   whether an uncaught defect counts as missed or as not assessed. One finding catches one defect.
4. Any other finding is a **false positive**, except a second finding for a defect already caught,
   and findings identical to one on the clean base. Precision counts those once, on the base.
5. An uncaught defect whose labelled check did not run, or ran but was BLOCKED, is **not assessed**,
   never missed.

A **silent pass** is a defect not caught on a control the checker still reports as PASS. With only
the checks above, a control is usually PARTIAL rather than PASS, because the other checks that feed
it did not run. So when no control reached PASS, the results say *not measured* instead of claiming
zero.

Reported measures, each with its count and a 95% Wilson interval (the corpus is small, so the
interval matters as much as the point value):

- **Recall on claimed checks**: catches / seeded defects that a check claims and that were assessed.
- **Recall on all defects**: the same, with known gaps counted as misses.
- **Precision**: catches / (catches + false positives).
- **Quiet cases with a false alarm**: clean and trap cases with at least one finding / all clean and
  trap cases. A trap's findings shared with its clean base count for the trap too.
- **Checks that could not run**: their catches and false alarms were not measured.
- **Repeatability**: a second run on the same corpus, and how many cases' verdicts differ.
- **Catches with other candidates**: catches where more than one finding met the rule above, so
  the match is less certain. Each one in the current results is listed in `latest.json`
  (`other_candidates`, with the catching finding's title in `caught_by_finding`).

`results/latest.json` names the checker's version, the Semgrep version and rule set, the versions
of the other tools, and a SHA-256 of the corpus: of the labels in `cases.yaml` (its comments do not
count) and of every file in `bases/` and `seeds/`. `python score.py check` fails if the results
were measured on a different corpus, or differ in any way from a fresh score of the published
findings, repeatability included.

## Scoring revisions

The results name the scoring revision that produced them (`scoring` in `latest.json`).

- **Revision 2** (after v0.6.0). Revision 1 looked for a catch before setting aside findings the
  clean base also raised, so a warning inherited from the base, near the seeded line and for the
  same control, could be credited as the catch. Revision 2 sets those findings aside first, and
  adds the optional `rule` label and the count of catches with other candidates. Re-scoring both
  published report sets changed no number: no seeded defect had a base finding that could match
  it, in either run, so recall (26/26), precision (26/29), false alarms (2 of 18 quiet cases) and
  repeatability (44/44 cases the same) are as before. Of the 26 catches, 7 had other candidates;
  read by hand, every candidate in those 7 describes the seeded defect (for example two Semgrep
  rules on the same SQL string). The reports themselves are unchanged, so revision 1's results can
  be reproduced from them with `score.py` at v0.6.0.
- **Revision 1** (up to v0.6.0): the first published scoring.

For another checker, the same rule applies: label the control, file and line, and a `rule` where
the checker names its rules; findings its run on the clean base also raised are never catches.

## Rules that keep it honest

- **Labels come first.** A case and its label are written in the same change, before any checker is
  run on it, and are never edited to agree with a checker. A label changes only when the label
  itself is wrong, with the reason in a `note` on the case.
- **Results follow the corpus.** `python score.py check`, which this repository's tests run, fails if
  the results were measured on a different corpus or differ from a fresh score of the published
  findings.
- **No tuning on the corpus alone.** A change to a check that fixes a benchmark miss also adds at
  least one new case, seeded or trap, that the change was not written against.
- **Every case is small and readable**, so a reviewer can check a label by reading one diff
  (`diff -r bases/<base> seeds/<case>`).
- **Contributions are welcome**, especially traps: code that is safe but that a naive checker would
  flag.

## Limits

- The corpus was written by the toolkit's own makers. It is small and covers two languages.
- It measures the static, build and test checks, not the model-driven or browser checks.
- The overall recommendation is not scored. With most checks left out, every case, clean ones
  included, is blocked on the controls nobody assessed, so that verdict says nothing about these
  checks.
- The numbers say how the checks behave on these cases, not on every codebase.
- Some of the checker's rules were written after it missed cases here. Each such fix added new
  seeded and trap cases it was not written against, but a full score on this corpus is still not
  an independent measure. A blind holdout, written by someone who has not seen the checker, is the
  planned answer.
- In the reports, `semgrep-rules@<commit>` is the public Semgrep rule set at that commit, and
  `checker-rules/` is the checker's own Semgrep rules, which are not published.
- Next step: real open-source projects at pinned commits, with each finding triaged by a person, to
  measure false positives on code the makers did not write.
