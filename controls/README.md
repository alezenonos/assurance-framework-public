# Control catalogue v0.1

Each row is a proposed control with an ID, minimum assessment and pass condition. Criticality is assigned by the adopting profile based on impact; C denotes a default blocker for critical paths, R denotes risk-dependent. Controls are not implemented or passed merely because they appear here. See [control template](../templates/control.md).

| ID | Control | Minimum verification / pass condition | Default |
|---|---|---|---|
| L0-SEM-01 | Agreed semantics | Glossary and owner-approved definitions include states, units, time, identity, source precedence | C |
| L0-REQ-02 | Testable requirements | Atomic requirements, acceptance examples, traceability, resolved consequential ambiguities | C |
| L0-DEC-03 | Decision completeness | Decision table covers conflicts, missing evidence, failures and boundaries | C |
| L0-USE-04 | Intended use | Users, outcomes, exclusions and misuse risks approved | C |
| L1-ARC-01 | Architecture | Independent critical-path review, boundaries and ADRs consistent | R |
| L1-BLD-02 | Reproducible build | Pinned dependencies, clean build, supported runtimes | R |
| L1-SEC-03 | Secure design | Threat model, dependency/secrets scans, least privilege and privacy controls verified | C |
| L1-MNT-04 | Maintainability | Critical changes reviewed for complexity, dead code, duplication, docs/tests | R |
| L2-ID-01 | Entity integrity | Wrong/missing IDs rejected before display, cache or persistence; canonical valid ID accepted | C |
| L2-CON-02 | Consumer compatibility | Actual producer responses across all states and boundary cases pass consumer; incompatible version rejected | C |
| L2-NUM-03 | Numeric invariants | Independent oracle validates ranges, units, rounding, finiteness and totals before and after serialization | C |
| L2-STATE-04 | State and concurrency | Race, stale, cancellation, retry, cache isolation and idempotency scenarios pass | C |
| L2-NEG-05 | Negative and generative testing | Critical boundary, malformed, missing, inconsistent inputs exercised | R |
| L2-REG-06 | Regression effectiveness | Material fixes have failing-before/passing-after tests; targeted mutation challenge | R |
| L3-JRN-01 | Critical journeys | Supported user journeys with independent expected outcomes pass | C |
| L3-ERR-02 | Error comprehension | Structured errors show accurate, distinct states and actions; inappropriate retries absent | C |
| L3-XCH-03 | Cross-channel facts | UI, API, report, agent retain entity, numbers, provenance, uncertainty and date | C |
| L3-UX-04 | Usability/accessibility | Human task observation, keyboard/assistive tech, supported devices, visual checks | R |
| L3-CLAIM-05 | Claim interpretation | Users distinguish facts, estimates, limits, unknowns and approvals; no misleading critical claims | C |
| L4-DAT-01 | Semantic freshness | Explicit effective date/version and compatibility validation at ingest and consumer/model boundary | C |
| L4-DAT-02 | Data consistency | Independent reconciliation, duplicates, coverage and conflicting inputs checked; quarantine on invalid data | C |
| L4-DAT-03 | Provenance & rights | Sources, permissions, versions, transformations, retention traceable | C |
| L4-GEO-04 | Evidence coverage | The evidence behind a claim covers the population, time period and, where relevant, area the claim is about; inadequate coverage yields unknown, never a confident answer | C |
| L4-DOM-05 | Domain validity | Expert-approved rules and reference cases; preserve meaning/limitations across channels | C |
| L4-ML-06 | Independent validation | Tuning/calibration isolated from locked evaluation; spatial/time/entity leakage checks; report sample counts | C |
| L4-ML-07 | Served model validity | Baseline, subgroup, bias, calibration, tail, width, eligibility/abstention and coverage pass preregistered targets | C |
| L4-ML-08 | Model release contract | Actual candidate wire responses, metadata incl. empty bins, rare numeric boundaries, no-value states validated with consumer | C |
| L4-AGT-09 | Agent evaluation | Independent tasks, allowed trajectories, arguments, grounding, abstention, repeatability and tool failures meet thresholds | C |
| L5-RES-01 | Durable safety state | Restart/fault injection proves fail-closed safety latch and authorized reset; no-observation state explicit | C |
| L5-REL-02 | Reliability & latency | Load/degradation/cold-start within agreed SLOs and budgets; bounded retries | R |
| L5-SEC-03 | Runtime security/privacy | Authorized scoped tests confirm access controls and no material exposure | C |
| L5-REC-04 | Recovery | Restore, rollback, version compatibility and recovery targets tested | C |
| L5-OBS-05 | Observability | Metrics, logs/traces, alert delivery, owner, runbook, missing telemetry detectable | R |
| L6-GATE-01 | Evidence-based release gate | Releases follow the decision policy's release rules: every planned critical instance PASS with fresh evidence, no unapproved failure or unknown. The gate applying them is itself tested once per change to it: missing, expired, failing and unassessed critical evidence each block, and complete fresh passing evidence recommends. For a small project the gate can be a written checklist walked through these cases | C |
| L6-DRIFT-02 | Monitoring and change | Source/model/service changes detected, triaged, escalated; response drills | C |
| L6-ISS-03 | Learning loop | Escaped defects traced to missing/weak controls and permanent regressions; independent fix verification | R |
| L6-RISK-04 | Governance | Ownership, exceptions, scope, legal applicability and independent review recorded | C |

## Tailoring

Adopters record applicability, risk, owner, objective pass condition, test oracle, tool, evidence format, triggers and exception policy for every selected control. Non-applicable requires rationale. For critical controls, aggregate scores never replace individual decisions. Add project-specific controls under profiles; maintain stable IDs and version changes. A control may support multiple layers without duplicating tests.

## Cross-cutting extensions
[Meta-assurance and agentic controls](meta-assurance.md) adds controls for common assurance failures. Include these when assessing applicable critical paths.

[Practice controls](practice-controls.md) adds controls for policy, configuration, testing, measurements, computation, diagnostic isolation, runtime guardrails and gate effectiveness.

[Scope and composition controls](composition-controls.md) add controls for inventory completeness, cross-unit assurance and change impact.
[Regulated and human-decision controls](regulated-controls.md) add controls for applicability, meaningful human oversight and regulated evidence/approval.

Use the [control-to-protocol map](../playbook/control-map.md) and [decision policy](../methodology/decision-policy.md) for applicability, criticality and assessment status.
