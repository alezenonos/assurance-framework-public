# The Assurance Framework Handbook
## Making software worth trusting
*Plain-English illustrated guide for leaders, product owners, engineers, risk teams and auditors. Draft v0.1, 30 November 2026.*

New to the framework? Start with [Assurance at a glance](at-a-glance.md), a five-minute visual introduction. This handbook is intended to be read in order. The [Technical Assurance Playbook](../playbook/README.md) contains the detailed procedures. The illustrations are standalone [SVG artwork](visuals/README.md); the accompanying prose and tables convey the same ideas without images.

### 1. Why assurance?
Software is becoming easier to create, but proving that it works is not getting easier at the same rate. An agent can produce convincing code, tests and a completion report in minutes. Those artifacts may all share the same mistaken assumption. Assurance asks a different question: what independent evidence justifies trusting this product for its intended purpose?

Verification asks whether we built the system according to its specifications. Validation asks whether those specifications and the resulting system actually meet people's needs. Assurance brings both together with risk, evidence and accountable decisions. It does not promise zero defects.

### 2. Three meanings of AI assurance
![Three assurance perspectives converge on product evidence](visuals/three-perspectives.svg)
The primary purpose is assurance of software in the agentic development era. AI-powered systems receive additional data/model/agent controls. AI auditors are optional helpers, not final decision makers. A banking system with no LLM is just as eligible as a chatbot.

### 3. Seven layers: what we check
![Seven assurance lenses and meta-assurance](visuals/seven-lenses.svg)
The lenses are complementary, not a compulsory waterfall. All relevant layers can be assessed throughout development.

| Level | Everyday question | Example |
|---|---|---|
| L0 | Did we agree on the rules? | Does balance mean available or booked? |
| L1 | Is it well built? | Does a feature depend on an undeclared package? |
| L2 | Does it do the right thing? | Does retrying a payment duplicate it? |
| L3 | Can the user achieve and understand the goal? | Can a person distinguish a warning from approval? |
| L4 | Is the information and intelligence trustworthy? | Is a prediction independently validated? |
| L5 | Will it work when things go wrong? | Can the service recover from an outage? |
| L6 | Can we keep proving it? | Does a new release invalidate earlier test evidence? |

### 4. Speak the same language first
A requirement such as "show the current value when available" leaves much open. Which date? Which entity? What is available? Define the terms in an approved glossary, use concise controlled language inspired by ASD-STE100, use structured requirements (EARS-style) and decision tables, then independent examples. Controlled language is not a substitute for deciding business policy.

![From intent to independent verification](visuals/meaning-to-test.svg)

### 5. The product is bigger than its repositories
An assurance unit is a coherent part of a product with a responsibility and contract. It may be a function, service, workflow or installed artifact. Divide by responsibility and risk, not random file or token counts.

![Assurance across units, contracts and user journeys](visuals/composition.svg)
Both repos can be green while the interface is broken. Use an assurance graph and verify each critical connection and end-to-end journey. Small products need only a few units; large products need a dependency graph, version vector and risk-based scope. Do not restructure a product just to make the auditor's context smaller.

### 6. What counts as evidence?
A control is a question with a test and an acceptance condition. An oracle is an independent way to know what should happen. An assurance case ties claims to arguments and actual evidence.

![Claim, argument, evidence and counterevidence](visuals/assurance-case.svg)
A screenshot is not a calculation check. A code review is not an installed-product test. A test count is not proof of correctness. A claim must be scoped and tied to the exact code, model, data, config and environment.

### 7. The test pyramid: start cheaply, escalate for evidence
![Pyramid of increasingly realistic tests](visuals/test-pyramid.svg)
Higher-fidelity evidence costs more and proves different claims. Test local deterministic logic before paying for model calls. For safety-critical or regulated systems, cheap tests cannot replace required actual integration, domain validation or formal review.

### 8. QA of an AI agent
![Agent QA checks actual outcome against independent oracle](visuals/agent-qa.svg)
Check intent, plan, tools, evidence, state, final answer, real outcome, safety, reliability, cost and usability. If the agent says it sent a payment or email, inspect actual state rather than believing its report. Use code for precise calculations and the model for interpretation. Enforce consequential action controls in the target system, not just prompt text. A 95% independent per-attempt success probability implies about 77.4% probability of five consecutive successes; assumptions matter and actual reliability must be measured.

### 9. Meta-assurance: can we trust the tests?
![Check test exposure, oracle validity and observed behaviour](visuals/meta-assurance.svg)
Take the oven assistant again. A test that hides an instruction in a recipe page earns no credit for resisting it unless it proves the assistant actually read that page. A status check that finds no heating oven because the device list came back empty has not shown that every oven is off. A release gate must test the firmware being shipped, not an earlier build. Test known-bad and known-good examples. Do not accept missing evidence as success.

### 10. Run an assessment
![Continuous risk-based assurance cycle](visuals/assessment-cycle.svg)
Use one reviewer or a team according to scale. Independent specialist auditors can work in parallel, but integration review must check the gaps between their pieces. A release is not approved by an average score. Failed, blocked or unassessed required critical claims remain blockers under approved policy. A risk exception is not a PASS and cannot waive law.

### 11. The same framework in three industries
| Question | Smart home | Banking | Healthcare |
|---|---|---|---|
| Agreed meaning | What may "preheat" do? | What is available balance? | What is an alert threshold? |
| Correct behaviour | Right oven, right temperature, automatic switch-off | No duplicate payment | Correct patient/unit/result |
| User outcome | Resident knows whether the oven is on | Customer understands fee and consent | Clinician interprets alert |
| Trustworthy intelligence | Assistant ignores instructions hidden in recipes | Independent credit/fraud validation if used | Clinical and subgroup evidence if used |
| Operation | Oven stays safe when the connection drops | Resilience and reconciliation | Safe downtime and alarm handling |
| Governance | Versioned app and firmware release evidence | Regulatory and risk review | QMS and safety/clinical review as applicable |

The core stays the same; the obligations, safety risks, oracles and approval authority change. The [regulated profiles](../profiles/regulated/README.md) explain the EU-first approach. Formal compliance, clinical approval or supervisory decisions are never implied by this framework.

### 12. Learn from failures
Common defect families include wrong entity, stale or mismatched dates, missing metadata, biased validation, incomplete streams, stale runtime and ineffective evaluators. Open and closed issues, agent instructions, YAML rules and incident records are learning sources. Closed does not prove fixed. AI-assisted does not prove AI caused the defect. Convert a failure into a reusable control and independently tested regression rather than merely another instruction.

### 13. Start small and grow
For a small product, use a short scope, a few critical risks, independent tests and a concise assurance case. For a large regulated product, use federated units, formal obligations, documented ownership, independent validation, controlled evidence and ongoing monitoring. Use your approved delivery workflow for implementation and this framework for independent assessment. Do not buy or build orchestration before learning which checks work.

The handbook describes a methodology in development, not an implemented assurance platform.

### Glossary
- **Control:** a specific requirement for assurance and how to verify it.
- **Oracle:** independent reference for expected results.
- **Evidence:** traceable observed result, not a claim that testing happened.
- **Assurance unit:** a coherent bounded scope.
- **Assurance graph:** units and their dependencies.
- **Assurance case:** claims, arguments, evidence, assumptions and counterevidence.
- **Meta-assurance:** checking whether verification itself is valid.
- **Release gate:** rule determining whether required evidence supports release.
- **Residual risk:** uncertainty or risk remaining after controls.
- **Critical:** a control instance whose wrong result could cause any of: lost money, harm to safety, a privacy or security breach, a broken legal obligation, an irreversible action, or corrupted data others rely on. Critical failures block release.
- **Baseline:** the controls an assessment must plan at each risk tier, from a short list for personal projects (R1) to every control (R4). See the [baseline by risk tier](../methodology/baselines.md).
- **Adoption baseline:** the first assessment of a product that is already live. Releases carry on meanwhile, labelled "not yet assessed under the framework".
### Continue reading
[Your first assessment: a practical walkthrough](first-assessment.md) shows how a single requirement becomes an evidence-backed decision. The [adoption guide](../methodology/adoption.md) explains what to produce; the [decision policy](../methodology/decision-policy.md) defines risk tiers, statuses and blockers. See the [research agenda](../RESEARCH-AGENDA.md) for proposed validation work.
