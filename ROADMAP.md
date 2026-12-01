# Roadmap (proposed)

## Phase 0 — Documentation baseline
Seven-layer documentation, stable initial controls, methodology, templates and harness interface. No executable harness yet.

## Phase 1 — Machine-readable controls and evidence
Define versioned JSON/YAML schemas for controls, project profiles, evidence, assessment reports and findings. Schema validation, referential integrity, status semantics, deterministic gate evaluator and CLI. Acceptance: invalid/unknown/expired critical evidence cannot pass; reproducible output; tests on synthetic examples. Decide the contribution policy.

## Phase 2 — Synthetic defect benchmark
Build synthetic defect families as fixtures with independent expected results and failing/passing implementations. Keep blind held-out defect families separate. Measure detection, severity, false positives, missed defects and cost. Compare against conventional review and tests without hindsight. Acceptance: seeded defects reproduced or honestly marked unverified, fixed variants pass, held-out results reported.

## Phase 3 — Adapters and additional profiles
Build local adapters for static checks, unit/integration/contracts, Playwright and accessibility, data/schema validation, model evaluation and agent tasks. Add risk-trigger selection. Add domain profiles after explicit authorization; keep core domain neutral. No implicit changes to adopter repos.

## Phase 4 — Continuous assurance
Add signed/hashed manifests, lightweight CI verification, evidence freshness, issue deduplication, SLO/data/model monitoring and release policy. Use local expensive runs and independent review. Explicitly test failed, stale and missing evidence handling.

## Phase 5 — Research and wider adoption
Compare conventional specs vs controlled language, structured requirements and formal decisions using randomized tasks and held-out oracles; evaluate implementation correctness, ambiguity defects, rework, consistency and cost. Publish methodology and a reproducible benchmark if authorized. Expand profiles (web, predictive ML, agentic systems) without forcing irrelevant controls.

Every phase requires agreed scope, owners, effort/budget and measurable acceptance criteria. No dates or claims of completion beyond recorded evidence.

## Agentic systems extension
Phase 1 must cover evidence identity, exposure, evaluator validity and derived artifact provenance. Phase 2 incorporates synthetic agentic and data-product cases, with separate held-out defect families. Phase 3 adopts a [candidate agentic profile](profiles/agentic-systems.md) only after authorization. Include assurance-case reasoning and independent evaluator/gate tests before automated release decisions.

## Practice learning extension
Phase 1: policy metadata and enforcement traceability, strict validation, evaluator tests and gate-equivalence evidence. Phase 2: systematically sample open and closed issues, verify fixes where accessible, test recurring families across paths, and separate AI attribution from defect observation. Complement existing delivery methods, rather than duplicating implementation workflows.

## Scalable system extension
Phase 1: versioned product/unit/interface/workflow graph and release vector; scope/coverage and claim-to-evidence schema; validate dependency and control references, including cycles. Phase 2: synthetic mono/multi-repo fixtures with missing edge, compatible/incompatible versions and local-pass/global-fail cases. Phase 3: dependency-aware assessment planning, bounded parallel tasks, impact analysis and system integration. Phase 4: evidence invalidation, scoped resumption and federated release decisions. Prove with comparable small/large fixtures before asserting scalability.

## First prospective assessment
Select an authorized product for a prospective full assessment. Run a manual risk-based baseline with existing tools and templates before building a heavyweight harness, once source and execution scope are authorized. Use [assurance cases](ASSURANCE-CASE.md) for conclusions. Evaluate OSCAL/SACM interoperability before selecting schemas. Keep known and newly discovered findings separate, measure cost and evidence quality, and reserve independent held-out benchmarks for comparative research.

## ISO/IEC 27001 crosswalk (future work)
For organisations preparing for ISO/IEC 27001:2022 certification, map the framework's controls and evidence to the standard's requirements and Annex A controls, without reproducing the standard's text. A crosswalk supports preparation and gap analysis; it is not certification and does not replace an accredited audit.

## Agent quality assurance specialization
Use the [Agent QA Protocol](methodology/agent-qa.md) and [task template](templates/agent-eval-task.md) for initial manual assessments. Phase 1: schema for tasks/trials/oracles/trace evidence and status/denominator validation. Phase 2: known-bad, known-good, unexposed and unsupported cases plus holdout; calibrate graders. Phase 3: deterministic replay and tool-state adapters before paid real-model evaluators; integrate with an actual product. Phase 4: candidate-bound release metrics, monitoring and incident learning.
## Documentation and meta-review extension
The [handbook](handbook/README.md), [specialist playbook](playbook/README.md) and [regulated profiles](profiles/regulated/README.md) are draft manual procedures. Prioritize independent review of the [decision policy](methodology/decision-policy.md), canonical control-instance schema, negative gate tests, external reference and diagram validation, and authorization of the first prospective assessment. No automatic release decisions until applicable evidence and approvals exist. The framework never claims regulatory conformance.
