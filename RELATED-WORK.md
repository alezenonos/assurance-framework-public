# Related work and positioning

**In short:** what the framework builds on, and where it differs.

> [!NOTE]
> Preliminary reference review, 30 November 2026. Not a systematic literature review or a novelty claim.

The framework intentionally builds on established assurance, verification and validation (V&V), requirements, testing and governance practices. Its intended contribution is a practical, risk-adaptive implementation for independent software assurance in the AI-assisted development era.

## Established approaches

| Approach | Relevant scope | Design implication |
|---|---|---|
| [ISO/IEC/IEEE 15026-2:2022](https://www.iso.org/standard/80625.html) | Assurance case structure and meaning | Make claims, arguments, assumptions, evidence and counterevidence the central artifact; assess applicability before claiming conformance. |
| [OMG SACM 2.3](https://www.omg.org/spec/SACM/2.3) | Machine-readable assurance case metamodel | Evaluate a compatible representation/export before inventing a bespoke graph schema. |
| [NIST OSCAL](https://pages.nist.gov/OSCAL/learn/concepts/layer/) | Machine-readable controls, selection, assessment and results | Evaluate catalogue/profile/evidence mapping, particularly assessment results; do not assume security-specific models cover all product and scientific assurance without adaptation. |
| [NASA software assurance and IV&V](https://sma.nasa.gov/sma-disciplines/software-assurance-and-software-safety), [AI-related assurance guidance](https://swehb.nasa.gov/spaces/SWEHBVD/pages/184320002/8.25%2B-%2BSuper%2BIntelligence%2BAnd%2BSoftware%2BAssurance) | Lifecycle assurance, independent verification and validation (IV&V), AI-system-specific evaluation and risk | Adopt independent challenge, lifecycle evidence, uncertainty and risk-proportionate tailoring. NASA guidance is an institutional precedent, not a certification target for ordinary products. |
| [MITRE AI Assurance (2024)](https://www.mitre.org/news-insights/publication/ai-assurance-repeatable-process-assuring-ai-enabled-systems) | Lifecycle risk assessment for AI-enabled systems | Integrate risk, validation, monitoring and change; distinguish product AI assurance from assurance using AI. |
| [AMLAS (Assurance of Machine Learning for use in Autonomous Systems), University of York](https://www.york.ac.uk/assuring-autonomy/guidance/amlas/) | ML safety assurance in autonomous systems | Adopt relevant model assurance case and independent validation principles, not an inappropriate safety-critical certification burden. |
| [CMU SEI compositional assurance](https://sei.cmu.edu/annual-reviews/2024-research-review/towards-compositional-assurance-of-large-scale-systems/) | Composition of interacting assurance analyses | Explicitly reason about unit and interface claims, assumptions and emergent behaviour. |
| [TMMi (Test Maturity Model integration)](https://www.tmmi.org/tmmi-model/) | Test process maturity | Distinguish the maturity of a testing process from product conformance and evidence coverage. The framework has no maturity scale of its own; a maturity model is listed as future research on the [roadmap](ROADMAP.md). |
| [GitHub Spec Kit](https://github.github.com/spec-kit/index.html) | Specification-driven development and agentic SDLC | Consume specifications and traceability rather than duplicate feature development. |

Agentic development methods such as BMAD and HVE Core (both project names) may be complementary; their detailed current coverage remains to be assessed. GSN (Goal Structuring Notation) is a useful notation for goal/argument/evidence structures; evaluate the current community standard alongside SACM and ISO/IEC/IEEE 15026 before adopting a formal representation.

## Agent guardrail sources

Sources behind the [agent controls](controls/agent-controls.md). "Reviewed" means the named version was read in full and is cited by page in the controls and the [OWASP coverage appendix](controls/agent-controls-owasp.md); the [standards map](standards/README.md#agent-security-references) has the links. "Partly reviewed" means the specification and the files cited were read, not the whole repository; only those files are relied on. "Located, not reviewed" means the source was found by search but its primary text could not be read when this list was made: nothing in the framework relies on its content, and it must be read before it is cited.

| Source | Publisher | Status |
|---|---|---|
| Top 10 for Agentic Applications 2026 | OWASP | reviewed (version 12.6) |
| Agentic AI – Threats and Mitigations | OWASP | reviewed (version 1.1) |
| Securing Agentic Applications V2, A Builder & Defender's Guide | OWASP | reviewed (version 2.0) |
| A Practical Guide for Secure MCP Server Development | OWASP | reviewed (version 1.0) |
| AIUC-1 Crosswalk to the Top 10 for Agentic Applications | OWASP | reviewed (version 1.0) |
| Agent Control Standard (ACS) | OWASP | partly reviewed (release 0.1.5, commit e2c7819; specification and selected files) |
| State of Agentic AI Security and Governance | OWASP | reviewed (version 2.01) |
| Agents Rule of Two (session composition guidance) | Meta | located, not reviewed |
| The lethal trifecta (essay on agent data exfiltration) | independent developer blog | located, not reviewed |
| CaMeL (research paper on prompt-injection defence) | Google DeepMind | located, not reviewed |
| FIDES (research paper on information-flow control for agents) | Microsoft Research | located, not reviewed |
| Design Patterns for Securing LLM Agents against Prompt Injections (research paper) | academic authors | located, not reviewed |
| Google's approach for secure AI agents (paper) | Google | located, not reviewed |
| Practices for Governing Agentic AI Systems (paper) | OpenAI | located, not reviewed |
| Taxonomy of failure modes in agentic AI systems | Microsoft AI Red Team | located, not reviewed |
| Entra Agent ID (product documentation) | Microsoft | located, not reviewed |
| Agentic Identity and Access Management (framework) | Coalition for Secure AI (CoSAI) | located, not reviewed |
| Security best practices (section of the MCP specification) | Model Context Protocol project | located, not reviewed |
| Agent authentication and authorisation drafts (Internet-Drafts) | IETF | located, not reviewed |
| The Attacker Moves Second (research paper on adaptive attacks) | academic authors | located, not reviewed |
| Agent hijacking evaluations (research blog) | NIST Center for AI Standards and Innovation (CAISI) | located, not reviewed |
| ATLAS (adversarial threat knowledge base) | MITRE | located, not reviewed |
| Model AI Governance Framework for Agentic AI | Infocomm Media Development Authority (IMDA), Singapore | located, not reviewed |
| TS 104 223 and EN 304 223 (AI security requirements) | ETSI | located, not reviewed |
| Layers of protection analysis (process-safety method, IEC 61511) | IEC | located, not reviewed |
| STPA, system-theoretic process analysis (hazard analysis method) | MIT safety research | located, not reviewed |

## Recent empirical research on AI-assisted development

Added 3 December 2026; primary abstracts reviewed, full-text and artifact replication pending. These are preprints, not standards or validation of this framework.

| Reference | Observed result and scope | Framework implication |
|---|---|---|
| Qi et al., [NL2Repo-Pro: Benchmarking Multilingual Production-Scale Library Development Feature by Feature](https://arxiv.org/abs/2611.38050v2), v2, 1 December 2026 | Across 150 library tasks, the strongest tested system passed 87.2% of tests but had 61.7% of features accepted; 7 of its 150 libraries had every feature accepted. A feature is accepted only when every test from the original library that directly calls its code passes; the agent never sees those tests. | Feature-level acceptance, independently defined scope and dependency graphs; L0-REQ-02, L0-SCP-06, L2-COV-08. Library reconstruction is not enterprise product validation. |
| Chen, Mo and He, [Green CI, Swallowed Errors: LLM Agents Clear Warnings but Keep the Bug](https://arxiv.org/abs/2612.02421v1), v1, 1 December 2026 | The paper studies one trap: a flagged exception handler whose docstring says the exception must propagate. In the synthetic studies, plain CI accepted 85.8% of wrong repairs of that trap, and CI with the ruff or pylint exception rules still accepted 50.0%. On real-code functions, an executable contract witness lowered the rate of leaving the documented exception swallowed for 4 of the 5 agents tested; for the units that had a witness (about half), it fell from 12.6–54.8% to 0.0–6.0% in a post hoc analysis. | Explicit failure-path contracts, independently validated executable witnesses and gate challenge; L2-NEG-05, L2-REG-06, L4-EVAL-10, L6-EVID-05. Results concern exception propagation, not arbitrary defect classes. |

See the [research agenda](RESEARCH-AGENDA.md) for proposed experiments. Do not copy benchmark code or data before checking artifact and upstream licences: the NL2Repo-Pro paper is licensed CC BY-NC-SA 4.0 (non-commercial), and the Green CI paper carries arXiv's default licence, which lets arXiv distribute it but grants others no reuse rights. No benchmark has been executed by this framework.

## Positioning

Primary purpose: independent assurance of software built by humans, AI coding agents or both. Secondary scope: AI-enabled product assurance where applicable. Execution: deterministic tools, human specialists and optionally AI auditors. The seven layers, modular assurance cases, control catalogues, policy-as-code, independent testing, and risk-based gates all have precedents. Do not claim that their combination is unique.

Potential added value to test: independent cross-layer defect discovery across real mono/multi-repo products, evidence validity (meta-assurance), pragmatic composition and impact-based evidence reuse, and empirical evaluation of costs and benefits under controlled budgets. See [research agenda](RESEARCH-AGENDA.md).

## Next review

Perform a reproducible literature and open-source landscape review with search terms, inclusion criteria, dates, source versions and comparative criteria. Assess actual implemented functionality separately from published ambitions. Resolve the mapping to OSCAL and SACM in an architecture decision record (ADR) before committing to machine-readable schemas. See [standards map](standards/README.md).
