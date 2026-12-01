# Technical Assurance Playbook
Draft v0.1. Use the universal L0–L6 framework, meta-assurance and risk-based profiles. These protocols are proposed procedures, not executable tools or evidence of conformance.

| Protocol | Scope |
|---|---|
| [Specification](../framework/L0-specification.md) | Intent, language, semantics |
| [Software engineering](software.md) | Architecture, implementation, functional testing |
| [Product and UX](product-ux.md) | Human outcomes, accessibility |
| [Data](data.md) | Quality, semantics, provenance |
| [Scientific and ML](scientific-ml.md) | Independent domain and statistical validity |
| [Agent QA](../methodology/agent-qa.md) | Full agent system, outcomes and evaluation |
| [Security and privacy](security.md) | Cross-cutting trust and protection |
| [Operations](operations.md) | Actual artifacts, resilience and lifecycle |
| [Regulated profiles](../profiles/regulated/README.md) | Applicable legal, safety and supervisory evidence |

For each unit, interface and workflow: agree scope, requirements, risk, control applicability, owner, independent oracle, acceptance criterion, budget and evidence fidelity before testing. Start with cheap checks, progress to integrated, human/domain and approved runtime testing. Record actual results, exact revision/environment, expected/actual, commands/artifacts, coverage, limitations and validity. Verify the evaluator itself using known-bad, known-good and unexposed cases. Compose the evidence into an assurance case; report gaps as such. No live probes, external writes, sensitive data or spend without authorization. Thresholds are set by the approved profile, not by a generic average.
Use the [control-to-protocol map](control-map.md) to select methods for every catalogue ID. Apply the [decision policy](../methodology/decision-policy.md) and [adoption guide](../methodology/adoption.md) consistently.
