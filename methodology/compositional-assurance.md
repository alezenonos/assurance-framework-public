# Compositional assurance and scalable assessment

> [!NOTE]
> Proposed design. No graph discovery, orchestration, incremental engine or formal composition checker is implemented. The seven layers L0–L6 classify what is assessed; assurance units classify where. The framework is independent of repository layout, programming language, development method and product size. Cost and coverage scale with risk and complexity; arbitrary size is a design goal, not a demonstrated capability.

## 1. Assurance unit (AU)

An AU is a coherent, independently assessable scope (terms are in the [glossary](../GLOSSARY.md)) with an explicit objective, inputs/outputs, owned responsibilities, assumptions, guarantees, risk, source/artifact references and dependencies. An AU can be a portfolio, product, subsystem, component, module, function, data pipeline, model, deployed artifact, interface or customer workflow. It can span multiple repositories. Do not equate file count with complexity or split production architecture simply to accommodate an auditor.

Keep two maps. The first shows what contains what (product, subsystem, component, module) and is used for reporting. The second shows what depends on what, and labels each link by type: runtime call, data flow, build dependency, shared policy or configuration, identity or trust boundary, deployment or operational dependency. Interfaces and workflows are first-class units even when they cross containment branches. Record shared units once; link rather than duplicate evidence. Model external services as bounded assumptions with evidence and contingency plans, not as implicitly verified components.

## 2. Discover and plan (top-down)

Establish intended use, product owners, repositories, pinned commits, deployment inventory, data/model/config versions, customer journeys, risk and permission scope. Read architecture documents, agent guidance, policy YAML, build/lock/deployment manifests, tests and open/closed issues as evidence; reconcile against actual source and runtime. Map entrypoints, critical data/control paths, trust boundaries, adapters and failure modes. Identify unknown/unavailable dependencies and gaps. Do not treat generated maps as authoritative before checking them.

Select units by responsibility, cohesion, explicit contracts, shared dependencies and independently testable outcomes. Prefer complete functions/classes or cohesive flows rather than arbitrary token-sized chunks. Split units when complexity, review context, independent ownership or risk warrants; combine tiny units when overhead dominates. Estimate dependency fan-out, change size, criticality, statefulness, data sensitivity, testability and available budget, not just lines of code (LOC). Record reasons for boundaries and any excluded paths. Every critical requirement and entrypoint needs mapped coverage or explicit gap.

## 3. Assess locally (bottom-up)

Give each reviewer the product objective, unit specification and source/version references, approved vocabulary, relevant controls, dependency contracts, known incident patterns, scope and budget. Fetch actual surrounding source when necessary; summaries and embeddings help navigation, never replace evidence. Execute risk-relevant tests in safe environments, record inputs, commands, oracle, results, limitations, assumptions and unresolved issues. A unit's result is scoped, versioned and conditional on its assumptions. Parallelize independent units; serialize work that shares mutable state or scarce resources. Agents cannot silently redefine semantics or approve their own material implementation.

## 4. Assess connections and emergent behaviour

For each material edge validate both sides' semantic and structural contracts, identity, authorization, units, effective dates, schema/version, errors, lifecycle and retry/cancellation. Exercise real producers and consumers with boundary/failure cases. Check assume/guarantee compatibility: provider guarantees must satisfy consumer assumptions under the same versions and conditions; unknown/inconsistent assumptions remain open. Use interface, journey and system-level units to test distributed races, cache, shared dependency outages, security bypass, privacy, cross-channel truth, data drift and aggregate resource limits. A collection of local passes is not a product pass.

Keep a separate top-down independent challenge of the whole system and important cross-cutting risks. Audit the assessment graph itself for missing edges, uncovered paths, stale source summaries, orphaned controls, missing owners and unjustified exclusions. Cyclic dependencies require joint integration assessment or explicit contract/fixed-point reasoning; do not assume topological ordering is always possible.

## 5. Compose an assurance argument

For each critical product claim, decompose into subclaims linked to relevant units, contracts, workflows and evidence. Record argument, assumptions, context, counterevidence (defeaters) and residual risk. Every planned critical control instance must PASS for the scope the claim covers, with fresh evidence (at R1 and R2, an instance that is only PARTIAL or NOT_ASSESSED may instead be a named sign-off condition: see the [release rules](decision-policy.md#3-release-rules)). Unit-level passes cannot compensate for a failed or unassessed required interface, system claim or critical control. A verified interface does not establish domain validity. Do not average results to approve release. Partial inventory, unavailable source/runtime, unresolved critical dependencies and budget limits must appear in the final report.

Reuse evidence only if the actual behaviour surface, dependency guarantees, environment, data/model/config versions, oracle, policy and validity remain equivalent. Reassess transitive affected consumers and shared cross-cutting dependencies after a material change; use a conservative full relevant assessment when impact cannot be bounded. Preserve a periodic independent whole-product review to catch omissions and emergent risks. Record current inventory and coverage, not just percentage of checked files.

## 6. Scale without changing the product architecture

| Product | Default scope | Assessment pattern |
|---|---|---|
| Small library or app | One product; a few critical modules, interfaces and journeys | One orchestrator/reviewer, lightweight local checks, integrated smoke |
| Medium modular monolith | Product, domain modules, storage, integrations and workflows | Dependency-aware review batches; test module contracts and complete journeys |
| Monorepo with many deployables | Product(s), packages, services, shared libraries and artifact versions | Graph from package/build/runtime boundaries; affected checks, exact integrated build |
| Multi-repo product | Product manifest, independent repository versions, services and cross-repo contracts | Federated unit evidence and cross-repo integration/compatibility; pinned version set |
| Large enterprise/system of systems | Products, domains, shared platforms, external suppliers and critical workflows | Federated ownership, one risk tier per product, parallel units, scoped evidence reuse, independent system integration and portfolio governance |

No fixed unit size, LOC cap or universal review budget. Use a single lightweight manifest for small products; progressively expand only when necessary. Large products need explicit access, compute, budget, ownership, integration environments and evidence storage. A sampled audit is a sampled audit, not an exhaustive claim.

## 7. AI auditor orchestration (proposed)

1. Discovery/planning role builds and challenges scope graph; accountable owner confirms material decisions.
2. Scheduler selects controls by unit/risk and change impact; assigns bounded tasks with shared interface specifications and context.
3. Specialized reviewers independently inspect and test units; emit structured claims/findings and evidence references, not ungrounded summaries.
4. Integration reviewer assesses edge contracts and critical workflows; system reviewer tests emergent and cross-cutting risks.
5. Evidence adjudicator resolves duplicate/conflicting findings, verifies source and test artifacts, invalidates stale/inapplicable evidence and exposes missing coverage.
6. Deterministic policy gate checks the planned critical instances; accountable human approves the release and any risk exceptions. No reviewer declares global success from a partial task.

Keep exact versioned source and evidence external to model context. Retrieve relevant code on demand; include complete logical units and callers/callees. Preserve shared decision records so parallel agents do not invent conflicting meanings. Budget and concurrency caps, retry limits and checkpoint/resume must be explicit. Stop safely with BLOCKED/NOT_ASSESSED if access or budget prevents completion.

## 8. Example: one product across two repositories (illustrative)

Take the smart-home oven from the [handbook](../handbook/first-assessment.md): one repository holds the app and its command service, another the oven firmware. A preheat request crosses the app, the command service, the oven-command contract and the firmware. Independently validate the contract, the home and appliance identity, temperature units, the firmware's limits and what the resident sees. A firmware change can break the command contract without any change to the app's code. Release readiness needs evidence for the integrated version set, not two separately green repositories.

The assistant adds its own path: the agent harness, its model provider, the tools it may call (for the oven, reading its state only), authentication and the deployed build. Verify each boundary and the end-to-end outcome on exact versions. These are synthetic illustrations, not executed assessments.

## 9. References

- [CMU SEI: Towards Compositional Assurance of Large-Scale Systems](https://www.sei.cmu.edu/library/rr24-towards-compositional-assurance/)
- [ISO/IEC/IEEE 15026-2:2022 — Assurance case](https://www.iso.org/obp/ui/#iso:std:iso-iec-ieee:15026:-2:ed-2:v1:en)
- [Azure Architecture Center: identify microservice boundaries](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/microservice-boundaries)
- [Google SRE: Testing for Reliability](https://sre.google/sre-book/testing-reliability/)
- [CMU SEI: Assurance Cases for Design Analysis of Complex System of Systems Software](https://sei.cmu.edu/library/assurance-cases-for-design-analysis-of-complex-system-of-systems-software/)

This is an adaptation of established compositional/contract-based concepts, not a claim of novelty or formal compliance. See [unit template](../templates/assurance-unit.md) and [example manifest](../profiles/system-manifest.example.yaml).
