# Decision policy: risk, control status and evidence

Draft proposed common policy, 30 November 2026. Until an adopter approves this policy, it is not an implemented release gate. This document resolves ambiguities between applicability, assessment status, risk acceptance and release. A profile can impose stricter rules; it cannot waive applicable law. The [glossary](../GLOSSARY.md) lists every term defined here.

## 1. Three separate decisions
- **Applicability:** REQUIRED, OPTIONAL, NOT_APPLICABLE or UNRESOLVED. Record scope, risk, rationale and accountable owner. NOT_APPLICABLE needs a documented justification. UNRESOLVED applicability of a critical instance blocks the affected claim.
- **Assessment status:** what the evidence supports about one control instance. An instance is a control ID applied to one assurance unit, interface or workflow, one candidate (the exact version under assessment) and one environment.
- **Release decision:** the accountable recommendation or approval for an exact release scope: BLOCK, RECOMMEND WITH CONDITIONS, RECOMMEND or APPROVAL (§3). A risk exception is a decision, not a PASS and not evidence.

BLOCKED is an assessment status: the check could not be completed. BLOCK is a release decision: the release must not go ahead.

Control definitions are stable; instances are specific. One control may need many instances across interfaces, supported environments or jurisdictions. List every planned instance (the REQUIRED ones and the OPTIONAL ones you select) before running checks, and do not change the list after results are known.

| Status | Meaning |
|---|---|
| PASS | Adequate valid evidence satisfies approved acceptance criteria and scope; no unresolved counterevidence defeats the claim |
| FAIL | Valid evidence demonstrates a violated acceptance criterion |
| PARTIAL | Some valid evidence exists, but required scenarios, scope or confidence are incomplete |
| BLOCKED | The assessment cannot be completed because a prerequisite, authorization, oracle, access or environment is missing |
| NOT_ASSESSED | No assessment performed |
| EXPIRED | Previously valid evidence no longer applies or is out of date |
| NOT_APPLICABLE | Reviewed and justified as out of scope; not counted as passed |

**Evidence classes.** Every result records how its evidence was obtained: STATIC (from reading source, configuration or documents; a property that holds by construction is STATIC, with its proof of reachability), ISOLATED (executed alone, such as a unit test or fixture), INTEGRATED (real components executed together), DEPLOYED (observed in the installed or deployed product) or EXTERNAL (independent validation from outside the team, such as a qualified expert). A class describes the kind of evidence, not a quality score.

**Minimum evidence class.** A claim about the installed or deployed product needs DEPLOYED evidence to PASS. A claim about integrated behaviour needs at least INTEGRATED evidence (INTEGRATED or DEPLOYED). STATIC evidence alone cannot make either claim PASS.

These assessment statuses and evidence classes are the only ones the framework uses; other documents refer here. Inconclusive is a plain-language description of PARTIAL or BLOCKED, depending on cause, not an additional status. A failed product execution may be valid evidence of FAIL; an invalid test run is not automatically a product failure. If evidence conflicts, keep both, investigate and do not assign PASS until the conflict is resolved. Never substitute a tool exit code for evidence that the claim holds.

## 2. Risk tiers (proposed tailoring, not legal classification)
Identify affected users and assets, harm severity, likelihood and exposure, detectability, reversibility, scale, dependencies and uncertainty. Record the rationale; no universal numeric risk score is required. The highest credible harm and the relevant regulatory obligations drive depth.

**Who assigns the tier.** The accountable owner assigns one risk tier per product, from the highest credible harm, and records why. A unit may be assessed at a lower tier only with a recorded justification.

| Tier | Illustrative use | Minimum assurance approach (summary) |
|---|---|---|
| R1 low | Reversible internal convenience, no sensitive data or material decision | Concise scope, owner, critical invariants, cheap deterministic checks, review of the actual artifact where relevant |
| R2 moderate | Customer-facing or operational workflow with recoverable harm | Explicit scope of units, contracts and workflows; independent acceptance; realistic integration; security and recovery |
| R3 high | Material financial, privacy, security, clinical or business decision | Independent domain and security review, approved register of risks and obligations, verified exact integrated candidate, failure and outcome evidence, monitoring and rollback, accountable sign-off |
| R4 severe | Serious safety harm, irreversible or material systemic impact, or mandatory stringent controls | Formal risk and quality management where applicable, independent qualified validation, rigorous safety and security evidence, controlled deployment, demonstrated recovery and oversight, external approval if legally required |

The [baseline table](baselines.md) governs which controls are planned at each tier; the last column of this table only summarises it. A small application can be R4; a large monorepo is not automatically R4. These tiers do not determine AI Act classification, medical device class or banking supervisory scope; assess those separately with qualified owners.

Risk tiers (R1 to R4) size the assurance of a whole product. Action tiers (T0 to T3) are a different scale: they classify each capability an AI agent could use, under the [agent controls](../controls/agent-controls.md#action-tiers).

**Critical.** A control instance is critical when a wrong result for the claim it protects could cause any of: loss of money, harm to safety, a privacy or security breach, breaking a legal obligation, an irreversible action, or corrupted data that others rely on. The list is the test, whatever the product's tier; a profile may add categories but not remove these. Record whether each planned instance is critical before it is executed. A critical path is a path whose failure could cause such harm.

**Critical instances are always planned.** A control instance whose result would be critical must be planned at any risk tier, even where the baseline marks its control OPTIONAL.

**Baseline.** The [baseline by risk tier](baselines.md) lists which controls an assessment must plan at each tier (REQUIRED, unless justified NOT_APPLICABLE) and which are OPTIONAL. The baseline decides what is planned; criticality decides what blocks release. A REQUIRED control is not automatically a blocker, and a planned OPTIONAL control that is critical blocks like any other.

**Default.** Each control in the catalogue has a Default, and this is its only definition; other documents point here.
- **C** (presumed critical): treat every instance as critical unless the owner records why this one is not, using the list above.
- **D** (decide per instance): decide for each instance, using the list above.

Before you run a check, record two things: whether the control is REQUIRED or OPTIONAL at your tier, and whether this instance is critical. Legal, contractual and safety obligations, and critical instances, cannot be waived by changing a label.

## 3. Release rules
- **BLOCK:** any planned critical instance whose status is FAIL, PARTIAL, BLOCKED, NOT_ASSESSED or EXPIRED, whether its control is REQUIRED or OPTIONAL in the baseline (at R1 and R2, PARTIAL and NOT_ASSESSED follow the sign-off rule below instead); any unresolved critical claim, material counterevidence or missing critical scope; or a required legal, clinical or security approval that is absent. No weighted average offsets a blocker.
- **Sign-off conditions at R1 and R2:** at these tiers, a planned critical instance that is PARTIAL or NOT_ASSESSED, and on which no check FAILed, was BLOCKED or EXPIRED, does not block on its own. It becomes a condition of RECOMMEND WITH CONDITIONS, listed by name: before APPROVAL the accountable owner signs it off with evidence, or records that they accept the gap, with a reason and an expiry. The instance keeps its status; nothing is reported as PASS. FAIL, BLOCKED and EXPIRED on a critical instance, unresolved critical claims, material counterevidence, missing critical scope and absent required approvals still BLOCK at every tier. At R3 and R4 the BLOCK rule applies as written. The **strict rule** is that BLOCK rule applied at R1 and R2 too: the operator who runs the gate, or a profile, may choose it, and records the choice with the assessment plan.
- **RECOMMEND WITH CONDITIONS:** only non-blocking gaps, each with authorized, bounded conditions: owner, residual risk, compensating controls, scope, expiry, monitoring and follow-up. The underlying result keeps its status (FAIL, PARTIAL or any other); do not report the product as fully conformant.
- **RECOMMEND:** every planned critical instance PASS with fresh evidence, whether REQUIRED or OPTIONAL in the baseline, and critical claims supported; remaining residual risks explicitly evaluated.
- **APPROVAL:** a separate accountable human decision under the organization's governance. A framework or AI recommendation is not permission to deploy. External regulatory approval, where required, is separate.

**Findings and severity.** A finding blocks release when it leaves a critical instance at any status other than PASS (or justified NOT_APPLICABLE); that follows from the BLOCK rule above. A finding's severity does not decide blocking; it only sets the order in which fixes are made:
- **P0 urgent:** fix before anything else.
- **P1 high**, **P2 medium**, **P3 low:** fix in that order.

Set severity from impact, probability, blast radius and detectability. Record confidence (how certain the evidence is) separately from severity.

No critical waiver: a sign-off condition at R1 or R2 is not a waiver, because it covers only missing evidence, never a FAIL, and the owner's acceptance is recorded with an expiry. If remediation is impossible, narrow the release scope or change the intended use through an independently reviewed, prospectively approved impact assessment, then re-evaluate the affected claims and obligations. Do not relabel after a failed test to force release. An emergency operational decision outside this assurance process is not framework approval and must follow the applicable incident and governance policy.

**Adopting on a live product.** When the framework is adopted for a product already in use, releases continue under the organisation's existing governance and are labelled "not yet assessed under the framework"; no framework assurance claim or recommendation is made for them. An adoption assessment covers the tier's REQUIRED controls and every control instance planned because it is critical; it runs within a period the accountable owner sets and records. A confirmed finding that leaves a critical instance at a status that blocks under the release rules (FAIL, BLOCKED or EXPIRED at any tier; any status other than PASS or justified NOT_APPLICABLE at R3 and R4, or under the strict rule) blocks the next release from the moment it is confirmed, without waiting for the adoption assessment to finish. If the period ends before the adoption assessment is complete, releases need the accountable owner's recorded decision to extend it; the label alone no longer covers them. This is a transition, not a waiver: nothing is reported as assessed or passed until it has been.

## 4. Reporting denominators
Publish counts for every status, per risk tier, layer and unit. Report the REQUIRED subset and the critical subset separately.

| Name | What is counted |
|---|---|
| N | Every planned instance record, including NOT_APPLICABLE and UNRESOLVED ones |
| A (applicable) | REQUIRED instances plus the OPTIONAL ones selected at planning; leave out justified NOT_APPLICABLE and report UNRESOLVED separately |
| E (with evidence) | PASS + FAIL + PARTIAL |
| D (decisive) | PASS + FAIL |

Report four ratios: evidence coverage E/A, decisive coverage D/A, pass fraction PASS/D and demonstrated pass coverage PASS/A. If a denominator is zero, write N/A, not 100%. Reconcile N with the counts and show the OPTIONAL instances that were not selected. PARTIAL, BLOCKED, NOT_ASSESSED and EXPIRED stay visible. Never call any of these ratios a readiness score. Sampling and inaccessible scope limit the conclusions, and the report says so.

## 5. Authority and evidence
Implementer, independent challenger, validator (domain, clinical or model), owner for security, privacy or compliance, and release authority are distinct functions. In small teams combine them only where authorized, document the independence gaps and avoid self-approval. A different LLM is not automatically independent. Preserve signed or controlled approvals where required, and immutable evidence references with version, time, retention and access. Never expose customer or patient records in shared reports.
