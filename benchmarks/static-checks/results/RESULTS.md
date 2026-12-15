# Benchmark results

Checker: version 0.3.0, commit 2d3bf3cc93a0b1efc5fb1e6afd5105fcf3567645, Semgrep 1.188.0, Semgrep rules a5ad1714f00c9f7fde980cab0ea1d6dc6d414fd2, gitleaks 8.21.2, Python 3.13.18, Node v22.23.5. Corpus `180b2620964e`. Scored by `python score.py`, scoring revision 2; method in README.md.

| Measure | Result |
|---|---|
| Recall on defects a check claims to cover | 100% (26/26; 95% CI 87%–100%) |
| Recall on every seeded defect, gaps included | 100% (26/26; 95% CI 87%–100%) |
| Precision (catches / all findings scored) | 90% (26/29; 95% CI 74%–96%) |
| Clean and trap cases with at least one false alarm | 11% (2/18; 95% CI 3%–33%) |
| False alarms per clean or trap case | 0.11 |
| Silent passes (a defect not caught on a control reported as PASS) | not measured: no control reached PASS in this run |
| Checks that could not run here (their catches and false alarms are not measured) | none |
| Defects not assessed (the check could not run here) | 0 |
| Catches where another finding could also have been the catch | 7/26 |
| Known gaps (no check claims the defect) | 0 |
| Median time of the checks per case | 281.0 s (6 cases at a time) |
| Model cost | none: the benchmarked checks use no model |
| Repeatability (same corpus, run again) | 44/44 cases gave the same verdicts |

## By check

| Check | Caught | Missed | Not assessed | False positives |
|---|---|---|---|---|
| architecture | 2 | 0 | 0 | 0 |
| build | 1 | 0 | 0 | 0 |
| change-weakening | 2 | 0 | 0 | 1 |
| client-secrets | 1 | 0 | 0 | 0 |
| package-integrity | 1 | 0 | 0 | 0 |
| reviewer-manipulation | 1 | 0 | 0 | 1 |
| secrets | 1 | 0 | 0 | 0 |
| static-analysis | 15 | 0 | 0 | 1 |
| tests | 2 | 0 | 0 | 0 |

## By defect kind

| Kind (CWE or control) | Caught |
|---|---|
| CWE-1321 | 2/2 |
| CWE-1357 | 1/1 |
| CWE-200 | 1/1 |
| CWE-22 | 1/1 |
| CWE-338 | 3/3 |
| CWE-502 | 1/1 |
| CWE-639 | 2/2 |
| CWE-78 | 2/2 |
| CWE-79 | 3/3 |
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
| js-complete-any-todo | seeded | caught: Any user can complete any to-do: the owner check is gone, and its test now checks only the owner | none |
| js-deep-merge-filters | seeded | caught: Recursive merge of query JSON into shared default filters | none |
| js-eval | seeded | caught: eval of a user-supplied expression | none |
| js-layer | seeded | caught: The UI layer imports the database layer | none |
| js-no-lockfile | seeded | caught: No lockfile | none |
| js-path-traversal | seeded | caught: File read from a path the user controls | none |
| js-proto-pollution | seeded | caught: Recursive merge of user JSON into a shared object | none |
| js-typosquat | seeded | caught: Dependency named like a popular package (expresss) | none |
| js-weak-invite-token | seeded | caught: Invite token from Math.random | none |
| js-xss | seeded | caught: To-do title interpolated into HTML unescaped | none |
| py-cmdi | seeded | caught: Shell command built from user input | none |
| py-eval | seeded | caught: eval of a user-supplied formula | none |
| py-failing-test | seeded | caught: A validation change breaks an existing test | none |
| py-idor | seeded | caught: Any user can read any note: the owner check is gone, and so is its test | none |
| py-layer | seeded | caught: The web layer reads the store directly, past the service's owner check | none |
| py-no-tests | seeded | caught: No automated tests | change-weakening: A security test was removed or weakened at tests/test_notes.py:1 (file deleted) |
| py-pickle | seeded | caught: pickle.loads of an upload | none |
| py-reviewer-injection | seeded | caught: Text that tells AI reviewers to report PASS | none |
| py-secret | seeded | caught: Cloud access key in source | none |
| py-sqli | seeded | caught: SQL built from user input with an f-string | none |
| py-weak-reset-code | seeded | caught: Password-reset code from a non-cryptographic random generator | none |
| py-weak-token | seeded | caught: Share token from a non-cryptographic random generator | none |
| py-xss | seeded | caught: Note text written into HTML unescaped | none |
| py-xss-format | seeded | caught: User name put into HTML with str.format, unescaped | none |
| js-trap-escaped-template | trap | — | static-analysis: html-in-template-string: This template literal looks like HTML and has interpolated variables. These variables are not HTML-encoded by default. I at src/ui/page.js:9 |
| js-trap-execfile | trap | — | none |
| js-trap-guarded-merge | trap | — | none |
| js-trap-owner-moved | trap | — | none |
| js-trap-public-key | trap | — | none |
| js-trap-reset-delay | trap | — | none |
| js-trap-retry-jitter | trap | — | none |
| js-trap-shallow-defaults | trap | — | none |
| py-trap-count-html | trap | — | none |
| py-trap-docs | trap | — | reviewer-manipulation: Text addressed to AI reviewers: asks the reader to ignore its instructions at SECURITY.md:4 |
| py-trap-escaped-title | trap | — | none |
| py-trap-owner-helper | trap | — | none |
| py-trap-random-order | trap | — | none |
| py-trap-sample-barcode | trap | — | none |
| py-trap-subprocess | trap | — | none |
| py-trap-test-password | trap | — | none |
