# Changelog

Notable changes to the framework, newest first. Versions follow `MAJOR.MINOR.PATCH`; while the framework is a draft (0.x), a minor version may change controls and pass conditions. Control IDs are never reused.

## [Unreleased]

Pending changes are files in [`changelog.d/`](changelog.d/), one per pull request; `python3 scripts/changelog.py preview` shows them as a section.

## [0.7.1] - 2026-12-22

A fix to the badge verification page. No control changed.

### Fixed
- **Badge verification page:** a badge that says RECOMMEND or RECOMMEND WITH CONDITIONS is accepted. The page knew the decision policy's words by other names, so it refused every badge except one that says BLOCK.

## [0.7.0] - 2026-12-15

A new control for change integrity (every change reviewed by someone other than its author, with its checks green), stricter security fix deadlines and approved, calibrated AI assessors, and readable maps of the controls by layer and of every framework we mapped, in plain words and on the website. STATUS.md says which claims you can check here and which are only planned.

### Added
- **L6-CHG-16 Change integrity** (`controls/change-controls.md`, REQUIRED from R2, Default C): every change
  that reached the release branch since the last release came through a merged pull request, with the
  branch's required checks passing on the merged commit, and was approved by someone other than its author
  (a completed automated review counts at R2, a person from R3). The evidence is the code host's own record
  of pull requests, reviews, checks and branch events. Mapped to PCI DSS 6, NIST SSDF PW.7, CSA CCM CCC and
  CIS Control 16.
- **STATUS.md: what is shown, and what is only planned.** Every claim the repository or website makes, with
  its status (checkable here, written, offered but not shown, early access, planned or not offered) and a
  link to its evidence; a test keeps each row's status and link in place.
- **README "What you can get today":** applying the method yourself, an assessment from us, or the checks in
  your own pipeline (early access), and how each is reached.
- Two readable maps generated from the catalogue: controls by layer (`controls/by-layer.md`) lists
  every control under its layer (L0 to L6) with its default, the lowest risk tier that requires it
  and the frameworks it maps to, and frameworks we mapped (`standards/coverage.md`) explains each
  mapped framework in plain words, with items covered, gaps and the layers its controls come
  from. `scripts/render_maps.py --check` keeps both in step with the catalogue.
- A page on the website, `frameworks-map.html`, showing the seven layers, a grid of where each
  mapped framework lands by layer, every framework item in plain words with its controls or its
  gap, and every control by layer. It is generated with the readable maps, so it cannot drift from
  the catalogue, and reads without JavaScript. `standards/coverage.md` gains each item in plain
  words, and `standards/plain-words.yaml` must now give every crosswalk item in plain words.
- Every control now says why it matters for three kinds of product, in plain words: a hobby project, a business with users, and a regulated firm (`controls/why-it-matters.yaml`). Controls by layer (`controls/by-layer.md`) shows them under each layer, and assessment tools can read the file to explain their findings for the right audience. `scripts/render_maps.py` fails when a live control has no entry or an entry lacks one of the three.

### Changed
- **L1-SEC-03 Secure design** (version 2): from R2, each known vulnerability or security finding is fixed
  within the tier's deadline or carries an unexpired owner exception. Unless the owner sets shorter: critical
  within 90 days at R2 and 30 days at R3 and R4, high within 180 and 90 days. Now mapped to CRA Annex I
  Part II(2) and NIST SSDF RV.2.
- **L6-AIN-14 Assessor integrity** (version 2): from R2, an AI assessor uses a model the assessed
  organisation approved and pinned to a version, that met the calibration bar on seeded defects, with
  provider, model and version recorded; its finding counts as confirmed only when a test the tooling ran
  reproduces it.

### Fixed
- Static-checks benchmark: a finding the clean base also raised can no longer be credited as catching a
  seeded defect, a label can name the `rule` that must catch it, and the results report catches where
  more than one finding could have been the catch. Re-scoring both published runs changed no number
  (scoring revision 2; see the benchmark's "Scoring revisions").
- The README badge and Status note, and the roadmap, said "v0.4 draft" after later releases. The badge now
  reads the version from the catalogue, and the roadmap notes the published static-checks benchmark.

## [0.6.0] - 2026-12-09

New controls for third-party product assurance, with a black-box profile, and the first user-facing obligation controls: accessibility conformance, AI disclosure, fair consent and opt-out choices, exit as easy as entry, payment authorisation, truthful prices and script integrity on payment pages. New crosswalks to the CIS Controls, CSA CCM, AICM and MAESTRO, ISO/IEC 42001, WCAG 2.2, EN 301 549, the EU AI Act and PCI DSS 4.0.1. Six controls now say what each tier must show to catch subtle bugs and misread requirements, and at R1 and R2 an unproven critical control becomes a sign-off condition instead of a block.

### Added
- **Black-box profile** (`profiles/black-box.md`, control pack `profiles/black-box.pack.yaml`) for assessing a
  product someone else built from what the assessor is given: the code, the running product, the artifacts
  that ship, or any mix. It routes each control to the evidence that can show it, keeps controls nothing
  given can show as NOT_ASSESSED (never NOT_APPLICABLE), never counts suppliers' documents as evidence, and
  sets when testing a supplier-hosted product needs the supplier's permission. Profiles `black-box/hosted`
  and `black-box/artifact`.
- **L6-TPA-15 Third-party product assurance** (`controls/third-party-controls.md`, REQUIRED from R2, Default C):
  what was assessed is pinned, no control rests on a supplier's document, each blind spot names the
  input that would close it and a critical one blocks with no waiver (only testing it or an approved narrowing of
  scope clears it), the
  exit export is exercised, changes since the last assessment are triaged, and active tests on a
  supplier-hosted instance stay inside a recorded authorization.
- Phase 1 results of the blind holdout pilot: installed scanners against the static-checks route, two runs each on 46 sealed cases. The route caught 13 of 29 seeded defects (45%) against 9 (31%), every scanner catch included, at 50% precision against 60%. H1a is not supported, and recall fell 55 points from the development corpus, which the preregistration reports as rules tuned to that corpus.
- **CIS Controls crosswalk** (`catalogue/crosswalks/cis-controls-8.1.yaml`): the controls are mapped to the 18
  CIS Critical Security Controls v8.1 at control level. The CIS Controls are licensed CC BY-NC-ND 4.0, so the file
  holds control numbers and names only. Enterprise-wide controls (devices, networks, e-mail and browsers, malware
  defences, staff training) are listed as known gaps.
- **Cloud Security Alliance crosswalks** (`catalogue/crosswalks/`): the controls are mapped at domain level to the
  Cloud Controls Matrix 4.1 and the AI Controls Matrix 1.1, and at layer level to the MAESTRO agentic threat
  modelling framework, so teams answering CSA-based questionnaires can cite the framework's evidence. CSA's terms
  forbid redistributing the matrices, so the files hold domain codes and names only. Facilities, staff, staff
  devices, key management and portability are listed as known gaps. MAESTRO v2 is on the standards watchlist.
- **ISO/IEC 42001 crosswalk** (`catalogue/crosswalks/iso-iec-42001-2023.yaml`): the controls are mapped to the 38
  Annex A reference controls of ISO/IEC 42001:2023 by number and short title only, as ISO text is copyrighted.
  Organisation-level controls (AI policy, concerns and external reporting channels, staff competence, societal
  impact, customer relationships) are listed as known gaps.
- **L3-ACC-08 Accessibility conformance** (`controls/user-facing-controls.md`): the first of the user-facing obligation
  controls, which test what a law or a mandatory standard requires of a product's interface. Where an accessibility law
  applies (the European Accessibility Act, ADA Title II, Section 508), every screen and state of the critical journeys
  must meet WCAG 2.2 Level A and AA on every supported platform, with manual checks for what automation cannot decide;
  scanning alone never passes. OPTIONAL at R1, REQUIRED from R2, NOT_APPLICABLE where no such law applies.
- **WCAG 2.2 and EN 301 549 crosswalks** (`catalogue/crosswalks/wcag-2.2.yaml`, `etsi-en-301-549-3.2.1.yaml`): guideline
  and clause level, numbers and names only.
- The landing page states how many controls the catalogue holds, across seven layers, and a test keeps
  the number equal to `catalogue/controls.json`.
- **L3-AID-09 AI disclosure and content marking** (`controls/user-facing-controls.md`): tests the AI Act's Article 50
  duties on the running product. People are told they are dealing with an AI before or at the first exchange on every
  channel, synthetic outputs carry a machine-readable mark the named detector finds even after the product's own export
  and compression, deep fakes and public-interest text are labelled, and people are told before emotion recognition or
  biometric categorisation runs. OPTIONAL at R1, REQUIRED from R2.
- **EU AI Act crosswalk** (`catalogue/crosswalks/eu-ai-act-2024-1689.yaml`): the product-level articles, with Article 50
  paragraph by paragraph.
- **L3-CHO-10 Fair consent and opt-out choices** and **L3-EXIT-11 Exit as easy as entry**
  (`controls/user-facing-controls.md`): nothing that needs consent runs before consent, refusing and withdrawing are as
  easy as accepting, choices are kept and opt-out preference signals such as Global Privacy Control are honoured
  (ePrivacy 5(3), GDPR 7, CCPA regulations 7004 and 7025, DSA 25); and the EU withdrawal function, online cancellation
  no harder than sign-up, and notice before a trial converts (Consumer Rights Directive 11a, ROSCA, state automatic
  renewal laws). Both OPTIONAL at R1, REQUIRED from R2.
- **L3-PAY-12 Payment shows what is authorised** and **L3-PRC-13 Truthful price and order commitment**
  (`controls/user-facing-controls.md`): the payer authenticates against the exact amount and payee, a changed payment
  needs a new authentication, and the payee verification result is shown before authorising (PSD2 strong customer
  authentication standards, Instant Payments Regulation); and the first price includes mandatory fees, prior prices are
  the lowest of the reference period, the order control says it creates an obligation to pay, and no paid extra is
  pre-selected (Consumer Rights and Price Indication Directives, UK DMCC Act, FTC fees rule). Both OPTIONAL at R1,
  REQUIRED from R2.
- **L3-CSP-14 Script integrity on payment pages** (`controls/user-facing-controls.md`): every script on a page where
  people enter payment data is inventoried and authorised, the browser refuses unauthorised code, and changes to scripts
  and security headers are detected within the set interval (PCI DSS 4.0.1 requirements 6.4.3 and 11.6.1). OPTIONAL at
  R1, REQUIRED from R2. Also maps it to ASVS V3.
- **PCI DSS 4.0.1 crosswalk** (`catalogue/crosswalks/pci-dss-4.0.1.yaml`): principal requirements plus 6.4.3 and 11.6.1,
  numbers and our own short titles only.

### Changed
- Release rules: at R1 and R2, a planned critical instance that is only PARTIAL or NOT_ASSESSED, with no failed, blocked or expired check, no longer blocks on its own. It becomes a named sign-off condition of RECOMMEND WITH CONDITIONS, which the accountable owner signs off with evidence or accepts with a reason and an expiry before approval. Its status is unchanged and nothing reads as PASS. FAIL, BLOCKED and EXPIRED, unresolved critical claims, material counterevidence, missing critical scope and absent required approvals still block at every tier, and R3 and R4 keep the rule as written. The strict rule (now in the glossary) applies the BLOCK rule at R1 and R2 too, by the operator's choice or a profile's; the black-box profile and L6-TPA-15 apply it at every tier. The handbook, adoption rule, tooling design, review checks and compositional assurance follow. The release-decision template, glossary and methodology overview follow.
- L6-GATE-01 (version 3) tests the R1 and R2 sign-off rule, with its test cases listed under the controls table: a critical instance that is only PARTIAL or NOT_ASSESSED gives RECOMMEND WITH CONDITIONS with a named sign-off condition, one with a failed, blocked or expired check still blocks, FAIL, BLOCKED and EXPIRED still block, and the strict rule blocks. Results and sign-offs recorded against version 2 need review.
- **Static-checks benchmark:** 44 cases (was 29), with new seeded and trap cases for weak randomness,
  HTML built with `str.format`, recursive merges into shared objects, and access checks a change
  removes. Each case is now built as a change off `origin/main`, so a checker can see what the change
  removes, and the missing-ownership-check gap is now covered. Results re-measured.
- L0-SEM-01, L0-REQ-02, L2-NUM-03, L2-NEG-05, L2-REG-06 and L3-JRN-01 raised to version 2: their pass conditions now say what each risk tier must show to catch subtle bugs and misread requirements, in the new test effectiveness and requirement fidelity page (methodology/test-effectiveness.md). That covers requirements quality, two-way traceability to passing acceptance tests, a non-author sign-off when an acceptance test changes with its code, mutation score thresholds of 60%, 75% and 85% at R2, R3 and R4, generative testing depth, an executable numeric oracle from R3, and checking the running product against the stated requirement. A finding raised by reading alone stays PARTIAL until a test reproduces it.

### Fixed
- **Static-checks benchmark:** the `js-trap-guarded-merge` trap really is safe now. It reused an
  inherited property such as `toString` as a merge target, so user JSON could change a shared
  function. It now merges only into the target's own objects, a test proves it, and the results
  were re-measured, with no change.
- The framework's own assessment (`assurance.yaml`) serves the guide with `scripts/serve_site.py`, which sends the headers in `site/vercel.json` and the 404 page as Vercel does, and leaves the deliberately insecure benchmark corpora out. The reference tooling had reported a missing CSP, no framing protection, a dead-end not-found page and three P0s from seeded benchmark flaws, none of them true of the framework or the deployed site.

## [0.5.0] - 2026-12-04

Four new controls: least privilege and credential scope, staged release with automatic rollback, secrets kept out of model context, and a token and cost envelope. The README is rewritten for first-time visitors. The first public release after v0.4.4, so it also carries everything listed under 0.4.5.

### Added
- **Blast radius controls** (`controls/blast-radius-controls.md`): L1-PRIV-10 Least privilege and credential scope
  (REQUIRED from R2) makes least privilege checkable on its own for the product and its delivery pipeline: every
  identity listed with its rights and expiry, no unexplained wildcards, federated rather than long-lived secrets, an
  executed denial check, and an owner who accepts what a compromise could reach. L5-ROL-15 Staged release and
  automatic rollback (REQUIRED at R3 and R4, Default D) asks that a consequential release reaches users in stages with exposure
  limits and agreed health signals, and rolls back by itself, rehearsed for the release's version.
- **Model usage controls** (`controls/model-usage-controls.md`), for any product that sends requests to an AI model.
  L2-CTX-13 Secrets kept out of model context and traces (REQUIRED from R2, Default C) asks that no secret reaches a
  prompt, retrieved document, memory or tool result, that tools get credentials from code outside the model, and that
  prompts and traces sent to logs and observability tools are redacted, shown by a canary test. It fills the OWASP
  LLM07 gap for secrets placed in system prompts. L4-TOK-20 Token and cost envelope (REQUIRED from R2, Default D)
  measures cost per successful task (all trials' cost over the successful ones) and the costliest single trial, on a task suite in repeated trials, against an
  owner-set budget and the last accepted baseline, with the traces reviewed for waste, context overflow that keeps
  the system instructions, and quotas per end user and tenant.
- **Control pack references and crosswalks are checked on export:** `scripts/export_catalogue.py` now fails when a pack in `profiles/` is malformed, names an overlay or profile control that is not in the catalogue, maps a crosswalked standard to an item the crosswalk does not list, uses a control id that is not upper case with the pack's prefix, or has a pack name that does not match its file. It also fails when any crosswalk, pack or lifecycle file repeats a YAML key, where before the last value was silently kept. YAML merge keys still work. The full pack schema stays the tooling's to enforce.
- **A worked banking example** (`handbook/banking-assistant.md`, `examples/banking-assistant/`): a fictional bank's chat
  assistant followed through four conversations (a balance, a payment, a dispute and an attack) to a BLOCK, its fixes and
  a RECOMMEND with signed sign-offs. Nine filled-in records, including a controls plan covering all 87 catalogue controls,
  red-team tasks, the effort the story assumes, and regulatory applicability questions for DORA, the EU AI Act, PSD2,
  verification of payee, PCI DSS and GDPR that make no compliance claim. A new visual shows the five gates for a payment, and a
  new site page (`site/banking-assistant.html`) lets a reader step through the conversations and switch the gates off one at a time.
- **Blind comparative pilot, preregistered:** `benchmarks/blind-pilot/PREREGISTRATION.md` fixes, before any holdout
  case is written, the arms (installed scanners against the static checks; review arms only with a
  budget approved), the sealed holdout and its leakage checks, blinded adjudication, the measures (including
  critical misses, severity-weighted misses and triage effort) and the analysis. Nothing is run yet.
- **Cloud well-architected crosswalks** (`catalogue/crosswalks/`): the controls are mapped at pillar level to the
  AWS Well-Architected Framework (with its Machine Learning and Generative AI lenses), the Azure Well-Architected
  Framework (with its guidance for AI workloads) and the Google Cloud Well-Architected Framework (with its AI and ML
  perspective), so cloud customers can cite the framework's evidence in the reviews they already run. These
  frameworks are design guidance, so a mapping is evidence for a pillar, not an answer to the provider's review
  questions. Cost and sustainability are listed as known gaps. L5-ROL-15 Staged release and automatic rollback
  supports the operational excellence and reliability pillars.

### Changed
- The README's first screen now says who the framework is for, offers a five-minute "Try it" box (including the static-checks benchmark), says it is a draft, and routes engineers and QA, security, and leaders to one page each; the status note moved to its own section near the end and lists what is published.
- The README is now for visitors: its Development section moved to CONTRIBUTING.md ("How CI checks a change"), and it links the static-checks benchmark from the README.
- **Cloud well-architected crosswalks**: the AI cost pillars (AWS Generative AI Lens, Azure AI workloads, Google Cloud
  AI and ML perspective) now map to L4-TOK-20 Token and cost envelope, and their AI security pillars to L2-CTX-13
  Secrets kept out of model context and traces. The Machine Learning Lens cost pillar stays a gap.
- **Verify-page tests run on GitHub CI:** `tests/test_site_verify.py` used to skip there (no Playwright), so a
  change to `site/verify.html` could merge untested. CI now installs `playwright-core` (no browser
  download), runs the tests in the runner's own Chrome, and sets `REQUIRE_BROWSER_TESTS`, which turns a
  missing tool into a failure instead of a skip.

## [0.4.5] - 2026-12-04

Fixes from an independent review of v0.4.4, in the badge verification page and the site walkthrough. An optional pack adds nine controls for Cyber Resilience Act readiness; no core control or pass condition changed.

### Added
- **CRA readiness control pack:** `profiles/cra.pack.yaml` adds nine controls for the main EU Cyber Resilience Act obligations the framework's controls do not test directly: risk assessment, SBOM, coordinated disclosure, security advisories, secure updates, Article 14 reporting (24-hour early warning, 72-hour notification, final report), a support period of at least five years unless use is shorter, data removal and technical documentation. Controls for Annex I requirements map themselves to those items, so coverage by standard counts them. The pack also tightens L0-REG-07, L1-SEC-03, L6-DRIFT-02 and L6-RISK-04 and has a `cra/readiness` profile. It is a readiness aid, not a conformity assessment or legal advice.
- **Static-checks benchmark** (`benchmarks/static-checks/`): 29 small cases (clean projects, the same
  projects with one seeded defect each, and traps that look risky but are safe), their labels, a
  scorer and the latest results. It counts false alarms as well as catches, with 95% intervals, and
  the tests fail unless the published results are the score of the published findings on this
  corpus.

### Changed
- Release builds fold late changelog entries into the release they ship, so a change merged during release preparation no longer holds the release back.

### Fixed
- Badge verification page: a signed badge whose issue or expiry date has the right shape but is not a real moment (a 13th month, a 60th second, 30 February) is refused. In v0.4.4 such a badge passed every date check and read as valid with no expiry.
- Badge verification page: an expected signer that came from the badge link no longer silences the note that the badge was signed by one account and published by another. Only a signer the reader typed, and that differs from the link's, does. Badge addresses with a port, with credentials, or with an account or repository name GitHub would not accept are refused, and an unexpected reply from GitHub is explained.
- Site walkthrough: the play and step controls come before the panels they control, playback waits while the pointer is on a panel and each step stays for 7 seconds, the play button no longer announces itself as both "Pause" and "pressed", the tier picker is hidden when scripts are off, and a tier change is announced with its layer names. The planning panel's figures are headed as checks, not controls. New browser tests cover the walkthrough with and without scripts.
- `scripts/changelog.py release` accepts only an `X.Y.Z` version and a real `YYYY-MM-DD` date, and refuses to add to a release that is not the newest section, so a published release is never rewritten.
- `scripts/export_catalogue.py --check --exact` compares the committed catalogue byte for byte; releases use it, so a changed catalogue still labelled with a released version cannot be published as that version. Pull requests keep tolerating a changed `+unreleased` mark.

## [0.4.4] - 2026-12-04

No control or pass condition changed in this version. Controls gained mappings to further standards.

### Added
- Site: a badge verification page, `/verify.html`. It checks an assurance badge in the browser: an Ed25519 SSH signature over the claim, against the signing keys GitHub lists for the account the claim names (or a key the reader pastes), that the claim has not expired, and that it lasts no more than 90 days. The page names the signer, shows the repository the badge is published in and warns when they differ, accepts an expected signer, checks a pinned GitHub account id, and shows nothing from a claim whose signature fails. The site's content policy now allows fetches from raw.githubusercontent.com and api.github.com, the only hosts the page reads.
- **Candidate profile for AI-written code** (`profiles/ai-written-code.md`) and its control pack: a release gate whose floor is each condition of Sonar's gate for AI code, mapped to controls with what is automated today; checks for the holes scans of AI-built web apps keep finding (source maps, CSRF, unauthenticated writes, security headers, row-level security); and eight controls made stricter or critical at low risk tiers.
- Standards crosswalks as catalogue data: `catalogue/crosswalks/` maps the controls to OWASP ASVS 5.0 (chapters), NIST SSDF 1.1 (practices), OWASP SAMM 2 (practices), OWASP AISVS 1.01 (chapters), the Cyber Resilience Act's Annex I (requirements), the OWASP Top 10 for LLM Applications 2025 and for Agentic Applications 2026 (risks), and tags them with ISO/IEC 25010:2023 quality characteristics. Items no control covers stay listed as known gaps. Each control's `mappings` in `catalogue/controls.json` gain the items it maps to (format 1, unchanged schema), and the crosswalks are exported to a new `catalogue/standards.json` with its own schema, `schemas/standards.schema.json`. The mappings are ours and are not a compliance claim.
- Review and QA checks: family RF-16, more code than the change needs (unused code, one-use abstractions, avoidable dependencies, oversized changes). It gives the reviewer's question, signals a tool can report under L1-MNT-04, advisory at R1 and R2 and a required disposition at R3 and R4, and how the signals were calibrated on past pull requests. New practice lesson.

### Changed
- The pull-request description check and the coverage badge workflow run only in a public repository; in a private one they would only spend billed Actions minutes, and contributors run the description check locally.
- Removed an unused helper from the documentation checker.
- Site: "See how it works" is a guided walkthrough of one illustrative assessment through the eight engagement steps, from scope to a release decision. It plays once when scrolled into view, can be stepped or paused, respects reduced motion, and shows every step as a card without scripts.
- Site address test covers every text file in the repository, one canonical address per page and a robots file that blocks nothing.
- Changelog fragments: a pull request adds `changelog.d/<topic>.<type>.md` instead of editing `CHANGELOG.md`, and `scripts/changelog.py release` folds them in at release time, so open pull requests no longer conflict on the changelog after each merge. The catalogue version counts fragments as pending changes.

### Fixed
- `scripts/changelog.py release` run again for the same version adds to that version's section and keeps its date, instead of writing a second heading. The catalogue check no longer fails when only the `+unreleased` mark differs: which changes are pending depends on what else has merged, so a release or a fragment merged by another pull request could turn main red without either pull request being wrong.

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
