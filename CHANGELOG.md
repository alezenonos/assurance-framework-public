# Changelog

Notable changes to the framework, newest first. Versions follow `MAJOR.MINOR.PATCH`; while the framework is a draft (0.x), a minor version may change controls and pass conditions. Control IDs are never reused.

## [Unreleased]

## [0.4.3] - 2026-12-04

No control, pass condition or mapping changed in this version.

### Changed
- Review and QA checks: "When no reviewer ran" says an unreviewed change is never evidence for a PASS and that a critical instance blocks under the release rules, and describes an independent fallback review and its limits.
- Review and QA checks name the cases a third round of review findings turned up: checks triggered by data the checked party controls (RF-01), uncommon parser features and entry types (RF-03), sentinel states (RF-06), shallow checkouts (RF-07), projects in a subfolder (RF-10), short landscape screens (RF-11) and every lifecycle step in a round trip (RF-14). New practice lesson: measure a findings classifier on findings it was not tuned to.
- The site's address is https://codeassurance.dev. Pages declare it as their canonical and sharing address, a sitemap and robots file list them, and the links in this repository point to it.

### Fixed
- The control catalogue no longer dates shipped controls as unreleased: L1-FIT-09 was introduced in 0.3.0, and L6-AIN-14 and the v2 changes to L6-GATE-01, L6-ISS-03 and L6-EVID-05 in 0.4.0. The export now refuses a released catalogue that still says `unreleased`, and a lifecycle date that names no release.

## [0.4.2] - 2026-12-04

No control, pass condition or mapping changed in this version.

### Added
- **Review and QA checks by defect family:** fifteen families of defects that code review keeps finding, each with the reviewer's question and the check that catches it at unit, integration, end-to-end and release level. Two new families from the latest review round: a second path (merge, rebuilt report, second format) dropping what the first carries, and trusted inputs read after the assessed code ran.
- Two practice lessons for those families; the pull request template asks for the family questions.

### Changed
- README and roadmap status: the machine-readable catalogue and its schema are the first part of Phase 1, so the status no longer says the only executable code checks the documentation.

### Fixed
- Site on phones: the navigation opens from a menu button, and the menu stays within short and landscape screens.

## [0.4.1] - 2026-12-04

No control, pass condition or mapping changed in this version.

### Fixed
- Site on phones: the stacked tables in the agent controls guide wrap their control links instead of overlapping, and small links and buttons have larger tap targets.

## [0.4.0] - 2026-12-04

### Added
- **Assessor integrity (L6-AIN-14):** the assessment must hold up against the party being assessed: repository content is untrusted input to AI assessors, suppressions and plan changes are reported, sign-offs and baselines are not self-accepted, evidence is sealed and (at R3 and R4) signed, a hostile test project runs against the tooling, and conformance statements never present PARTIAL as passed. REQUIRED from R2.

### Changed
- **L6-GATE-01 v2:** the gate test covers every release blocker in the decision policy on its own, and a confirmed FAIL is never downgraded later in a run.
- **L6-ISS-03 v2:** every review finding gets a recorded disposition before merge; findings are harvested and classified each release, and a P1 or repeated family gets a control, check or regression test.
- **L6-EVID-05 v2:** verification reads committed inputs only, follows no symbolic link, keeps exemptions no wider than their compensating test, and regenerates or removes derived outputs when their source changes.
- Five practice lessons from our own review findings; the watchlist gains our review findings as a source.
- README opens with the smart-home oven story as the reason the framework exists, with the five runtime gates and links to the full walkthrough.
- Every section index and reference page opens with a one-line summary and callouts; the framework layer pages each show their question and what the layer means in the oven example.
- The first-assessment walkthrough is rebuilt around a flow of the eight steps, a step table and the oven slice as headed steps. The other handbook pages gain summaries and section maps.
- The agent controls guide on the site uses the landing page's fonts, colours and navigation, and routes leaders, engineers and security reviewers to the part written for them.

### Security
- The site sends a Content-Security-Policy and other security headers, serves its fonts itself and loads nothing from third parties; tests pin the script hashes and font files.

## [0.3.0] - 2026-12-04

### Added
- **Machine-readable, versioned catalogue:** `catalogue/controls.json`, exported from the documents by `scripts/export_catalogue.py` and validated against `schemas/catalogue.schema.json`, so tools stop parsing Markdown tables. Each control carries a version, a status, sources and mappings; the agent controls carry their OWASP risk tags as a mapping and their **Fails if** field as the pass condition.
- **Control lifecycle and research intake:** versioning and status rules, evidence grades, a research change proposal template and a watchlist of the standards and research the framework tracks (`standards/watchlist.yaml`).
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
