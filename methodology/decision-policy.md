# Decision policy: risk, control status and evidence

Draft proposed common policy, 30 November 2026. Until an adopter approves this policy, it is not an implemented release gate. This document resolves ambiguities between status, maturity, risk acceptance and release. A profile can impose stricter rules; it cannot waive applicable law.

## 1. Three separate decisions
- **Applicability:** REQUIRED / OPTIONAL / NOT_APPLICABLE / UNRESOLVED. Record scope, risk, rationale and accountable owner. NOT_APPLICABLE requires documented justification; unresolved critical applicability blocks the affected claim.
- **Assessment status:** what evidence supports about a selected control instance (control ID + assurance unit/edge/workflow + candidate + environment).
- **Release decision:** accountable recommendation/approval for an exact release scope. A risk exception is a decision, not a PASS or evidence.

Control definitions are stable; instances are specific. A single control may need many instances across interfaces, supported environments or jurisdictions. Enumerate applicable mandatory instances before running checks; avoid changing the denominator after results are known.

| Status | Meaning |
|---|---|
| PASS | Adequate valid evidence satisfies approved acceptance criteria and scope; no unresolved counterevidence defeats the claim |
| FAIL | Valid evidence demonstrates a violated acceptance criterion |
| PARTIAL | Some valid evidence exists, but required scenarios/scope or confidence are incomplete |
| BLOCKED | Required assessment cannot be completed because a prerequisite, authorization, oracle, access or environment is missing |
| NOT_ASSESSED | No assessment performed |
| EXPIRED | Previously valid evidence no longer applies or is out of date |
| NOT_APPLICABLE | Reviewed and justified as out of scope; not counted as passed |

**Evidence classes.** Every result records how its evidence was obtained: STATIC (from reading source, configuration or documents; a property that holds by construction is STATIC, with its proof of reachability), ISOLATED (executed alone, such as a unit test or fixture), INTEGRATED (real components executed together), DEPLOYED (observed in the installed or deployed product) or EXTERNAL (independent validation from outside the team, such as a qualified expert). Classes describe the kind of evidence, not a ranking. These statuses and classes are the only ones the framework uses; other documents refer here.

Inconclusive is a plain-language description of PARTIAL or BLOCKED, depending on cause, not an additional canonical status. A failed product execution may be valid evidence of FAIL; an invalid test run is not automatically a product failure. If evidence conflicts, retain both, investigate and do not assign PASS until resolved. Never substitute a tool exit code for claim sufficiency.

## 2. Risk tiers (proposed tailoring, not legal classification)
Identify affected users/assets, harm severity, likelihood/exposure, detectability, reversibility, scale, dependencies and uncertainty. Record rationale; no universal numeric risk score is required. The highest material credible harm and relevant regulatory obligations drive depth.

| Tier | Illustrative use | Minimum assurance approach |
|---|---|---|
| R1 low | Reversible internal convenience, no sensitive data or material decision | Concise scope, owner, critical invariants, cheap deterministic checks, review actual artifact where relevant |
| R2 moderate | Customer-facing or operational workflow with recoverable harm | Explicit unit/contract/workflow scope, independent acceptance, realistic integration/UX, security and recovery |
| R3 high | Material financial, privacy, security, clinical or business decision | Independent domain and security review, approved risk/obligation register, verified exact integrated candidate, failure and outcome evidence, monitoring/rollback and accountable sign-off |
| R4 critical | Serious safety harm, irreversible/material systemic impact or mandatory stringent controls | Formal applicable risk/quality management, independent qualified validation, rigorous safety/security evidence, controlled deployment, demonstrated recovery/oversight, external approval if legally required |

A small application can be R4; a large monorepo is not automatically R4. These tiers do not determine AI Act classification, medical device class or banking supervisory scope. Assess separately with qualified owners.

**Critical.** A control instance is critical when a wrong result for the claim it protects could cause any of: loss of money, harm to safety, a privacy or security breach, breaking a legal obligation, an irreversible action, or corrupted data that others rely on. The list is the test, whatever the product's tier; a profile may add categories but not remove these. Record whether each planned instance is critical before it is executed; a critical path is a path whose failure could cause such harm.

**Baseline.** The [baseline by risk tier](baselines.md) lists which controls an assessment must plan at each tier (REQUIRED, unless justified NOT_APPLICABLE) and which are OPTIONAL. The baseline decides what is planned; criticality decides what blocks release. A REQUIRED control is not automatically a blocker, and a planned OPTIONAL control that is critical blocks like any other.

Catalogue default C means instances are presumed critical when the control addresses an applicable path; the owner may record why a specific path is not critical under the list above. R means not presumed: apply the list to each instance. Record REQUIRED or OPTIONAL plus whether the selected instance blocks release, before execution. Mandatory legal, contractual, safety and critical correctness obligations cannot be waived by changing a label.

## 3. Release rules
- **BLOCK:** any planned critical instance not PASS, whether its control is REQUIRED or OPTIONAL in the baseline; any unresolved critical claim, material counterevidence, missing critical scope, or required legal/clinical/security approval absent. No weighted average offsets a blocker.
- **RECOMMEND WITH CONDITIONS:** only non-blocking gaps with authorized, bounded conditions: owner, residual risk, compensating controls, scope, expiry, monitoring and follow-up. The underlying result remains FAIL/PARTIAL/etc.; do not report the product as fully conformant.
- **RECOMMEND:** every planned critical instance PASS with fresh evidence, whether REQUIRED or OPTIONAL in the baseline, and critical claims supported; remaining residual risks explicitly evaluated.
- **APPROVAL:** separate accountable human decision under the organization's governance. Framework or AI recommendation is not a permission to deploy. External regulatory approval, where required, is separate.

No critical waiver: if remediation is impossible, narrow the release scope or change the intended use through independently reviewed, prospectively approved impact assessment; re-evaluate affected claims and obligations. Do not relabel after a failed test to force release. An emergency operational decision outside this assurance process is not framework approval and must follow applicable incident/governance policy.

**Adopting on a live product.** When the framework is adopted for a product already in use, releases continue under the organisation's existing governance and are labelled "not yet assessed under the framework"; no framework assurance claim or recommendation is made for them. An adoption baseline assessment covers the tier's REQUIRED controls and every OPTIONAL control planned for a critical path; it runs within a period the accountable owner sets and records. A critical finding blocks the next release from the moment it is confirmed, without waiting for the baseline to finish. If the period ends before the baseline is complete, releases need the accountable owner's recorded decision to extend it; the label alone no longer covers them. This is a transition, not a waiver: nothing is reported as assessed or passed until it has been.

## 4. Reporting denominators
Publish counts for every canonical status, per risk/layer/unit. Denominator A = required applicable instances plus optional applicable instances explicitly selected at plan time; exclude justified N/A, and report unresolved applicability separately. Report required/blocking subsets separately. N = all planned instance records, including N/A/unresolved; reconcile counts and show excluded optional items. E = PASS + FAIL + PARTIAL (instances with valid assessment evidence); D = PASS + FAIL (decisive results). Evidence coverage E/A; decisive coverage D/A; pass fraction over decisive D = PASS/D; overall demonstrated pass coverage = PASS/A. If a denominator is zero, report N/A, not 100%. PARTIAL, BLOCKED, NOT_ASSESSED and EXPIRED remain visible. Never call pass fraction a product readiness score. Track maturity independently (0 absent through 5 optimizing). Sampling and inaccessible scope explicitly limit conclusions.

## 5. Authority and evidence
Implementer, independent challenger, domain/clinical/model validator, security/privacy/compliance owner and release authority are distinct functions; in small teams combine only where authorized, document independence gaps and avoid self-approval. A different LLM is not automatically independent. Preserve signed/controlled approvals where required and immutable evidence references with version, time and retention/access. Never expose customer or patient records in shared reports.
