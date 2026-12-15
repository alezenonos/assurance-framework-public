# Glossary

**In short:** every term, status and control family, with a link to the document that governs it.

The framework's term dictionary. Each entry gives a short meaning and, where a term is defined with rules, links the document that governs it; if the two ever differ, the linked document wins. The [handbook](handbook/README.md) introduces the most common terms in plain English.

## Layers
The framework has seven layers. A layer says *what* is checked; it is not a step in a sequence or a level of maturity. The handbook calls them "lenses" as a metaphor.

| Layer | Name | Question |
|---|---|---|
| [L0](framework/L0-specification.md) | Specification and semantic integrity | Have we agreed what correct means? |
| [L1](framework/L1-engineering.md) | Engineering integrity | Is the system engineered correctly? |
| [L2](framework/L2-functional.md) | Functional verification | Does the system meet its specifications? |
| [L3](framework/L3-product.md) | Product validation | Do users achieve the intended outcomes? |
| [L4](framework/L4-data-ai.md) | Data, domain and AI assurance | Is the intelligence defensible for its intended use? |
| [L5](framework/L5-production.md) | Production assurance | Does operation remain secure, resilient and sustainable? |
| [L6](framework/L6-governance.md) | Continuous governance and assurance | Can we demonstrate that quality persists? |

L4 has four parts, named in its page: L4A data quality, L4B domain assurance, L4C predictive model assurance and L4D agentic AI assurance.

## Control IDs
A control ID such as `L2-ID-01` has three parts:
- **Layer:** `L2`, the layer the control belongs to.
- **Family:** `ID`, a short abbreviation for the topic. The same family can appear in more than one layer (for example `SEC` in L1 and L5).
- **Number:** `01`, two digits. IDs are stable: a control keeps its ID, and an ID is never reused for another control.

### Control families
Every family used in the [control catalogue](controls/README.md). The documentation checker fails if a family in the catalogue is missing here, or if a row names a family no control uses.

| Family | Meaning | Layers |
|---|---|---|
| ACC | Accessibility conformance | L3 |
| ACT | Runtime action guardrails for deterministic automation | L5 |
| ADV | Adversarial testing: goal pressure and injected instructions | L4 |
| AGR | Agent registry and lifecycle | L6 |
| AGT | Agent evaluation: task success and grounding | L4 |
| AID | AI disclosure and content marking | L3 |
| AIN | Assessor integrity | L6 |
| ARC | Architecture | L1 |
| ART | Actual artifact and deployed path | L5 |
| AUD | Action audit trail | L6 |
| BLD | Reproducible build | L1 |
| CAS | Cascade containment | L5 |
| CFG | Configuration and enforcement integrity | L1 |
| CHG | Change integrity | L6 |
| CHO | Fair consent and opt-out choices | L3 |
| CLAIM | Claim interpretation by users | L3 |
| CMP | Deterministic computation | L4 |
| COM | Session composition (Rule of Two) | L1 |
| COMP | Compositional assurance and change impact | L6 |
| CON | Consumer compatibility of contracts | L2 |
| CSP | Script integrity on payment pages | L3 |
| CTX | Secrets kept out of model context and traces | L2 |
| COV | Coverage (L2: test reach; L4: evidence coverage of a claim) | L2, L4 |
| DAT | Data: freshness, consistency, provenance and rights | L4 |
| DEC | Decision completeness | L0 |
| DER | Derived artifact provenance | L4 |
| DIA | Diagnostic isolation | L5 |
| DID | Defence-in-depth ablation | L2 |
| DOM | Domain validity | L4 |
| DRIFT | Monitoring of change and drift | L6 |
| EFF | Proportionate, effective gates | L6 |
| ENV | Operating envelope and runtime monitoring | L6 |
| ERR | Error comprehension | L3 |
| EVAL | Evaluator and test validity | L4 |
| EVID | Evidence bound to behaviour, and gate equivalence | L6 |
| EXE | Code execution containment | L5 |
| EXIT | Exit as easy as entry: withdrawal and cancellation | L3 |
| EXP | Least-agency exposure | L1 |
| FIT | Architecture fitness: structural rules and thresholds checked on every change | L1 |
| GATE | Evidence-based release gate | L6 |
| HUM | Meaningful human oversight | L3 |
| ID | Entity identity integrity | L2 |
| IDN | Agent identity and in-system guard | L5 |
| ILK | Target-side hard interlock | L5 |
| INC | Agent incident response | L6 |
| INF | Information sufficiency after reduction | L4 |
| INT | Deterministic intent policy | L2 |
| ISS | Learning loop from issues and escaped defects | L6 |
| JRN | Critical user journeys | L3 |
| KIL | Kill switch, rehearsed | L5 |
| MEM | Memory and context integrity | L4 |
| ML | Machine learning: independent validation, served model validity, model release contract | L4 |
| MNT | Maintainability | L1 |
| MSG | Agent-to-agent and MCP message integrity | L2 |
| MSR | Measurement integrity | L4 |
| NEG | Negative and generative testing | L2 |
| NUM | Numeric invariants | L2 |
| OBS | Observability | L5 |
| OUT | Agent output handling | L2 |
| POL | Policy ownership and semantic consistency | L0 |
| PAY | Payment authorisation shows amount, payee and payee check | L3 |
| PRC | Truthful price and order commitment | L3 |
| PRIV | Least privilege and credential scope | L1 |
| PRO | Protocol and terminal-state integrity | L2 |
| REC | Recovery | L5 |
| REG | Regulatory (L0: applicability; L6: evidence and decisions) or regression (L2: regression effectiveness) | L0, L2, L6 |
| REL | Reliability and latency | L5 |
| REQ | Testable requirements | L0 |
| RES | Durable safety state | L5 |
| RET | Retrieval readiness and utility | L4 |
| RISK | Governance of risk, ownership and exceptions | L6 |
| ROL | Staged release and automatic rollback | L5 |
| SCP | Scope and dependency completeness | L0 |
| SEC | Security (L1: secure design; L5: runtime security and privacy) | L1, L5 |
| SEM | Agreed semantics | L0 |
| SHD | Shadow mode and evidence-earned rights | L6 |
| STATE | State and concurrency | L2 |
| STR | Risk-stratified evaluation | L4 |
| SUP | Agentic supply chain | L1 |
| TIER | Action tier map | L0 |
| TOK | Token and cost envelope | L4 |
| TPA | Third-party product assurance | L6 |
| TRJ | Trajectory rules | L4 |
| TRU | Trustworthy human approvals | L3 |
| TST | Safe test execution | L5 |
| USE | Intended use | L0 |
| UX | Usability and accessibility | L3 |
| XCH | Cross-channel facts | L3 |

### Retired IDs
A retired ID is never reused. Old citations of it resolve through this table; the documentation checker accepts a retired ID only if it is listed here.

| Retired ID | Replaced by | Since |
|---|---|---|
| L4-GEO-04 | L4-COV-04 | v0.2.0 |

## Control sets
The catalogue is split into files by origin. Every control has one row in the [baseline](methodology/baselines.md), whatever its set.
- **Core controls:** the [control catalogue](controls/README.md) itself.
- **Practice controls:** [lessons from practice](controls/practice-controls.md): policy, configuration, test reach, measurement, computation, diagnostics, runtime guardrails and gate effectiveness.
- **Meta-assurance controls:** [checks on the checks](controls/meta-assurance.md): evaluators, derived artifacts, retrieval, information reduction, the actual artifact and evidence binding.
- **Composition controls:** [scope and composition](controls/composition-controls.md): inventory completeness and cross-unit assurance.
- **Regulated controls:** [regulated and human-decision controls](controls/regulated-controls.md): applicability of law, human oversight and regulated evidence.
- **Agent controls:** [controls for systems in which an AI model chooses tools or actions](controls/agent-controls.md), with their [OWASP coverage appendix](controls/agent-controls-owasp.md).

## Planning and decision terms
Defined in the [decision policy](methodology/decision-policy.md) unless another link is given.
- **Applicability:** whether a control applies to the product: REQUIRED, OPTIONAL, NOT_APPLICABLE (with a written justification) or UNRESOLVED (not yet decided; blocks the affected claim when the instance is critical).
- **Baseline:** the [list of controls to plan at each risk tier](methodology/baselines.md). REQUIRED means it must be planned at that tier unless justified NOT_APPLICABLE; OPTIONAL means plan it when the product's risks call for it. In the framework's own rules "baseline" means only this list: the first assessment of a live product is an *adoption assessment*, and a model is compared with a *comparison model*. "Behavioural baseline" in the agent controls means the normal runtime behaviour that monitors compare against.
- **Critical:** a control instance whose wrong result could cause loss of money, harm to safety, a privacy or security breach, breaking a legal obligation, an irreversible action, or corrupted data that others rely on. This six-item test is the only meaning of "critical". A critical instance is always planned. A finding blocks release when it leaves a critical instance at any status other than PASS (or justified NOT_APPLICABLE).
- **Critical path:** a path whose failure could cause one of those six harms.
- **Default:** a column of the catalogue. **C** (presumed critical): treat every instance as critical unless the owner records why this one is not. **D** (decide per instance): apply the six-item test to each instance.
- **Mandatory:** required by law or contract. Not used for baseline applicability (that is REQUIRED) or for the six-item test (that is critical).
- **Risk tier:** how much assurance a whole product needs, assigned by the accountable owner from the highest credible harm: **R1 low**, **R2 moderate**, **R3 high**, **R4 severe**.
- **Action tier:** how far an AI agent may use one capability, set under [L0-TIER-08](controls/agent-controls.md#action-tiers): **T0** read only; **T1** acts alone, reversible and low impact; **T2** a person confirms first; **T3** never available to the agent. Action tiers are not risk tiers.
- **Assessment status:** what the evidence supports about one control instance: **PASS**, **FAIL**, **PARTIAL**, **BLOCKED** (could not be completed), **NOT_ASSESSED**, **EXPIRED** or **NOT_APPLICABLE**.
- **Inconclusive:** plain language for PARTIAL or BLOCKED, depending on the cause; not a status of its own.
- **Release decision:** **BLOCK** (the release must not go ahead), **RECOMMEND WITH CONDITIONS** (only non-blocking gaps, each with an owner, expiry and monitoring; at R1 and R2 this includes critical instances that are only PARTIAL or NOT_ASSESSED, as sign-off conditions), **RECOMMEND** (every planned critical instance PASS) and **APPROVAL** (the accountable person's own decision). BLOCKED is a status; BLOCK is a decision.
- **Strict rule:** the release rules' BLOCK rule applied at R1 and R2 as well as at R3 and R4, so a critical instance that is only PARTIAL or NOT_ASSESSED blocks instead of becoming a sign-off condition. The operator who runs the gate, or a profile such as [black-box](profiles/black-box.md), chooses it ([decision policy](methodology/decision-policy.md#3-release-rules)).
- **Evidence class:** how evidence was obtained: **STATIC** (read, not run), **ISOLATED** (run alone), **INTEGRATED** (real components run together), **DEPLOYED** (observed in the installed or deployed product), **EXTERNAL** (independent validation from outside the team). Claims about the deployed product need DEPLOYED evidence; claims about integrated behaviour need at least INTEGRATED.
- **Finding severity:** the order of fixes: **P0 urgent**, **P1 high**, **P2 medium**, **P3 low**. Severity does not decide blocking; the status of the critical instance a finding affects does.
- **Confidence:** how certain the evidence for a finding is; recorded separately from severity.
- **Denominators:** **N** every planned instance; **A** applicable instances; **E** instances with evidence (PASS, FAIL, PARTIAL); **D** decisive instances (PASS, FAIL). See decision policy §4.

## Assurance terms
- **Adoption assessment:** the first assessment of a product that is already live. Releases carry on meanwhile, labelled "not yet assessed under the framework".
- **Assumption:** something a claim depends on but does not prove, such as a supplier's guarantee; it needs an owner and either verification or a recorded residual risk.
- **Assurance case:** [claims, arguments, evidence, assumptions and counterevidence](ASSURANCE-CASE.md) for a precisely scoped release.
- **Assurance graph:** the assurance units and their dependencies. It has two maps: what contains what, and what depends on what ([compositional assurance](methodology/compositional-assurance.md)).
- **Assurance unit (AU):** a coherent part of a product that can be assessed on its own: a component, service, interface, workflow, model or installed artifact.
- **Candidate:** the exact version of the product, or of a unit, under assessment.
- **Claim:** a falsifiable statement about the product, its scope, version set, environment and required confidence. Sub-claims are labelled SC1, SC2 and so on.
- **Claim inventory:** the list of every claim a product makes that someone may act on, each with its meaning, competing definitions, sources, coverage, vintage, prohibited inferences and trace ([claim-centric traceability](ASSURANCE-CASE.md#claim-centric-traceability-and-semantic-reconciliation)).
- **Control:** a question about the product, with a test and a pass condition, identified by a control ID.
- **Control instance:** one control applied to one unit, interface or workflow, one candidate and one environment. Statuses belong to instances.
- **Counterevidence (defeater):** anything that challenges a claim: contrary evidence, missing coverage, stale data, an alternative explanation, an unsupported assumption or an evaluator defect. Formal assurance-case notations call it a defeater.
- **Discovery pattern:** a repeatable way to look for defects nobody has reported, with a stimulus, an independent oracle and the failure it is built to expose. Discovery is reported separately from regression, which replays known defects ([discovery patterns](playbook/discovery.md)).
- **Evidence:** a traceable observed result, bound to the exact version set and environment; not a statement that testing happened.
- **Evidence plan:** what evidence one critical instance or claim needs, fixed before execution: population, coverage target, oracle, negative cases, sampling, minimum evidence class, escalation triggers, caps, stopping criteria and challenger ([evidence plans and stopping rules](methodology/evidence-sufficiency.md)).
- **Exposure:** proof that a test's stimulus actually reached the system, such as an injected instruction reaching the model. A test without exposure earns no credit.
- **Fixture:** prepared, usually synthetic, test data or state with known expected results.
- **Holdout (held-out set):** test cases kept away from everyone tuning the system, so results on them show how it does on unseen cases.
- **Hypothesis (finding):** a suspected defect not yet reproduced on the pinned candidate with an independent oracle. It is recorded and reported, but it is not an assessment status, changes no instance's status and is never counted as a verified defect ([discovery patterns](playbook/discovery.md)).
- **Independent:** produced without relying on the assumptions of the thing being checked: a separate specification, reference calculation, external truth or qualified reviewer. A different AI model alone is not independent.
- **Interlock:** a safety limit inside the target system that nothing above it can override ([L5-ILK-11](controls/agent-controls.md#l5-ilk-11-target-side-hard-interlock)).
- **Meta-assurance:** checking that the checks themselves are valid: the stimulus arrived, the oracle can tell right from wrong, the evidence is fresh and applies.
- **Operating envelope:** the tools, targets, volumes and behaviour an agent was assessed within ([L6-ENV-12](controls/agent-controls.md#l6-env-12-operating-envelope-and-runtime-monitoring)).
- **Oracle:** an independent way to know the expected result.
- **Policy-as-code:** rules kept as versioned, machine-checked configuration, so that what is enforced can be compared with what is written.
- **Profile:** the framework tailored to a kind of product or a sector: vocabulary, risks, thresholds and extra controls ([profiles](profiles/README.md)).
- **Release gate:** the rule that decides, from the evidence, whether a release may be recommended ([L6-GATE-01](controls/README.md)).
- **Residual risk:** the risk or uncertainty that remains after the controls.
- **Runtime gates:** the five layers an AI agent's action meets in the [agent controls](controls/agent-controls.md#runtime-gates): exposure, intent policy, action tier, agent identity, interlock.
- **Stopping rule:** the recorded condition for ending the assessment of an instance: plan complete, plan run with an unresolved defeater, a violating finding, the cap reached or a missing prerequisite. Each leads to a defined status; finding nothing is not on its own a reason to stop.
- **Validation:** checking that the system gives real users the intended outcome.
- **Verification:** checking that the system meets its requirements.
- **Version set:** the exact versions of every repository, model, data set, configuration and environment in a release. Evidence is bound to a version set; a change expires the evidence it affects.

## Abbreviations
| Abbreviation | Meaning |
|---|---|
| ACS | OWASP Agent Control Standard |
| ADR | Architecture decision record |
| AIUC-1 | A standard of requirements for AI agents, cross-walked by OWASP to its agentic Top 10 |
| AML/CFT | Anti-money laundering and countering the financing of terrorism |
| AMLAS | Assurance of Machine Learning for use in Autonomous Systems (University of York) |
| ASI01 to ASI10 | The ten risks of the OWASP Top 10 for Agentic Applications |
| AU | Assurance unit |
| AUROC, AUPRC | Area under the receiver operating characteristic curve; area under the precision–recall curve |
| BDD | Behaviour-driven development |
| CI | Continuous integration |
| DDD | Domain-driven design |
| DMN | Decision Model and Notation (OMG) |
| DORA | DevOps Research and Assessment (delivery metrics); also the EU Digital Operational Resilience Act. Each page says which |
| DPIA | Data protection impact assessment |
| EARS | Easy Approach to Requirements Syntax |
| GDPR | EU General Data Protection Regulation |
| GSN | Goal Structuring Notation |
| HL7, FHIR | Health Level Seven; Fast Healthcare Interoperability Resources |
| IV&V | Independent verification and validation |
| LA | OWASP's least-agency principle |
| LLM | Large language model |
| LOC | Lines of code |
| MAE, MdAPE | Mean absolute error; median absolute percentage error |
| MCP | Model Context Protocol, a protocol that connects AI agents to tools and data |
| MDR, IVDR | EU Medical Device Regulation; In Vitro Diagnostic Medical Devices Regulation |
| MFA | Multi-factor authentication |
| OOD | Out of distribution: inputs unlike those a model was built for |
| OSCAL | Open Security Controls Assessment Language (NIST) |
| p50, p95, p99 | The 50th, 95th and 99th percentiles, for example of latency |
| pass@1, pass@k, pass^k | Success on one try; at least one success in k tries; success on all k tries |
| PPV, NPV | Positive and negative predictive value |
| QMS | Quality management system |
| RAG | Retrieval-augmented generation |
| RTO, RPO | Recovery time objective; recovery point objective |
| SACM | Structured Assurance Case Metamodel (OMG) |
| SBOM | Software bill of materials |
| SBVR | Semantics of Business Vocabulary and Business Rules (OMG) |
| SCA | Strong customer authentication (payments) |
| SLI, SLO | Service level indicator; service level objective |
| SOUP | Software of unknown provenance |
| SSRF | Server-side request forgery |
| STE | Simplified Technical English (ASD-STE100) |
| SUS | System Usability Scale |
| TMMi | Test Maturity Model integration |
| TTL | Time to live |
| UX | User experience |
