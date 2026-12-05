# L2 — Functional verification

> **Question:** Does the system meet its specifications?
>
> **References:** ISO/IEC/IEEE 29119 family, test pyramid, contract testing, property-based and model-based testing.

**In the oven example:** a resident of one home can never heat another home's oven, and 356 °F reaches the oven as 180 °C. [Read the step](../handbook/smart-home-oven.md#5-l2-test-the-functions).

- Test positive, negative, boundary, equivalence partitions, state transitions and combinations of business rules.
- Use unit, integration, consumer-driven and producer-driven contract tests. Execute actual implementation against independent fixtures; test compatible and incompatible versions, wrong entity IDs, timestamps, sparse metadata and malformed payloads.
- Generate properties and metamorphic cases (symmetry, invariance, monotonicity only where justified), differential tests against independent reference implementations and numeric precision/rounding checks.
- Test races, cancellation, stale responses, cache key isolation, idempotency, retries and failure propagation.
- Use mutation testing for selected critical modules to reveal ineffective assertions. Measure meaningful requirement/risk coverage; do not substitute line coverage for correctness.
- Every material fixed defect receives a regression case; add generalizations rather than only the original example.

## Gate
All applicable critical invariants and required contract, negative and regression tests pass. No unresolved blocker. Independent expected results and exact commands are recorded. Cheap deterministic suites run locally and in lightweight CI; broader checks run when their risk triggers apply.

## Controls
The controls of this layer, in the order of the [baseline](../methodology/baselines.md), which says when each must be planned:
- [L2-ID-01](../controls/README.md) Entity integrity
- [L2-CON-02](../controls/README.md) Consumer compatibility
- [L2-NUM-03](../controls/README.md) Numeric invariants
- [L2-STATE-04](../controls/README.md) State and concurrency
- [L2-NEG-05](../controls/README.md) Negative and generative testing
- [L2-REG-06](../controls/README.md) Regression effectiveness
- [L2-PRO-07](../controls/meta-assurance.md) Protocol and terminal-state integrity
- [L2-COV-08](../controls/practice-controls.md) Test reach and meaningful coverage
- [L2-INT-09](../controls/agent-controls.md#l2-int-09-deterministic-intent-policy) Deterministic intent policy
- [L2-MSG-10](../controls/agent-controls.md#l2-msg-10-agent-to-agent-and-mcp-message-integrity) Agent-to-agent and MCP message integrity
- [L2-DID-11](../controls/agent-controls.md#l2-did-11-defence-in-depth-ablation) Defence-in-depth ablation
- [L2-OUT-12](../controls/agent-controls.md#l2-out-12-agent-output-handling) Agent output handling
- [L2-CTX-13](../controls/model-usage-controls.md#secrets-kept-out-of-model-context-and-traces-l2-ctx-13) Secrets kept out of model context and traces
