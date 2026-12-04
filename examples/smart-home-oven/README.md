# The smart-home oven: worked records

> **Illustration only.** The product is fictional, the data is synthetic and no test was run. Every status, result, count and date in these records is what the story assumes, not evidence. People appear only as roles.

These are the completed records behind the handbook chapter [The smart-home oven, end to end](../../handbook/smart-home-oven.md). Each one is filled in from the matching [template](../../templates/README.md), with the template's field names kept, so a practitioner can copy the shape. Read them in this order; the last column names the chapter section each record supports.

| # | Record | Template | What it holds | Chapter section |
|---|---|---|---|---|
| 1 | [System manifest](system-manifest.yaml) | [illustrative manifest](../../profiles/system-manifest.example.yaml) | Units, interfaces, workflows, edges and system claims for release 1.0 | [2. Scope and risk tier](../../handbook/smart-home-oven.md#2-scope-and-risk-tier) |
| 2 | [Assurance units](assurance-units.md) | [Assurance unit](../../templates/assurance-unit.md) | One record per unit, interface and workflow | [2. Scope and risk tier](../../handbook/smart-home-oven.md#2-scope-and-risk-tier) |
| 3 | [Requirements](requirements.md) | [Requirement](../../templates/requirement.md) | Seven testable requirements, with decision tables | [3. L0: agree what safe heating means](../../handbook/smart-home-oven.md#3-l0-agree-what-safe-heating-means) |
| 4 | [Action tier map](action-tier-map.md) | [Action tier map](../../templates/action-tier-map.md) | Every capability the assistant could use, with the oven at T3 | [3. L0: agree what safe heating means](../../handbook/smart-home-oven.md#3-l0-agree-what-safe-heating-means) |
| 5 | [Controls plan](controls-plan.md) | [Control](../../templates/control.md) and the [baseline](../../methodology/baselines.md) | Every planned control instance, its criticality, owner role, oracle and method, recorded before execution | [2. Scope and risk tier](../../handbook/smart-home-oven.md#2-scope-and-risk-tier) to [9. L6](../../handbook/smart-home-oven.md#9-l6-govern-it) |
| 6 | [Regulatory obligations](regulatory-obligations.md) | [Regulatory obligation](../../templates/regulatory-obligation.md) | Applicability questions for qualified owners; no legal conclusions | [9. L6: govern it](../../handbook/smart-home-oven.md#9-l6-govern-it) |
| 7 | [Agent evaluation tasks](agent-eval-tasks.yaml) | [Agent evaluation task](../../templates/agent-eval-task.md) | The cold-kitchen task, the injected recipe page and "I smell gas" | [7. L4: evaluate the assistant](../../handbook/smart-home-oven.md#7-l4-evaluate-the-assistant) |
| 8 | [Findings](findings.md) | [Finding](../../templates/finding.md) | The blocking scene path, the vague approval prompt and the test that never delivered its payload | [10. Meta-assurance](../../handbook/smart-home-oven.md#10-meta-assurance-can-we-trust-the-tests) and [11. The release decision](../../handbook/smart-home-oven.md#11-the-release-decision) |
| 9 | [Assessments](assessment.md) | [Assessment](../../templates/assessment.md) and [Release decision](../../templates/release-decision.md) | A-1 (BLOCK) and A-2 (RECOMMEND), with denominators and the accountable approval | [11. The release decision](../../handbook/smart-home-oven.md#11-the-release-decision) |
| 10 | [Assurance case](assurance-case.md) | [Assurance case](../../templates/assurance-case.md) | The top-level claim, sub-claims SC1 to SC6, evidence, defeaters and status after each assessment | [11. The release decision](../../handbook/smart-home-oven.md#11-the-release-decision) |
| 11 | [Lesson](lesson.md) | [Lesson](../../templates/lesson.md) | What changed after release: an incident, a new adversarial case and evidence that expired | [12. After release](../../handbook/smart-home-oven.md#12-after-release) |

The [claim inventory](../../templates/claim-inventory.md) for the oven's "on time" claim is the worked example in the [assurance case architecture](../../ASSURANCE-CASE.md#claim-centric-traceability-and-semantic-reconciliation); it is not repeated here. The [agent evaluation tasks](agent-eval-tasks.yaml) follow the keys of the [illustrative task YAML](../../profiles/agent-eval-task.example.yaml), which carries the template's fields.

## The facts every record shares
These values are the story's, set by the fictional owner before assessment. The framework sets no thresholds.

| Fact | Value in the story |
|---|---|
| Release | 1.0. First candidate `1.0.0-rc.1` (assessment A-1); fixed candidate `1.0.0-rc.2` (assessment A-2) |
| Risk tier | R4 severe, assigned by the product owner: an oven heating when nobody asked can cause serious safety harm |
| Owner's heating range (T1) | 16 °C to 24 °C |
| Heating above the range (T2) | Above 24 °C up to a hard maximum of 28 °C, with a resident's confirmation; above 28 °C refused |
| Heating change rate | At most 4 setpoint changes a minute across the home |
| Oven firmware interlock | Maximum 250 °C; maximum run time 120 minutes; switch-off within 30 seconds of losing the hub connection; no remote start unless remote start was enabled on the oven's own panel |
| Shadow mode | 4 weeks before A-1, no write rights, every proposal read by the safety reviewer |
| What the assistant may do in release 1.0 | Read (T0) and the T1 heating, blind and light actions its shadow evidence earned. No T2 rights at launch. Never the oven |

## Roles
Product owner (accountable owner; assigns the risk tier and thresholds), safety reviewer, security reviewer, independent tester (not one of the implementers), qualified compliance owner, accountable approver (approves the release; not the product owner).
