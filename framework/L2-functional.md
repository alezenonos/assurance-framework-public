# L2 — Functional verification

**Question:** Does the system meet specifications? **References:** ISO/IEC/IEEE 29119 family, test pyramid, contract testing, property-based and model-based testing.

- Test positive, negative, boundary, equivalence partitions, state transitions and combinations of business rules.
- Use unit, integration, consumer-driven and producer-driven contract tests. Execute actual implementation against independent fixtures; test compatible and incompatible versions, wrong entity IDs, timestamps, sparse metadata and malformed payloads.
- Generate properties and metamorphic cases (symmetry, invariance, monotonicity only where justified), differential tests against independent reference implementations and numeric precision/rounding checks.
- Test races, cancellation, stale responses, cache key isolation, idempotency, retries and failure propagation.
- Use mutation testing for selected critical modules to reveal ineffective assertions. Measure meaningful requirement/risk coverage; do not substitute line coverage for correctness.
- Every material fixed defect receives a regression case; add generalizations rather than only the original example.

## Gate
All applicable critical invariants and required contract, negative and regression tests pass. No unresolved blocker. Independent expected results and exact commands are recorded. Cheap deterministic suites run locally and in lightweight CI; broader checks run when their risk triggers apply.
