# Seven-layer assurance model

**In short:** seven lenses on the same product, from what "correct" means (L0) to proving quality persists over time (L6). Use all of them, in proportion to risk.

![Seven layers around one product, with meta-assurance across them](../handbook/visuals/seven-lenses.svg)

Apply each layer to the changed system and its dependencies. L0–L5 are layers of assessment; L6 keeps them running over time. The [control catalogue](../controls/README.md) says what must be shown for each control to pass, and each layer page lists its controls. The [methodology](../methodology/README.md) says how to record results and evidence. Terms are in the [glossary](../GLOSSARY.md).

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
