# Related work and positioning

Preliminary reference review, 30 November 2026. This is not a systematic literature review or a novelty claim. The framework intentionally builds on established assurance, V&V, requirements, testing and governance practices. Its intended contribution is a practical, risk-adaptive implementation for independent software assurance in the AI-assisted development era.

## Established approaches

| Approach | Relevant scope | Design implication |
|---|---|---|
| [ISO/IEC/IEEE 15026-2:2022](https://www.iso.org/standard/80625.html) | Assurance case structure and meaning | Make claims, arguments, assumptions, evidence and counterevidence the central artifact; assess applicability before claiming conformance. |
| [OMG SACM 2.3](https://www.omg.org/spec/SACM/2.3) | Machine-readable assurance case metamodel | Evaluate a compatible representation/export before inventing a bespoke graph schema. |
| [NIST OSCAL](https://pages.nist.gov/OSCAL/learn/concepts/layer/) | Machine-readable controls, selection, assessment and results | Evaluate catalogue/profile/evidence mapping, particularly assessment results; do not assume security-specific models cover all product and scientific assurance without adaptation. |
| [NASA software assurance and IV&V](https://sma.nasa.gov/sma-disciplines/software-assurance-and-software-safety), [AI-related assurance guidance](https://swehb.nasa.gov/spaces/SWEHBVD/pages/184320002/8.25%2B-%2BSuper%2BIntelligence%2BAnd%2BSoftware%2BAssurance) | Lifecycle assurance, independent V&V, AI-system-specific evaluation and risk | Adopt independent challenge, lifecycle evidence, uncertainty and risk-proportionate tailoring. NASA guidance is an institutional precedent, not a certification target for ordinary products. |
| [MITRE AI Assurance (2024)](https://www.mitre.org/news-insights/publication/ai-assurance-repeatable-process-assuring-ai-enabled-systems) | Lifecycle risk assessment for AI-enabled systems | Integrate risk, validation, monitoring and change; distinguish product AI assurance from assurance using AI. |
| [AMLAS, University of York](https://www.york.ac.uk/assuring-autonomy/guidance/amlas/) | ML safety assurance in autonomous systems | Adopt relevant model assurance case and independent validation principles, not an inappropriate safety-critical certification burden. |
| [CMU SEI compositional assurance](https://sei.cmu.edu/annual-reviews/2024-research-review/towards-compositional-assurance-of-large-scale-systems/) | Composition of interacting assurance analyses | Explicitly reason about unit and interface claims, assumptions and emergent behaviour. |
| [TMMi](https://www.tmmi.org/tmmi-model/) | Test process maturity | Distinguish testing maturity from product conformance and evidence coverage; do not present this framework's maturity scale as TMMi certification. |
| [GitHub Spec Kit](https://github.github.com/spec-kit/index.html) | Specification-driven development and agentic SDLC | Consume specifications and traceability rather than duplicate feature development. |

BMAD, HVE Core and other agentic development methods may be complementary; their detailed current coverage remains to be assessed. GSN is a useful notation for goal/argument/evidence structures; evaluate the current community standard alongside SACM and ISO/IEC/IEEE 15026 before adopting a formal representation.

## Positioning

Primary purpose: independent assurance of software built by humans, AI coding agents or both. Secondary scope: AI-enabled product assurance where applicable. Execution: deterministic tools, human specialists and optionally AI auditors. The seven layers, modular assurance cases, control catalogues, policy-as-code, independent testing, and risk-based gates all have precedents. Do not claim that their combination is unique.

Potential added value to test: independent cross-layer defect discovery across real mono/multi-repo products, evidence validity (meta-assurance), pragmatic composition and impact-based evidence reuse, and empirical evaluation of costs and benefits under controlled budgets. See [research agenda](RESEARCH-AGENDA.md).

## Next review

Perform a reproducible literature and open-source landscape review with search terms, inclusion criteria, dates, source versions and comparative criteria. Assess actual implemented functionality separately from published ambitions. Resolve OSCAL/SACM mapping in an ADR before committing to machine-readable schemas. See [standards map](standards/README.md).
