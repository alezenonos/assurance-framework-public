# Templates

**In short:** blank records for every step of an assessment. The [oven worked records](../examples/smart-home-oven/README.md) show each one filled in.

> [!IMPORTANT]
> A blank field is never a pass. Structured schemas and automated validation are future work.

Markdown scaffolds for the records an assessment produces. Terms are in the [glossary](../GLOSSARY.md).

| Template | Use it for |
|---|---|
| [Requirement](requirement.md) | One testable requirement, with its decision table and acceptance scenarios |
| [Control](control.md) | A new or project-specific control, in the Proves / Test / Fails if format |
| [Assurance unit](assurance-unit.md) | A unit of a larger or modular product |
| [Action tier map](action-tier-map.md) | The tier of every capability an AI agent could use (L0-TIER-08) |
| [Agent evaluation task](agent-eval-task.md) | One agent task, with its oracle, variants and trials; see the [illustrative YAML](../profiles/agent-eval-task.example.yaml) |
| [Assessment](assessment.md) | The results of one assessment, one row per control instance |
| [Finding](finding.md) | One reproducible finding, with its severity (P0–P3) |
| [Assurance case](assurance-case.md) | Scoped product claims with their evidence and counterevidence |
| [Claim inventory](claim-inventory.md) | Every claim the product makes: its meaning, sources, coverage, vintage, prohibited inferences and trace |
| [Release decision](release-decision.md) | The release decision in the decision policy's words, and the accountable approval |
| [Regulatory obligation](regulatory-obligation.md) | One obligation and whether it applies |
| [Research change proposal](research-change-proposal.md) | A change to the controls from new research or a new edition of a standard |
| [Lesson](lesson.md) | A practice or historical defect family learned from a source |
