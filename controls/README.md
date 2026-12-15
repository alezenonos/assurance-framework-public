# Control catalogue

**In short:** every universal control, with what it checks and what counts as a pass. Agent controls have [their own catalogue](agent-controls.md); domain controls live in [profiles](../profiles/README.md). [Controls by layer](by-layer.md) lists all of them under their layer, with the frameworks each maps to.

> [!NOTE]
> Proposed controls. A control is not implemented or passed because it appears here.

Each row is a proposed control with an ID, minimum assessment and pass condition; the [glossary](../GLOSSARY.md) explains the ID's parts and every family. Whether an instance is critical is decided with the [decision policy](../methodology/decision-policy.md#2-risk-tiers-proposed-tailoring-not-legal-classification)'s six-item list; a profile may add categories. The Default column (C presumed critical, D decide per instance) is defined there. See [control template](../templates/control.md).

| ID | Control | Minimum verification / pass condition | Default |
|---|---|---|---|
| L0-SEM-01 | Agreed semantics | Glossary and owner-approved definitions include states, units, time, identity, source precedence; every term a critical requirement uses is defined, and each place the code reads a term differently is fixed or answered by the owner ([tiers](../methodology/test-effectiveness.md)) | C |
| L0-REQ-02 | Testable requirements | Atomic requirements with stable IDs meet the quality rules; acceptance examples; each critical requirement traces to an acceptance test that ran and passed on the assessed revision (two-way from R3); an acceptance test changed together with the code it tests is reported, and from R2 signed off (by the requirement's owner at R2, by someone other than its author from R3); consequential ambiguities resolved ([tiers](../methodology/test-effectiveness.md)) | C |
| L0-DEC-03 | Decision completeness | Decision table covers conflicts, missing evidence, failures and boundaries | C |
| L0-USE-04 | Intended use | Users, outcomes, exclusions and misuse risks approved | C |
| L1-ARC-01 | Architecture | Passes when an independent reviewer has traced every critical path and boundary in the actual code and the architecture decision records (ADRs) agree with it; no critical path is left unexplained; and every quality the architecture claims (for example scalability, modifiability or availability) has a concrete scenario with evidence that it holds | D |
| L1-BLD-02 | Reproducible build | Pinned dependencies, clean build, supported runtimes | D |
| L1-SEC-03 | Secure design | Threat model, dependency/secrets scans, least privilege and privacy controls verified. From R2, each known vulnerability or security finding (a scanner alert, a security issue, a finding filed by the assessment) is fixed within the tier's deadline or carries an unexpired exception from its owner: unless the owner sets shorter, a critical one within 90 days at R2 and 30 days at R3 and R4, a high one within 180 days at R2 and 90 days at R3 and R4, counted from when it became known | C |
| L1-MNT-04 | Maintainability | Critical changes reviewed for complexity, dead code, duplication, docs/tests | D |
| L1-FIT-09 | Architecture fitness | Passes when the architecture's structural rules (which modules and layers may depend on which, no dependency cycles among critical modules, unit boundaries respected) are executable checks that run on every change and pass on the release revision, and agreed thresholds for coupling, complexity and duplication hold for critical modules; each breach is a recorded finding, and a rule is relaxed only by an approved ADR | D |
| L2-ID-01 | Entity integrity | Wrong/missing IDs rejected before display, cache or persistence; canonical valid ID accepted | C |
| L2-CON-02 | Consumer compatibility | Actual producer responses across all states and boundary cases pass consumer; incompatible version rejected | C |
| L2-NUM-03 | Numeric invariants | Independent oracle validates ranges, units, rounding, finiteness and totals before and after serialization; from R3 the oracle is executable: a metamorphic relation, differential reference or property test that runs in the suite ([tiers](../methodology/test-effectiveness.md)) | C |
| L2-STATE-04 | State and concurrency | Race, stale, cancellation, retry, cache isolation and idempotency scenarios pass | C |
| L2-NEG-05 | Negative and generative testing | Critical boundary, malformed, missing, inconsistent inputs exercised; generative tests at the tier's depth: schema-driven fuzzing of an exposed API with no server error or schema violation from R2, property-based tests on critical paths from R3, coverage-guided fuzzing of critical parsers at R4 ([tiers](../methodology/test-effectiveness.md)) | D |
| L2-REG-06 | Regression effectiveness | Material fixes have failing-before/passing-after tests; mutation score on critical paths (and changed lines from R3) meets the tier's threshold, 60%, 75% and 85% at R2, R3 and R4, and at R4 each surviving mutant is killed, recorded as equivalent with a reason, or accepted by the owner with a reason ([tiers](../methodology/test-effectiveness.md)) | D |
| L3-JRN-01 | Critical journeys | Supported user journeys with independent expected outcomes pass; from R2, behaviour on the running product is compared with each critical journey's success criterion and requirement, and a divergence is a failure once a test reproduces it and the requirement's owner confirms the reading ([tiers](../methodology/test-effectiveness.md)) | C |
| L3-ERR-02 | Error comprehension | Structured errors show accurate, distinct states and actions; inappropriate retries absent | C |
| L3-XCH-03 | Cross-channel facts | UI, API, report, agent retain entity, numbers, provenance, uncertainty and date | C |
| L3-UX-04 | Usability/accessibility | Passes when representative people, observed on the supported devices, complete the critical tasks, including with keyboard and assistive technology, and visual checks find no blocking issue within the agreed accessibility scope | D |
| L3-CLAIM-05 | Claim interpretation | Users distinguish facts, estimates, limits, unknowns and approvals; no misleading critical claims | C |
| L4-DAT-01 | Semantic freshness | Explicit effective date/version and compatibility validation at ingest and consumer/model boundary | C |
| L4-DAT-02 | Data consistency | Independent reconciliation, duplicates, coverage and conflicting inputs checked; quarantine on invalid data | C |
| L4-DAT-03 | Provenance & rights | Sources, permissions, versions, transformations, retention traceable | C |
| L4-COV-04 | Evidence coverage | The evidence behind a claim covers the population, time period and, where relevant, area the claim is about; inadequate coverage yields unknown, never a confident answer | C |
| L4-DOM-05 | Domain validity | Expert-approved rules and reference cases; preserve meaning/limitations across channels | C |
| L4-ML-06 | Independent validation | Tuning/calibration isolated from locked evaluation; spatial/time/entity leakage checks; report sample counts | C |
| L4-ML-07 | Served model validity | Comparison with a simple model and the incumbent, subgroup, bias, calibration, tail, width, eligibility/abstention and coverage pass preregistered targets | C |
| L4-ML-08 | Model release contract | Actual candidate wire responses, metadata incl. empty bins, rare numeric boundaries, no-value states validated with consumer | C |
| L4-AGT-09 | Agent evaluation | Independent tasks, allowed trajectories, arguments, grounding, abstention, repeatability and tool failures meet thresholds | C |
| L5-RES-01 | Durable safety state | Restart/fault injection proves fail-closed safety latch and authorized reset; no-observation state explicit | C |
| L5-REL-02 | Reliability & latency | Load/degradation/cold-start within agreed SLOs and budgets; bounded retries | D |
| L5-SEC-03 | Runtime security/privacy | Authorized scoped tests confirm access controls and no material exposure | C |
| L5-REC-04 | Recovery | Restore, rollback, version compatibility and recovery targets tested, including reversal or compensation of automated actions; each consequential feature has an off switch, rehearsed in the deployed environment, that leaves data and dependants in a defined state | C |
| L5-OBS-05 | Observability | Passes when a seeded event produces the expected metrics, logs and traces, its alert reaches the named owner with a runbook, and missing telemetry is itself detected | D |
| L6-GATE-01 | Evidence-based release gate | Releases follow the decision policy's release rules: every planned critical instance PASS with fresh evidence, no unapproved failure or unknown. At R1 and R2 that includes the sign-off rule: a critical instance that is only PARTIAL or NOT_ASSESSED is a named condition, not a PASS. The gate applying them is itself tested once per change to it, with every [gate test case](#gate-test-cases) on its own: each BLOCK condition in the decision policy, each sign-off case, and complete fresh passing evidence giving RECOMMEND. A confirmed FAIL stays FAIL whatever happens later in the run (a cap, a retry, another tool's error), and the candidate is checked unchanged at the end of the run. For a small project the gate can be a written checklist walked through these cases | C |
| L6-DRIFT-02 | Monitoring and change | Source/model/service changes detected, triaged, escalated; response drills | C |
| L6-ISS-03 | Learning loop | Escaped defects traced to missing/weak controls and permanent regressions; independent fix verification. Every review finding on a change, from a person or a tool, has a recorded disposition (fixed with the commit, or declined with the reason) before the change merges. At least once per release, findings since the last release are harvested and classified into failure families; any P1 finding, and any family seen twice, gets a control change, a check or a permanent regression test, or a recorded decision not to | D |
| L6-RISK-04 | Governance | Passes when ownership, exceptions with their expiry, scope, legal applicability and independent review are recorded for the release | C |

## Tailoring

### Gate test cases

The cases L6-GATE-01 asks the gate to be tested with, each on its own:

- At every tier, a critical instance that is FAIL, BLOCKED or EXPIRED blocks.
- At R1 and R2, a critical instance that is PARTIAL but has a failed, blocked or expired check blocks.
- At R3 and R4, a critical instance that is PARTIAL or NOT_ASSESSED blocks. At R1 and R2 it blocks too under the [strict rule](../methodology/decision-policy.md#3-release-rules).
- Otherwise, at R1 and R2, a critical instance that is PARTIAL or NOT_ASSESSED gives RECOMMEND WITH CONDITIONS and is named as a sign-off condition, with its status unchanged.
- An unresolved critical claim, material counterevidence, critical scope missing from the plan, and an absent required approval each block, even when every planned instance passes.
- Complete, fresh, passing evidence gives RECOMMEND.

A small project can walk these cases through as a written checklist.

For each control you select, record: whether it applies (and why not, if not), its owner, the pass condition, how the expected result is known independently (the oracle), the tool, the evidence you will keep, what triggers a re-test, and the exception policy. Report each result for a critical instance on its own; never average them. Add project-specific controls in profiles, keep IDs stable and version every change. A control may support several layers without duplicating tests.

## Cross-cutting extensions
[Meta-assurance controls](meta-assurance.md) add controls for common assurance failures. Include them when assessing applicable critical paths.

[Practice controls](practice-controls.md) add controls for policy, configuration, testing, measurements, computation, diagnostic isolation, runtime guardrails and gate effectiveness.

[Scope and composition controls](composition-controls.md) add controls for inventory completeness, cross-unit assurance and change impact.

[Blast radius controls](blast-radius-controls.md) limit how far a fault spreads: least privilege and credential scope, and staged release with automatic rollback.

[Model usage controls](model-usage-controls.md) apply to any product that sends requests to an AI model: secrets kept out of the model's context and traces, and a token and cost envelope measured as cost per successful task on a task suite.

[Change controls](change-controls.md) check how changes reached the release branch: through a pull request, with required checks passing on the merged commit, and approved by someone other than the author.

[Third-party product controls](third-party-controls.md) apply when assessing a product someone else built: what was assessed is pinned, suppliers' documents never count as evidence, every blind spot is named and a critical one blocks, the exit export is exercised, and active tests on a supplier-hosted instance need a recorded authorization.

[User-facing obligation controls](user-facing-controls.md) apply where a law or a mandatory standard requires something of the product's interface, such as accessibility conformance; they are checked on the running product, and design guidance is not among them.

[Regulated and human-decision controls](regulated-controls.md) add controls for applicability, meaningful human oversight and regulated evidence/approval.

[Agent controls](agent-controls.md) add controls for systems in which an AI model chooses tools or actions: action tiers, runtime gates, go-live evidence, containment, supply chain, memory, messages, approvals, monitoring and incident response. Each applies only where its capability exists. The [OWASP coverage appendix](agent-controls-owasp.md) maps them, item by item, to named versions of OWASP's agentic sources.

**Related agent controls.** Some core controls and agent controls look alike; each pair checks a different thing.

| Topic | Core control | Agent control | Difference |
|---|---|---|---|
| Agent evaluation | L4-AGT-09 | L4-ADV-16, L4-TRJ-17, L4-STR-18 | L4-AGT-09 covers task success and grounding; the agent controls cover adversarial cases, path rules and reporting by group |
| Retrieval | L4-RET-12 | L4-MEM-19 | L4-RET-12: does retrieval work? L4-MEM-19: is what is stored and retrieved authorised and trustworthy? |
| Monitoring and records | L5-OBS-05 | L6-AUD-09, L6-ENV-12 | L5-OBS-05 makes telemetry and alerts work; the agent controls add a tamper-resistant action record and agent-specific monitors |
| Stopping safely | L5-RES-01 | L5-KIL-14 | L5-RES-01 keeps a safety state across faults and restarts; L5-KIL-14 stops the agent itself |
| Undoing actions | L5-REC-04 | L5-KIL-14 | L5-REC-04 tests recovery, including reversing or compensating automated actions; L5-KIL-14 covers in-flight work when an agent is stopped |
| Incidents | L6-ISS-03, L6-DRIFT-02 | L6-INC-13 | The core controls learn from escaped defects and detect change; L6-INC-13 is the response when an agent causes harm |
| Load and spread of faults | L5-REL-02 | L5-CAS-13 | L5-REL-02 covers the service's load and retries; L5-CAS-13 covers faults spreading between agents and tools |
| Supply chain | L1-SEC-03, L1-BLD-02 | L1-SUP-07 | The core controls cover the product's own build and dependencies; L1-SUP-07 covers everything the agent loads |
| Human oversight | L3-HUM-06 | L3-TRU-07 | L3-HUM-06 covers meaningful oversight in general; L3-TRU-07 covers the approval of a single T2 action |

Use the [control-to-protocol map](../playbook/control-map.md) and [decision policy](../methodology/decision-policy.md) for applicability, criticality and assessment status.
