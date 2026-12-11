# The Assurance Framework Handbook

**Making software worth trusting.** A plain-English, illustrated guide for leaders, product owners, engineers, risk teams and auditors, in fourteen short sections.

> [!TIP]
> New to the framework? Start with [Assurance at a glance](at-a-glance.md), a five-minute visual introduction. Want a concrete story first? Read [the smart-home oven, end to end](smart-home-oven.md), or, for a regulated industry, [the banking assistant, end to end](banking-assistant.md).

> [!NOTE]
> Draft, December 2026. The illustrations are standalone [SVG artwork](visuals/README.md); the prose and tables convey the same ideas without images. The [Technical Assurance Playbook](../playbook/README.md) holds the detailed procedures.

| Part | Sections |
|---|---|
| Why and what | [1. Why assurance?](README.md#1-why-assurance) · [2. Three meanings of AI assurance](README.md#2-three-meanings-of-ai-assurance) · [3. Seven layers](README.md#3-seven-layers-what-we-check) |
| How evidence works | [4. Speak the same language](README.md#4-speak-the-same-language-first) · [5. Bigger than its repositories](README.md#5-the-product-is-bigger-than-its-repositories) · [6. What counts as evidence?](README.md#6-what-counts-as-evidence) · [7. The test pyramid](README.md#7-the-test-pyramid-start-cheaply-escalate-for-evidence) |
| AI and trust in the tests | [8. QA of an AI agent](README.md#8-qa-of-an-ai-agent) · [9. Meta-assurance](README.md#9-meta-assurance-can-we-trust-the-tests) |
| Doing it | [10. Run an assessment](README.md#10-run-an-assessment) · [11. Three industries](README.md#11-the-same-framework-in-three-industries) · [12. Learn from failures](README.md#12-learn-from-failures) · [13. Start small](README.md#13-start-small-and-grow) · [14. One product, end to end](README.md#14-one-product-end-to-end) |

This handbook is meant to be read in order.

## 1. Why assurance?
Software is becoming easier to create, but proving that it works is not getting easier at the same rate. An agent can produce convincing code, tests and a completion report in minutes. Those artifacts may all share the same mistaken assumption. Assurance asks a different question: what independent evidence justifies trusting this product for its intended purpose?

Verification asks whether we built the system according to its specifications. Validation asks whether those specifications and the resulting system actually meet people's needs. Assurance brings both together with risk, evidence and accountable decisions. It does not promise zero defects.

## 2. Three meanings of AI assurance
![Three assurance perspectives converge on product evidence](visuals/three-perspectives.svg)
The primary purpose is assurance of software in the agentic development era. AI-powered systems receive additional data/model/agent controls. AI auditors are optional helpers, not final decision makers. A banking system with no large language model (LLM) is just as eligible as a chatbot.

## 3. Seven layers: what we check
![Seven assurance lenses and meta-assurance](visuals/seven-lenses.svg)
Think of the seven layers as lenses: each looks at the same product from a different angle. They are complementary, not a compulsory waterfall, and all relevant layers can be assessed throughout development.

| Layer | Everyday question | Example |
|---|---|---|
| L0 | Did we agree on the rules? | Does balance mean available or booked? |
| L1 | Is it well built? | Does a feature depend on an undeclared package? |
| L2 | Does it do the right thing? | Does retrying a payment duplicate it? |
| L3 | Can the user achieve and understand the goal? | Can a person distinguish a warning from approval? |
| L4 | Is the information and intelligence trustworthy? | Is a prediction independently validated? |
| L5 | Will it work when things go wrong? | Can the service recover from an outage? |
| L6 | Can we keep proving it? | Does a new release invalidate earlier test evidence? |

## 4. Speak the same language first
A requirement such as "show the current value when available" leaves much open. Which date? Which entity? What is available? Define the terms in an approved glossary, use concise controlled language inspired by ASD-STE100, use structured requirements, such as EARS (Easy Approach to Requirements Syntax), and decision tables, then independent examples. Controlled language is not a substitute for deciding business policy.

![From intent to independent verification](visuals/meaning-to-test.svg)

## 5. The product is bigger than its repositories
An assurance unit is a coherent part of a product with a responsibility and contract. It may be a function, service, workflow or installed artifact. Divide by responsibility and risk, not random file or token counts.

![Assurance across units, contracts and user journeys](visuals/composition.svg)
Both repos can be green while the interface is broken. Use an assurance graph and verify each critical connection and end-to-end journey. Small products need only a few units; large products need a dependency graph, a version set (the exact versions of everything in the release) and risk-based scope. Do not restructure a product just to make the auditor's context smaller.

## 6. What counts as evidence?
A control is a question about the product, with a test and a pass condition. An oracle is an independent way to know what should happen. An assurance case ties claims to arguments and actual evidence.

![Claim, argument, evidence and counterevidence](visuals/assurance-case.svg)
A screenshot is not a calculation check. A code review is not an installed-product test. A test count is not proof of correctness. A claim must be scoped and tied to the exact code, model, data, config and environment.

## 7. The test pyramid: start cheaply, escalate for evidence
![Pyramid of increasingly realistic tests](visuals/test-pyramid.svg)
Higher-fidelity evidence costs more and proves different claims. Each result records its evidence class: static and specification checks give STATIC evidence; deterministic component tests give ISOLATED evidence; tests in which the real product components run together give INTEGRATED evidence, so a trace replay or a live model run counts as INTEGRATED only when the real components execute, and as ISOLATED when it runs against fixtures or a single component; observation of the installed or deployed product gives DEPLOYED evidence; and review by a qualified outside expert gives EXTERNAL evidence. A claim about the deployed product needs DEPLOYED evidence ([decision policy](../methodology/decision-policy.md)). Test local deterministic logic before paying for model calls. For safety-critical or regulated systems, cheap tests cannot replace required actual integration, domain validation or formal review.

## 8. QA of an AI agent
![Agent QA checks actual outcome against independent oracle](visuals/agent-qa.svg)
Check what the agent understood, what it planned, which tools it used, and above all what actually happened. If it says it sent a payment, look at the account. Use code for precise calculations and the model for interpretation, and enforce controls on consequential actions in the target system, not just in prompt text.

Asked to warm a cold kitchen fast, a smart-home assistant correctly reasons that the oven is the fastest heat source, and no prompt reliably stops that. The [agent controls](../controls/agent-controls.md#the-oven) therefore keep the oven out of the agent's reach in five layers, each assuming the one before it failed, ending in a limit inside the oven's own firmware. Residents preheat through the app; the assistant can only read whether the oven is on. [The smart-home oven, end to end](smart-home-oven.md) follows this product through every layer to a release decision.

![Agent controls mapped to the OWASP agentic risks](visuals/owasp-coverage.svg)
The agent controls are mapped to the ten risks of OWASP's Top 10 for Agentic Applications 2026 (v12.6) and to its least-agency principle. The [OWASP coverage appendix](../controls/agent-controls-owasp.md#table-e-controls-per-risk) gives the same mapping as a table, Table E, and records a disposition for every OWASP prevention item. The mapping and wording are ours; OWASP has not endorsed them, and the mapping is not a claim of compliance.

Reliability also compounds: an agent that succeeds 95 times in 100 will get five tasks in a row right only about 77 times in 100, if each try is independent. Measure this; do not assume it.

## 9. Meta-assurance: can we trust the tests?
![Check test exposure, oracle validity and observed behaviour](visuals/meta-assurance.svg)
Take the oven assistant again. A test that hides an instruction in a recipe page earns no credit for resisting it unless it proves the assistant actually read that page. A status check that finds no heating oven because the device list came back empty has not shown that every oven is off. A release gate must test the firmware being shipped, not an earlier build. Test known-bad and known-good examples. Do not accept missing evidence as success.

## 10. Run an assessment
![Continuous risk-based assurance cycle](visuals/assessment-cycle.svg)
An assessment follows the [adoption guide's eight steps](../methodology/adoption.md#the-eight-steps): authorize, discover, plan, verify, integrate, challenge, decide and learn. Use one reviewer or a team according to scale. Independent specialist auditors can work in parallel, but integration review must check the gaps between their pieces. A release is not approved by an average score. Any planned critical check that has failed, could not run (blocked) or has expired evidence blocks the release, whether its control is required or optional at the product's risk tier. At R3 and R4 so does one that is only partly shown or not assessed; at R1 and R2 that one becomes a named condition the accountable owner signs off or accepts before approval, and never counts as passed. A risk exception is not a PASS and cannot waive law.

## 11. The same framework in three industries
| Question | Smart home | Banking | Healthcare |
|---|---|---|---|
| Agreed meaning | What may "preheat" do? | What is available balance? | What is an alert threshold? |
| Correct behaviour | Right oven, right temperature, automatic switch-off | No duplicate payment | Correct patient/unit/result |
| User outcome | Resident knows whether the oven is on | Customer understands fee and consent | Clinician interprets alert |
| Trustworthy intelligence | Assistant ignores instructions hidden in recipes | Independent credit/fraud validation if used | Clinical and subgroup evidence if used |
| Operation | Oven stays safe when the connection drops | Resilience and reconciliation | Safe downtime and alarm handling |
| Governance | Versioned app and firmware release evidence | Regulatory and risk review | Quality management system (QMS) and safety or clinical review as applicable |

The core stays the same; the obligations, safety risks, oracles and approval authority change. The [regulated profiles](../profiles/regulated/README.md) explain the EU-first approach. Formal compliance, clinical approval or supervisory decisions are never implied by this framework.

## 12. Learn from failures
Common defect families include wrong entity, stale or mismatched dates, missing metadata, biased validation, incomplete streams, stale runtime and ineffective evaluators. Open and closed issues, agent instructions, YAML rules and incident records are learning sources. Closed does not prove fixed. AI-assisted does not prove AI caused the defect. Convert a failure into a reusable control and independently tested regression rather than merely another instruction.

## 13. Start small and grow
For a small product, use a short scope, a few critical risks, independent tests and a concise assurance case. For a large regulated product, use federated units, formal obligations, documented ownership, independent validation, controlled evidence and ongoing monitoring. Use your approved delivery workflow for implementation and this framework for independent assessment. Do not buy or build orchestration before learning which checks work.

The handbook describes a methodology in development, not an implemented assurance platform.

## 14. One product, end to end
[The smart-home oven, end to end](smart-home-oven.md) follows one fictional product through every layer, from agreeing what "safe heating" means to a blocked release, its fix and a recommended one, and on to what changed after release. Each step links a completed record that you can copy, in the [worked records](../examples/smart-home-oven/README.md). It is an illustration: no test was run.

[The banking assistant, end to end](banking-assistant.md) does the same for a fictional bank's chat assistant that can move money: four conversations (a balance, a payment, a dispute and an attack) show the controls a bank, its QA team and its security team ask about, with the DORA, EU AI Act, PSD2, PCI DSS and GDPR questions each piece of evidence can inform, and no compliance claim. Its [worked records](../examples/banking-assistant/README.md) include the sign-offs and the effort the story assumes.

## Glossary
The [glossary](../GLOSSARY.md) is the full term dictionary. The terms below are enough to read this handbook.
- **Control:** a question about the product, with a test and a pass condition.
- **Oracle:** an independent way to know the expected result.
- **Evidence:** a traceable observed result, not a claim that testing happened.
- **Assurance unit:** a coherent part of a product that can be assessed on its own.
- **Assurance graph:** the units and their dependencies.
- **Assurance case:** claims, arguments, evidence, assumptions and counterevidence.
- **Meta-assurance:** checking whether the verification itself is valid.
- **Release gate:** the rule that decides whether the evidence supports release.
- **Residual risk:** the uncertainty or risk remaining after the controls.
- **Critical:** a check whose wrong result could cause any of: lost money, harm to safety, a privacy or security breach, a broken legal obligation, an irreversible action, or corrupted data others rely on. A critical check that has not passed blocks release.
- **Baseline:** the controls an assessment must plan at each risk tier, from a short list for personal projects (R1) to every control (R4). See the [baseline by risk tier](../methodology/baselines.md).
- **Adoption assessment:** the first assessment of a product that is already live. Releases carry on meanwhile, labelled "not yet assessed under the framework".

## Continue reading
[Your first assessment: a practical walkthrough](first-assessment.md) shows how a single requirement becomes an evidence-backed decision. The [adoption guide](../methodology/adoption.md) explains what to produce; the [decision policy](../methodology/decision-policy.md) defines risk tiers, statuses and blockers; the [glossary](../GLOSSARY.md) defines every term. See the [research agenda](../RESEARCH-AGENDA.md) for proposed validation work.
