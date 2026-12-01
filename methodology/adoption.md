# Adoption guide: from paper to a real assessment
Use the handbook for orientation, the technical playbook for methods and the control catalogue for objectives. The assurance framework does not replace implementation workflow. Until automation exists, perform this with templates and existing approved tools.

| Step | Minimum output | Exit condition |
|---|---|---|
| 1 Authorize | Intended use, scope, access, side-effect permissions, budget, roles | Accountable owner approves consequential scope; unresolved areas recorded |
| 2 Discover | Versioned product/unit/interface/workflow graph, requirements and risk inventory | Critical paths and dependencies identified or explicitly unknown |
| 3 Plan | Applicable control instances, risk tiers, independent oracle, acceptance, required fidelity and cadence | Agree criteria before observing outcomes; mandatory obligations mapped if applicable |
| 4 Verify | Actual per-instance records, exact revision/environment, negative and positive checks | Every planned check has a canonical status, no implicit pass |
| 5 Integrate | Cross-unit contracts and real product journeys | System claims considered, not just local passes |
| 6 Challenge | Independent findings/evidence review, missing coverage, evaluator validity | Contradictions and limitations retained |
| 7 Decide | Assurance case, blockers, residual risk, accountable decision and monitoring | Follow decision policy; no critical failure or missing mandatory evidence waived |
| 8 Learn | Regression, owner, due date, evidence validity and next trigger | Independent remediation verification and maintained records |

Minimum viable assurance (low-risk): one scope/requirements record, the R1 controls from the [baseline by risk tier](baselines.md), pinned evidence and decision. Expand only where risk warrants. High-risk or regulated: use qualified independent reviewers, obligation/hazard register, controlled artifact/data versions, verified integrations, appropriate human/domain validation, recovery and formal governance. An unavailable runtime or missing source is a limitation, not an excuse to claim completion.

**A product that is already live.** Do not stop releasing while you adopt. Label releases "not yet assessed under the framework". The accountable owner sets and records a period for an adoption baseline assessment covering the tier's REQUIRED controls and every OPTIONAL control planned for a critical path. A confirmed critical finding blocks the next release at once; when the period ends unfinished, releases need the owner's recorded decision to extend it ([decision policy](decision-policy.md#3-release-rules)). Until that baseline is complete, make no framework assurance claim.

Start with [the worked walkthrough](../handbook/first-assessment.md). Before an assessment, confirm repository access, version vector, domain definitions, platform, test permissions, product owners, budget and acceptance criteria. No assurance harness or assessment execution is implied.
