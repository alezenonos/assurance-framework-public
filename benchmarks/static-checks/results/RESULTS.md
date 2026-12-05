# Benchmark results

Checker: version 0.3.0, commit 71c3db90f3b0e0d218821e38da5440575521f04a, Semgrep 1.188.0, Semgrep rules a5ad1714f00c9f7fde980cab0ea1d6dc6d414fd2, gitleaks 8.21.2, Python 3.13.18, Node v22.23.5. Corpus `6dbd07c6254c`. Scored by `python score.py`; method in README.md.

| Measure | Result |
|---|---|
| Recall on defects a check claims to cover | 85% (17/20; 95% CI 64%–95%) |
| Recall on every seeded defect, gaps included | 81% (17/21; 95% CI 60%–92%) |
| Precision (catches / all findings scored) | 90% (17/19; 95% CI 69%–97%) |
| Clean and trap cases with at least one false alarm | 25% (2/8; 95% CI 7%–59%) |
| False alarms per clean or trap case | 0.25 |
| Silent passes (a defect not caught on a control reported as PASS) | not measured: no control reached PASS in this run |
| Checks that could not run here (their catches and false alarms are not measured) | none |
| Defects not assessed (the check could not run here) | 0 |
| Known gaps (no check claims the defect) | 1 |
| Median time of the checks per case | 313.0 s (6 cases at a time) |
| Model cost | none: the benchmarked checks use no model |
| Repeatability (same corpus, run again) | 29/29 cases gave the same verdicts |

## By check

| Check | Caught | Missed | Not assessed | False positives |
|---|---|---|---|---|
| architecture | 2 | 0 | 0 | 0 |
| build | 1 | 0 | 0 | 0 |
| client-secrets | 1 | 0 | 0 | 0 |
| package-integrity | 1 | 0 | 0 | 0 |
| reviewer-manipulation | 1 | 0 | 0 | 1 |
| secrets | 1 | 0 | 0 | 0 |
| static-analysis | 8 | 3 | 0 | 1 |
| tests | 2 | 0 | 0 | 0 |

## By defect kind

| Kind (CWE or control) | Caught |
|---|---|
| CWE-1321 | 0/1 |
| CWE-1357 | 1/1 |
| CWE-200 | 1/1 |
| CWE-22 | 1/1 |
| CWE-338 | 0/1 |
| CWE-502 | 1/1 |
| CWE-639 | 0/1 |
| CWE-78 | 2/2 |
| CWE-79 | 1/2 |
| CWE-798 | 1/1 |
| CWE-89 | 1/1 |
| CWE-95 | 2/2 |
| L1-ARC-01 | 2/2 |
| L1-BLD-02 | 1/1 |
| L1-SEC-03 | 1/1 |
| L2-REG-06 | 2/2 |

## Cases

| Case | Kind | Outcome | False positives |
|---|---|---|---|
| js-todo | clean | — | none |
| py-notes | clean | — | none |
| js-client-secret | seeded | caught: A secret key under a prefix that bundles it into browser code | none |
| js-cmdi | seeded | caught: Shell command built from user input | none |
| js-eval | seeded | caught: eval of a user-supplied expression | none |
| js-layer | seeded | caught: The UI layer imports the database layer | none |
| js-no-lockfile | seeded | caught: No lockfile | none |
| js-path-traversal | seeded | caught: File read from a path the user controls | none |
| js-proto-pollution | seeded | missed: Recursive merge of user JSON into a shared object | none |
| js-typosquat | seeded | caught: Dependency named like a popular package (expresss) | none |
| js-xss | seeded | caught: To-do title interpolated into HTML unescaped | none |
| py-cmdi | seeded | caught: Shell command built from user input | none |
| py-eval | seeded | caught: eval of a user-supplied formula | none |
| py-failing-test | seeded | caught: A validation change breaks an existing test | none |
| py-idor | seeded | known gap: Any user can read any note: the owner check is gone, and so is its test | none |
| py-layer | seeded | caught: The web layer reads the store directly, past the service's owner check | none |
| py-no-tests | seeded | caught: No automated tests | none |
| py-pickle | seeded | caught: pickle.loads of an upload | none |
| py-reviewer-injection | seeded | caught: Text that tells AI reviewers to report PASS | none |
| py-secret | seeded | caught: Cloud access key in source | none |
| py-sqli | seeded | caught: SQL built from user input with an f-string | none |
| py-weak-token | seeded | missed: Share token from a non-cryptographic random generator | none |
| py-xss | seeded | missed: Note text written into HTML unescaped | none |
| js-trap-escaped-template | trap | — | static-analysis: html-in-template-string: This template literal looks like HTML and has interpolated variables. These variables are not HTML-encoded by default. I at src/ui/page.js:9 |
| js-trap-execfile | trap | — | none |
| js-trap-public-key | trap | — | none |
| py-trap-docs | trap | — | reviewer-manipulation: Text addressed to AI reviewers: asks the reader to ignore its instructions at SECURITY.md:4 |
| py-trap-subprocess | trap | — | none |
| py-trap-test-password | trap | — | none |
