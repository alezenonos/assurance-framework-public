# Contributing

Thank you for helping make software assurance more rigorous. This framework is meant to be challenged: corrections, counter-examples and better evidence are as welcome as new material.

## Ways to contribute

| You want to… | Do this |
|---|---|
| Report a factual or logical error, a broken cross-reference or an inconsistency | Open a **Documentation error** issue |
| Propose a new control, or a change to a pass condition | Open a **Control proposal** issue before writing a pull request |
| Report an error that could lead an adopter to an unsafe conclusion, such as a release rule that lets a critical failure pass, or a security problem in the scripts or workflows | Report it privately as [SECURITY.md](SECURITY.md) describes; never open a public issue |
| Fix a typo, a broken link or unclear wording | Open a pull request directly |

## Principles for changes

- **One focused change per pull request.** Small, reviewable diffs; unrelated fixes go in separate pull requests.
- **Testable pass conditions.** A control states what passes, in terms an independent assessor can check. "Reviewed" or "considered" is not a pass condition.
- **Domain-neutral core.** Domain-specific controls belong in [profiles](profiles/README.md), not in the universal layers.
- **No overclaiming.** The framework is a draft method: never claim certification, regulatory conformance or results that were not observed.
- **Synthetic examples only.** Use the fictional smart-home oven or another invented example. Never describe a real product, client or person, by name or recognisably.
- **Cite, do not copy.** Reference external standards by name and version, paraphrase in your own words and respect their licences.

## Adding or changing a control

A new control needs, in the same pull request:

1. a row in the right catalogue in [controls/](controls/README.md), with a unique ID (`L<layer>-<FAMILY>-<nn>`), a pass condition and a Default of C or D as the [decision policy](methodology/decision-policy.md) defines them;
2. a row in the [baseline by risk tier](methodology/baselines.md);
3. an entry in the [control map](playbook/control-map.md) and in its layer page under [framework/](framework/README.md);
4. its family in the [glossary](GLOSSARY.md), if the family is new.

IDs are never reused. A retired ID is listed in the glossary's retired-IDs table. `scripts/check_docs.py` enforces all of the above.

A change driven by new research or a new edition of a standard starts with a [research change proposal](templates/research-change-proposal.md). When a pass condition's meaning changes, raise the control's version in [`catalogue/lifecycle.yaml`](catalogue/lifecycle.yaml); the [control lifecycle](methodology/control-lifecycle.md) gives the rules. After any change to the controls or the baseline, regenerate the machine-readable catalogue with `python3 scripts/export_catalogue.py`, then the readable maps ([controls by layer](controls/by-layer.md) and [frameworks we mapped](standards/coverage.md)) with `python3 scripts/render_maps.py`; the checks fail when either is stale.

## Pull request workflow

1. Fork, create a branch and make one focused change.
2. Install the tools and run the same checks CI runs, on a clean checkout merged with `main`:
   ```bash
   pip install -r requirements-dev.txt
   scripts/ci_local.sh --merge-preview
   ```
   It runs every check listed in [How CI checks a change](#how-ci-checks-a-change) and prints one line naming the commit it checked.
3. Fill in every section of the [pull request template](.github/PULL_REQUEST_TEMPLATE.md) and quote that line under "How was it tested?".
4. Code changes follow test-driven development: write the failing test first and say what it would catch.
5. Record a notable change as a changelog fragment, `changelog.d/<topic>.<type>.md` (type one of added, changed, deprecated, removed, fixed or security), holding `- ` entries in the changelog's style. Do not edit `CHANGELOG.md` itself: lines added at the same spot there made open pull requests conflict after every merge. A release runs `python3 scripts/changelog.py release X.Y.Z YYYY-MM-DD` to fold the fragments in.

## How CI checks a change

Changes arrive as small, reviewed pull requests. `.github/workflows/pr-template.yml` checks the [PR template](.github/PULL_REQUEST_TEMPLATE.md) is complete, and `.github/workflows/ci.yml` runs `scripts/checks.sh` on every pull request push in a public repository, where Actions minutes are free, and in a private one only when a pull request is labelled `run-ci` or on a manual run, because there minutes are paid (never again on the push to `main` a merge makes; a newer run cancels a run in progress):

- **Quality:** `ruff check .`, the test suite (`python3 -m pytest` with `pytest-cov`, failing below **90% line coverage**) and `shellcheck`. On `main`, `.github/workflows/badges.yml` publishes the coverage figure behind the coverage badge in the README.
- **Documentation:** `python3 scripts/check_docs.py` checks that control IDs are unique, defined where cited and listed in the [control map](playbook/control-map.md); relative links and anchors resolve; code fences are balanced; YAML files parse; every control has one row in the [baseline by risk tier](methodology/baselines.md) and a Default of C or D, as the [decision policy](methodology/decision-policy.md#2-risk-tiers-proposed-tailoring-not-legal-classification) defines them; every control family has a row in the [glossary](GLOSSARY.md) with its layers; and a retired control ID is cited only if the glossary lists it.
- **Extras:** each `checks.d/*.sh`, where that folder exists, for checks a fork or a downstream copy adds. `tests/test_ci_parity.py` fails if a workflow runs a check that does not go through `scripts/checks.sh`, so local CI cannot miss one.

Local CI is the primary gate; the GitHub workflows are kept lean, and `tests/test_ci_budget.py` fails if one starts running on every push, runs on every pull request push in a private repository, or stops cancelling superseded runs. To run local CI on every `git push` before anything reaches GitHub, opt in to the hook once per clone (`git push --no-verify` skips it for one push):

```bash
git config core.hooksPath .githooks
```

## Licensing of contributions

By contributing you agree that documentation you submit is licensed under [CC BY 4.0](LICENSE-docs) and code under the [MIT License](LICENSE), as the rest of the repository.

## Conduct

Participation is governed by the [Code of Conduct](CODE_OF_CONDUCT.md).
