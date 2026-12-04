# Changelog

Notable changes to the framework, newest first. Versions follow `MAJOR.MINOR.PATCH`; while the framework is a draft (0.x), a minor version may change controls and pass conditions. Control IDs are never reused.

## [Unreleased]

### Added
- **Architecture fitness (L1-FIT-09):** structural rules as executable checks on every change, with coupling, complexity and duplication thresholds; REQUIRED from risk tier R2.
- **The smart-home oven, end to end:** a handbook chapter that follows one product through every layer to a release decision, completed example records under `examples/smart-home-oven/`, and three diagrams (runtime gates, the oven's path, OWASP coverage).
- **Website:** a landing page at the site root; the interactive agent controls guide moves to a sub-page.
- **Quality gates for the repository itself:** test coverage measured and enforced (minimum 90%), a coverage badge, and a check that every CI step runs through `scripts/checks.sh`.
- `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, this changelog, `CITATION.cff` and issue templates.

### Changed
- **L1-ARC-01 Architecture:** every quality the architecture claims now needs a concrete scenario with evidence.
- README rewritten as the project's front page.

## [0.2.2] - 2026-12-03
### Added
- Controls for feature off switches, dry runs, staged rollout and edge-case smoke tests.
- Evidence plans and stopping rules; claim-centric traceability and semantic reconciliation; discovery patterns for finding new defects.
- The interactive guide served from the website.

## [0.2.1] - 2026-12-02
### Added
- The interactive agent controls guide (`site/`).

## [0.2.0] - 2026-12-02
### Added
- The 23 agent controls, with baselines, and their OWASP agentic-risk coverage appendix.
- The smart-home oven composition example.

## [0.1.0] - 2026-12-01
### Added
- First public release: the seven-layer framework, control catalogue, decision policy and risk-tier baselines, methodology, playbook, templates and the illustrated handbook.
