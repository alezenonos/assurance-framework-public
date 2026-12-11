# Assessment and release methodology

**In short:** how an assessment is planned, run, recorded and turned into a release decision.

The [decision policy](decision-policy.md) defines how to decide whether each control applies, how to record and count results, and how the release decision is made. The [baseline by risk tier](baselines.md) says which controls to plan. Terms are listed in the [glossary](../GLOSSARY.md).

## Workflow
An assessment follows the eight steps of the [adoption guide](adoption.md#the-eight-steps): Authorize, Discover, Plan, Verify, Integrate, Challenge, Decide and Learn. That list is the only one; the notes below add detail to some steps.
- **Discover:** freeze the assessment scope: repositories, commits, dependency contracts, data and model versions, deployment, intended use and changed paths. Together these exact versions are the release's version set.
- **Plan:** the accountable owner chooses the risk tier; look up the baseline for it; derive the applicable control instances, including adjacent and downstream paths, and record which are critical. Select independent oracles and the evidence class each claim needs, and write an [evidence plan](evidence-sufficiency.md) with stopping rules for each critical instance. For the controls that catch subtle bugs and misread requirements, [test effectiveness and requirement fidelity](test-effectiveness.md) says what each tier must show. Document approvals and resource limits.
- **Verify:** review specifications and architecture. Run deterministic checks first, then user journeys, domain and model benchmarks and fault tests according to risk. Use synthetic data unless approved; do not run destructive or paid tests without explicit permission. Record each result with method, version set, inputs, expected and actual results, commands and artifacts, environment, independent reviewer, limitations, date and evidence class (STATIC, ISOLATED, INTEGRATED, DEPLOYED or EXTERNAL).
- **Decide:** apply the decision policy's [release rules](decision-policy.md#3-release-rules). Every planned critical instance must PASS with adequate fresh evidence; FAIL, PARTIAL, BLOCKED, NOT_ASSESSED or EXPIRED on any planned critical instance, whether its control is REQUIRED or OPTIONAL, means BLOCK; at R1 and R2, a critical instance that is only PARTIAL or NOT_ASSESSED is instead a named condition the accountable owner signs off or accepts before approval. Non-critical exceptions need an accountable owner, rationale, compensating controls, expiry and review. Critical blockers cannot be waived within this assurance decision; independently approved scope changes need reassessment.
- **Learn:** file reproducible findings in the owning repository with their severity (P0 to P3, defined in the decision policy), cross-link related producer and consumer defects, remove duplicates, verify remediation and add a regression test. Never close a finding because a pull request exists or CI is green. Monitor, reassess, and review escaped defects to update controls and benchmarks.

## Status and reporting
Use the statuses defined in the decision policy: PASS, FAIL, PARTIAL, BLOCKED, NOT_ASSESSED, NOT_APPLICABLE (with justification) and EXPIRED. Record the evidence class separately from the status. Report unknown and partial results as their own counts, and report counts with their denominators (decision policy §4), not only percentages. Never approve a release from a total or an average.

## Risk-based triggers
- Every relevant pull request: L0 change review, L1 static and build checks, L2 cheap tests.
- Critical UI or API change: L2 consumer contracts, L3 journeys and cross-channel assertions.
- Source or data update: L4 data and semantic version gates, L2 integration, L6 alerts.
- Model release: L4 locked independent evaluation and consumer compatibility, L5 rollout and rollback, L6 evidence.
- Agent or tool change: L2 deterministic tool contracts, L3 journeys, L4 repeated evaluation and safety, and the [agent controls](../controls/agent-controls.md) the change touches.
- Infrastructure or configuration change: L5 fault, recovery, security and capacity, L6 decision.
- Periodic: L3 exploratory and human testing, L4 external validation and drift, L5 recovery and monitoring, L6 independent review.

## Independence
Implementation agents cannot approve their own material changes. Use an independent specification, holdout data, reference code and reviewer. If independence is unavailable, record the residual risk and block if the policy requires it. A test oracle must say why its answer is correct. Synthetic fixtures verify behaviour, not real-world prevalence. Avoid post-hoc criteria and benchmark overfitting.

## Resource policy
Prefer local deterministic runs, cache reusable artifacts, use change-based lightweight CI and scheduled low-cost monitoring. Broader suites may run locally in a controlled environment, but the release gate must verify that their evidence corresponds to the candidate. No implicit deployment, spending, retraining or production stress.

## Methods
- [Meta-assurance](meta-assurance.md): check material claims and the mechanisms that verify them, including negative controls and evidence invalidation.
- [Review and QA checks by defect family](review-and-qa-checks.md): the question a reviewer asks and the check that catches each recurring defect family at unit, integration, end-to-end and release level.
- [Practice lessons](practice-lessons.md): learn from project guidance, configuration and open and closed issue history. Evidence of a documented policy is distinct from evidence of enforcement.
- [Compositional assurance](compositional-assurance.md): plan local assessments, cross-unit contracts and independent system-level verification. No local pass implies that the whole product passes.
- [Agent QA Protocol](agent-qa.md): how to test a system in which an AI model chooses tools or actions; the [agent controls](../controls/agent-controls.md) set its pass conditions.
- [Control lifecycle and research intake](control-lifecycle.md): how controls are versioned, deprecated and changed from new research and new editions of standards, with evidence grades and a monthly horizon scan that only proposes.
- [Assurance case](../ASSURANCE-CASE.md): the claim–argument–evidence structure for product conclusions, including counterevidence (defeaters) and explicit limitations.

## Adoption and specialization
Use the [adoption guide](adoption.md), [baseline by risk tier](baselines.md), [technical playbook](../playbook/README.md) and [control map](../playbook/control-map.md). The [decision policy](decision-policy.md) is the proposed common interpretation of statuses, risks and gates.
