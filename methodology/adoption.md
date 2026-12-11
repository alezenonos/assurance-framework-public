# Adoption guide: from paper to a real assessment
Use the handbook for orientation, the technical playbook for methods and the control catalogue for objectives. The assurance framework does not replace your implementation workflow. Until automation exists, perform these steps with the templates and existing approved tools. Terms are listed in the [glossary](../GLOSSARY.md).

## The eight steps
This is the framework's one list of assessment steps; other pages cite it.

| Step | Minimum output | Exit condition |
|---|---|---|
| 1 Authorize | Intended use, scope, access, permission for side effects, budget, roles | Accountable owner approves the consequential scope; unresolved areas recorded |
| 2 Discover | Versioned map of the product's units, interfaces and workflows; requirements and risk inventory | Critical paths and dependencies identified or explicitly unknown |
| 3 Plan | Risk tier (R1 to R4) chosen by the accountable owner, with the reason; the baseline for that tier; applicable control instances and which are critical; independent oracle, acceptance criteria, required evidence class and cadence; an [evidence plan](evidence-sufficiency.md) with stopping criteria for each critical instance | Criteria agreed before outcomes are observed; legal and contractual obligations mapped where they apply |
| 4 Verify | A record per instance: exact version set and environment, negative and positive checks, evidence class | Every planned check has a status from the decision policy; each instance stopped for a recorded reason; no implicit pass |
| 5 Integrate | Cross-unit contracts and real product journeys | System claims considered, not just local passes |
| 6 Challenge | Independent review of findings and evidence, missing coverage, evaluator validity; independent challenge of every critical claim | Contradictions and limitations kept |
| 7 Decide | Assurance case, blockers, residual risk, release decision in the decision policy's words, monitoring | Follows the [release rules](decision-policy.md#3-release-rules); no critical failure and no missing legal or contractual evidence waived |
| 8 Learn | Regression test, owner, due date, evidence validity and next trigger | Remediation verified independently; records maintained |

Minimum viable assurance (low risk): one record of scope and requirements, the R1 controls from the [baseline by risk tier](baselines.md), pinned evidence and a decision. Expand only where risk warrants. High-risk or regulated: use qualified independent reviewers, a register of obligations and hazards, controlled artifact and data versions, verified integrations, human and domain validation agreed with the owner, recovery and formal governance. An unavailable runtime or missing source is a limitation, not an excuse to claim completion.

**A product that is already live.** Do not stop releasing while you adopt. Label releases "not yet assessed under the framework". The accountable owner sets and records a period for an adoption assessment covering the tier's REQUIRED controls and every control instance planned because it is critical. A confirmed finding that leaves a critical instance at a status that blocks under the release rules (FAIL, BLOCKED or EXPIRED at any tier; anything but PASS or justified NOT_APPLICABLE at R3 and R4) blocks the next release at once; when the period ends unfinished, releases need the owner's recorded decision to extend it ([decision policy](decision-policy.md#3-release-rules)). Until the adoption assessment is complete, make no framework assurance claim.

Start with [the worked walkthrough](../handbook/first-assessment.md). Before an assessment, confirm repository access, the version set, domain definitions, platform, test permissions, product owners, budget and acceptance criteria. No assurance harness or assessment execution is implied.
