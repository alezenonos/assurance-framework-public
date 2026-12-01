# Seven-layer assurance model

Apply each layer to the changed system and its dependencies. L0–L5 are assessment domains; L6 coordinates their ongoing operation. See the [control catalogue](../controls/README.md) for executable acceptance intent and [methodology](../methodology/README.md) for status and evidence rules.

| Layer | Scope | Primary artifacts |
|---|---|---|
| [L0](L0-specification.md) | Semantics and requirements | Glossary, rules, acceptance criteria |
| [L1](L1-engineering.md) | Architecture and source | ADRs, review, static scans |
| [L2](L2-functional.md) | Behaviour and contracts | Unit, integration, generative tests |
| [L3](L3-product.md) | User outcomes and interaction | Journey traces, usability evidence |
| [L4](L4-data-ai.md) | Data, domain, predictive and agentic systems | Provenance, independent validation |
| [L5](L5-production.md) | Operational behaviour | SLOs, fault and recovery evidence |
| [L6](L6-governance.md) | Continuous controls and accountability | Release decisions, risk register, monitoring |

For each layer: define claims and applicable controls, identify oracles, execute selected assessments, record evidence, classify findings, apply release decisions and verify remediation. A layer's results hold only for a stated scope and evidence period.
