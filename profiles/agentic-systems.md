# Candidate profile — agentic tool-using systems

Proposed, not adopted or executed. Applicable to desktop and cloud assistants, retrieval-augmented generation (RAG), agents connected through the Model Context Protocol (MCP) and other tool-using agents, regardless of provider. Domain-specific rules need owner approval.

Where an AI model chooses tools or actions, apply the [agent controls](../controls/agent-controls.md): give every capability an action tier (T0–T3) in an [action tier map](../templates/action-tier-map.md), put the five runtime gates in place, record the session composition (L1-COM-08) and the operating envelope (L6-ENV-12), and plan them by the product's risk tier in the [baseline](../methodology/baselines.md). Record L5-ACT-09 as NOT_APPLICABLE there.

| Layer | Required focus |
|---|---|
| L0 | Shared tool vocabulary; units, identities, permission scope, unsupported inputs; valid alternatives and rules for clarification, no tool call and abstention; terminal state and evidence semantics; the action tier map (L0-TIER-08) |
| L1 | Harness orchestration, provider adapters, tool schema, streaming and replay, authentication, state isolation, data-flow and build dependency architecture; least-agency exposure (gate 1), session composition and the agent's supply chain |
| L2 | Deterministic intent policy (gate 2), defence-in-depth ablation, message integrity and output handling; real producer and consumer contracts; malformed tool results; event order, early end of stream and content filtering; identity, numeric invariants, races and cache; deterministic provider simulations |
| L3 | Trustworthy approvals of T2 actions; real app, browser or voice journeys, user task success, progressive response, error/refusal comprehension, exported documents and cross-format facts |
| L4 | Independent tool and answer oracles, required evidence and context exposure, large-data reduction, retrieval readiness, groundedness, repeatability, no-call/clarification, calibration and evaluator tests |
| L5 | Agent identity and in-system guard (gate 4), target-side interlock (gate 5), code execution containment, cascade limits and kill switch; target build integration, deployed smoke, readiness, provider quota and failures, latency, replay, bounded resources, privacy and recovery |
| L6 | Audit trail, shadow mode, agent registry, operating envelope and incident response; exact behaviour provenance, quality-based release gates, change-triggered tests, parity of local and hosted evidence, monitoring, incident response and independently verified remediation |

Use the core controls and the [meta-assurance controls](../controls/meta-assurance.md) alongside the agent controls; the [OWASP coverage appendix](../controls/agent-controls-owasp.md) maps them to named versions of OWASP's agentic sources, which is not a compliance claim. Set thresholds by task criticality, not a universal model score. Separate deterministic fixtures, actual model repeated runs, real integration, deployed smoke and human acceptance. For real model runs record provider/model/config and outcome by task/format; report pass@1 (success on one try), pass@k (at least one success in k tries), pass^k (success on all k tries) and uncertainty when appropriate. Monitor false reassurance, false refusal and unsupported actions separately.

Local-first cost policy: replay archived evidence and run protocol, oracle and data fixtures before paid model calls. Test the actual candidate; expensive local checks can substitute for hosted runs only with equivalent verified evidence. No customer data, secrets, live stress or paid execution without permission. A deployment smoke tests the deployed path, not all semantic outcomes.

Start with synthetic known-good and known-bad tasks, then independently evaluate authorized candidate behavior.

## Detailed protocol
Apply the [Agent QA Protocol](../methodology/agent-qa.md) across L0–L6 and meta-assurance. Use the [task template](../templates/agent-eval-task.md), [illustrative YAML](agent-eval-task.example.yaml), independent outcome/trajectory/state oracles, and risk-based repeated-run and release criteria. The protocol also covers coding and assurance agents when applicable.
