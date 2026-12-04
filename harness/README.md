# Assurance harness scaffold

**In short:** the planned interface for tools that run assessments and hand their evidence to a release gate.

> [!NOTE]
> No runner is implemented. Everything below is a proposed design.

## Adapter contract (proposed)
- **Input:** control ID, revision, environment, fixture or oracle reference, limits and parameters.
- **Output:** status, method, expected and actual results, timestamps, artifact references, provenance, limitations and exit reason.
- **Rules:** the deterministic gate evaluator must not accept missing or expired critical evidence. Adapters may emit evidence but cannot approve a release on their own.

## Commands (proposed, not implemented)
`validate-profile`, `plan`, `run --scope`, `assess`, `gate` and `report`.

- Keep local and CI adapters separate; default to a dry run for any operation with side effects.
- Preserve exact commands, sanitized outputs and content hashes.
- Prioritize producer and consumer contracts, generated edge cases and safe fault simulation; then browser, scientific and agent evaluations.

## Suggested integrations
pytest and Hypothesis, Vitest and fast-check, Pact or schema-based contracts, Playwright and axe-core, data expectations, model evaluation, agent traces and monitors of service level objectives (SLOs). Tools are optional and replaceable. This scaffold implies no dependency installation, CI configuration, deployment or spending.

## Scope-aware orchestration (proposed)
- Use a product manifest and assurance-unit graph as the scheduler's input.
- Pin source and artifact versions, select risk-based controls, issue bounded independent assessment tasks, verify interface and workflow claims, and compose the evidence.
- Proposed commands: `discover`, `validate-scope`, `plan --changed`, `run --unit` and `assess --product`.
- Handle cycles, missing dependencies, budgets and unassessed claims explicitly. No orchestration is implemented.
