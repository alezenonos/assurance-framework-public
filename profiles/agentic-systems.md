# Candidate profile — agentic tool-using systems

Proposed, not adopted or executed. Applicable to desktop/cloud assistants, RAG, MCP and tool-using agents, regardless of provider. Domain-specific rules need owner approval.

| Layer | Required focus |
|---|---|
| L0 | Shared tool vocabulary; units, identities, permission scope, unsupported inputs; valid alternatives and clarification/no-call/abstention rules; terminal state and evidence semantics |
| L1 | Harness orchestration, provider adapters, tool schema, stream/replay, auth, state isolation, data-flow and build dependency architecture |
| L2 | Real producer/consumer contracts; malformed tool results; event order, early end of stream and content filtering; identity, numeric invariants, races and cache; deterministic provider simulations |
| L3 | Real app, browser or voice journeys, user task success, progressive response, error/refusal comprehension, exported documents and cross-format facts |
| L4 | Independent tool and answer oracles, required evidence and context exposure, large-data reduction, retrieval readiness, groundedness, repeatability, no-call/clarification, calibration and evaluator tests |
| L5 | Target build integration, deployed smoke, readiness, provider quota and failures, latency, replay, bounded resources, privacy and recovery |
| L6 | Exact behaviour provenance, quality-based release gates, change-triggered tests, local/hosted evidence parity, monitoring, incident response and independently verified remediation |

Use core controls and [meta-assurance additions](../controls/meta-assurance.md). Set thresholds by task criticality, not a universal model score. Separate deterministic fixtures, actual model repeated runs, real integration, deployed smoke and human acceptance. For real model runs record provider/model/config and outcome by task/format; report pass@1, pass@k, pass^k and uncertainty when appropriate. Monitor false reassurance, false refusal and unsupported actions separately.

Local-first cost policy: replay archived evidence and run protocol, oracle and data fixtures before paid model calls. Test the actual candidate; expensive local checks can substitute for hosted runs only with equivalent verified evidence. No customer data, secrets, live stress or paid execution without permission. A deployment smoke tests the deployed path, not all semantic outcomes.

Start with synthetic known-good and known-bad tasks, then independently evaluate authorized candidate behavior.

## Detailed protocol
Apply the [Agent QA Protocol](../methodology/agent-qa.md) across L0–L6 and meta-assurance. Use the [task template](../templates/agent-eval-task.md), [illustrative YAML](agent-eval-task.example.yaml), independent outcome/trajectory/state oracles, and risk-based repeated-run and release criteria. The protocol also covers coding and assurance agents when applicable.
