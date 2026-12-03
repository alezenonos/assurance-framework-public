# Meta-assurance controls

These proposed controls extend the core catalogue with checks on the checks. All have Default C: their instances are presumed critical, as the [decision policy](../methodology/decision-policy.md#2-risk-tiers-proposed-tailoring-not-legal-classification) defines. Tailor them for risk and establish independent oracles before adoption. No implementation or pass status is implied. The controls for AI agents are in [agent controls](agent-controls.md).

| ID | Control | Minimum verification / acceptance | Default |
|---|---|---|---|
| L2-PRO-07 | Protocol and terminal-state integrity | Replay complete, incomplete, filter, timeout, cancellation, duplicate/out-of-order and missing terminal events for every supported provider adapter; UI, telemetry, stored state and scorer agree. No partial result counts as ordinary success. | C |
| L4-EVAL-10 | Evaluator and test validity | Known-positive, known-negative, unexposed and deliberately defective cases exercise actual scorer and gate; require proof of preconditions/attack exposure, independent expected results, correct numerators/denominators and explicit inconclusive classification. No false pass on critical seeded defects. | C |
| L4-DER-11 | Derived artifact provenance | Bind actual index/features/cache/artifact to source content, transformation code, configuration, dependencies and applicable model identity. Mutate each separately and verify invalidation/rebuild or verified equivalence. | C |
| L4-RET-12 | Retrieval readiness and utility | Known-positive query returns intended reference; empty corpus, failed indexing and legitimate no-match distinguished; partial/stale state visible and recovery verified. Tool success alone is not task success. | C |
| L4-INF-13 | Information sufficiency and reduction | Compare results after reduction, pagination, filtering, aggregation and summarization with independent full-data oracle; preserve query-relevant rows, extrema/ties, counts, units, coverage and scope or abstain explicitly. | C |
| L5-ART-06 | Actual artifact and deployed path | Test exact merged build on supported target platform, clean install and actual integrated dependencies. Approved synthetic post-deploy smoke confirms version, configuration, authentication and end-to-end flow, and includes edge cases from the claim inventory and discovery patterns, not only the happy path; don't infer semantic accuracy from transport. Where the owner requires it, a feature that writes data or acts outside the product first runs in a dry-run mode that records its intended effects without applying them, checked against an independent expected result. Exposure widens in stages: a limited group the owner chooses first, with widen and roll-back criteria recorded before the stage starts. | C |
| L6-EVID-05 | Evidence-to-behaviour binding and gate equivalence | The evidence manifest names exactly what ran: code, including uncommitted files (or proof that the run was hermetic); derived artifacts and their provenance; provider, deployment and model versions; runtime, prompt and tool configuration; test and scorer versions; dependencies, environment and format. Changing any of these invalidates reuse of the evidence, and mutating each one in turn proves it. The pre-release check invokes the real gate, and local and hosted results agree. | C |

L4-RET-12 checks that retrieval works; [L4-MEM-19](agent-controls.md#l4-mem-19-memory-and-context-integrity) checks that what an agent stores and retrieves is authorised and trustworthy.

## Meta-assurance is cross-cutting, not a new layer

For each material claim, verify the verification mechanism. An evaluator is software with requirements, independent tests, failure modes, provenance and release gates of its own. Check whether the stimulus reached the system; whether the oracle distinguishes true/false/unknown; whether evidence is authentic, applicable and fresh; whether the exact policy was enforced; and whether reported conclusions follow from the evidence.

Use negative controls (known failing and missing-exposure cases) alongside known-good cases. Preserve counterexamples and invalidate prior evidence when a material evaluator fault is discovered; reassess affected releases. Do not recursively demand infinite assurance: set risk-based independent review depth and record residual uncertainty.

## Release evidence policy
A run existing is not a pass. A green report is not proof of correct scoring. A commit hash alone is not proof of executed behaviour. A health endpoint is not proof of user task completion. A correct answer on a mock is not proof of the real integrated system. Distinguish each claim and require evidence appropriate to it.
