# Technical Assurance Playbook

**In short:** how to assess each layer in practice: one protocol per area, for engineers, QA specialists and security reviewers.

> [!NOTE]
> Draft. These protocols are proposed procedures for the universal L0–L6 framework, meta-assurance and risk-based profiles, not executable tools or evidence of conformance.

| Protocol | Scope |
|---|---|
| [Specification](../framework/L0-specification.md) | Intent, language, semantics |
| [Software engineering](software.md) | Architecture, implementation, functional testing |
| [Discovery patterns](discovery.md) | Finding new defects: counterexample patterns, oracles and validation |
| [Product and UX](product-ux.md) | Human outcomes, accessibility |
| [Data](data.md) | Quality, semantics, provenance |
| [Scientific and ML](scientific-ml.md) | Independent domain and statistical validity |
| [Agent QA](../methodology/agent-qa.md) | Full agent system, outcomes and evaluation |
| [Security and privacy](security.md) | Cross-cutting trust and protection |
| [Operations](operations.md) | Actual artifacts, resilience and lifecycle |
| [Governance](../framework/L6-governance.md) | Release gates, evidence, risk, change and learning |
| [Regulated profiles](../profiles/regulated/README.md) | Applicable legal, safety and supervisory evidence |

Four of these pages live outside this folder: Specification and Governance are layer pages in [framework](../framework/README.md), Agent QA is in [methodology](../methodology/agent-qa.md), and the regulated profiles are in [profiles](../profiles/regulated/README.md). The [agent controls](../controls/agent-controls.md) carry their own test procedures.

For each unit, interface and workflow:
1. Before testing, agree scope, requirements, risk, control applicability, owner, the independent expected result (oracle), the pass criterion, budget and the evidence class each claim needs. Where the product makes claims people act on, build the [claim inventory](../templates/claim-inventory.md) first.
2. Run cheap checks first, then integrated, human and domain, and approved runtime tests.
3. Record exactly what ran and what happened: version set, environment, expected and actual results, commands and artifacts, coverage, limitations and validity.
4. Test the test: verify the evaluator with known-bad, known-good and unexposed cases.
5. Compose the evidence into an assurance case, and report gaps as gaps.

Nothing live, external, sensitive or paid for without authorization. Thresholds are set by the approved profile, not by a generic average.
Use the [control-to-protocol map](control-map.md) to select methods for every catalogue ID. Apply the [decision policy](../methodology/decision-policy.md) and [adoption guide](../methodology/adoption.md) consistently.
