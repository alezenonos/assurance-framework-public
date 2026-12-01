# Assessment and release methodology

## Workflow
1. Freeze assessment scope: repositories, commits, dependency contracts, data/model versions, deployment, intended use and changed paths.
2. Derive applicable controls and risks, including adjacent and downstream paths. Select independent reference oracles and test coverage; document approvals and resource limits.
3. Review specifications and architecture. Execute deterministic checks; then user journeys, domain/ML benchmarks and fault tests according to risk. Use synthetic data unless approved; do not perform destructive or paid tests without explicit permission.
4. Record each result with method, revision, inputs, expected/actual, commands/artifacts, environment, independent reviewer, limitations and date. Label evidence with its class from the [decision policy](decision-policy.md): STATIC, ISOLATED, INTEGRATED, DEPLOYED or EXTERNAL.
5. Classify issues by impact, probability, blast radius, detectability and evidence certainty. P0 critical/immediate, P1 high, P2 medium, P3 low. Severity and confidence are separate.
6. Gate release: every planned critical instance must PASS with adequate fresh evidence; FAIL, PARTIAL, BLOCKED, NOT_ASSESSED or EXPIRED on any planned critical instance, REQUIRED or OPTIONAL, prevents approval. Noncritical exceptions require accountable owner, rationale, compensating controls, expiry and review. Critical blockers cannot be waived within this assurance decision. Independently approved scope changes require reassessment; see [decision policy](decision-policy.md).
7. File reproducible findings in the owning repo, cross-link related producer/consumer defects, deduplicate, verify remediation and add regression. Never close a finding because a PR exists or CI is green.
8. Monitor and reassess; review escaped defects to update controls and benchmarks.

## Status and reporting
Use the statuses defined in the [decision policy](decision-policy.md): PASS, FAIL, PARTIAL, BLOCKED, NOT_ASSESSED, NOT_APPLICABLE (with justification), EXPIRED. Separate evidence strength from status. Use the [decision policy](decision-policy.md) for instance-level applicability, evidence/decisive coverage, demonstrated pass fraction and separate release decisions; disclose unknown and partial separately. No aggregate release approval. Maturity per domain 0 absent, 1 ad hoc, 2 repeatable, 3 defined, 4 measured, 5 optimizing. Maturity is independent of conformance. Report counts and denominators, not only percentages.

## Risk-based triggers
- Every relevant PR: L0 change review, L1 static/build, L2 cheap tests.
- Critical UI/API change: L2 consumer contracts, L3 journeys and cross-channel assertions.
- Source/data update: L4 data/semantic version gates, L2 integration, L6 alerts.
- Model release: L4 locked independent evaluation and consumer compatibility, L5 rollout/rollback, L6 evidence.
- Agent or tool change: L2 deterministic tool contracts, L3 journeys, L4 repeated evaluation and safety.
- Infra/config change: L5 fault/recovery/security/capacity, L6 decision.
- Periodic: L3 exploratory/human, L4 external/drift, L5 recovery/monitoring, L6 independent review.

## Independence
Implementation agents cannot approve their own material changes. Use independent specification, holdout data, reference code and reviewer. If independence unavailable, record residual risk and block if required. Test oracle must specify why its answer is correct. Synthetic fixtures verify behaviour, not real-world prevalence. Avoid post-hoc criteria and benchmark overfitting.

## Resource policy
Prefer local deterministic runs, cache reusable artifacts, use change-based lightweight CI and scheduled low-cost monitoring. Broader suites may run locally in controlled environment, but release gate must verify their evidence corresponds to the candidate revision. No implicit deployment, spending, retraining or production stress.

## Meta-assurance
Apply [assurance of assurance](meta-assurance.md) to material claims and their verification mechanisms, including negative controls and evidence invalidation.

## Project evidence intake
Use [practice lessons](practice-lessons.md) for project guidance, configuration and learning from open and closed issue history. Evidence of a documented policy is distinct from evidence of enforcement.

## Compositional assessment
Use [assurance units and dependency graphs](compositional-assurance.md) to plan local assessments, cross-unit contracts and independent system-level verification. No local pass implies overall product conformance.

## Assurance case as central deliverable
Use the [claim–argument–evidence architecture](../ASSURANCE-CASE.md) for product conclusions, including defeaters and explicit limitations.
## Adoption and specialization
Use the [adoption guide](adoption.md), [baseline by risk tier](baselines.md), [technical playbook](../playbook/README.md) and [control map](../playbook/control-map.md). The [decision policy](decision-policy.md) is the proposed common interpretation of statuses, risks and gates.
