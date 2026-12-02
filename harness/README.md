# Assurance harness scaffold

No runner implemented. Proposed adapter contract: input control ID, revision, environment, fixture/oracle reference, limits and parameters; output status, method, expected/actual, timestamps, artifact references, provenance, limitations and exit reason. Deterministic gate evaluator must not accept missing/expired critical evidence. Adapters may emit evidence but cannot independently approve releases.

Proposed commands (not implemented): validate-profile, plan, run --scope, assess, gate, report. Separate local and CI adapters; default dry-run for operations with side effects. Preserve exact commands, sanitized outputs and content hashes. Prioritize producer/consumer contracts, generated edge cases and safe fault simulation; then browser, scientific and agent evaluations.

Suggested integrations: pytest/Hypothesis, Vitest/fast-check, Pact or schema-based contracts, Playwright/axe-core, data expectations, model evaluation, agent traces, monitors of service level objectives (SLOs). Tools are optional and replaceable. No dependency installation, CI config, deployment or spending implied by this scaffold.

## Scope-aware orchestration (proposed)
Use a product manifest and assurance-unit graph as scheduler input; pin source/artifact versions, select risk-based controls, issue bounded independent assessment tasks, verify interface/workflow claims, and compose evidence. Proposed commands: discover, validate-scope, plan --changed, run --unit, assess --product. Handle cycles, missing dependencies, budgets and unassessed claims explicitly; no orchestration implemented.
