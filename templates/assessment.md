# Assessment <ID>
- Scope, version set (repositories, commits, data, model and configuration versions), environment:
- Intended use; risk tier R1–R4, who assigned it and why; baseline and catalogue version:
- Authorization and resource limits:
- Reviewer and independence:
- Assessment date, evidence validity:
- Evidence plan for each critical instance and critical claim, recorded before execution: population, coverage target, oracle, negative cases, sampling, minimum evidence class, escalation triggers, caps, stopping criteria and challenger ([evidence plans](../methodology/evidence-sufficiency.md)):
- Discovery patterns selected per critical instance, and the reason for each pattern omitted ([discovery patterns](../playbook/discovery.md)):
- Control results, one row per control instance:

  | Control ID | Instance (unit, interface or workflow; candidate; environment) | Applicability | Critical? (recorded before execution) | Status | Evidence class | Method and oracle | Inputs, expected, actual | Artifact | Limitations |
  |---|---|---|---|---|---|---|---|---|---|

- Reason each instance stopped (plan complete, plan run with an unresolved defeater, finding, cap reached or prerequisite missing) and every unresolved gap:
- Counts per status; denominators N, A, E and D and the four ratios ([decision policy §4](../methodology/decision-policy.md#4-reporting-denominators)); the REQUIRED and critical subsets; UNRESOLVED and unassessed instances:
- Findings, each with severity (P0–P3) and confidence; counted separately as known defects reproduced, new defects reproduced, and hypotheses not yet reproduced:
- Exceptions and expiry:
- Release decision (BLOCK, RECOMMEND WITH CONDITIONS or RECOMMEND), blockers and accountable approver; record it with the [release decision template](release-decision.md):
- Follow-up and monitoring:
