# Assurance at a glance

**In short:** the whole framework in five minutes and seven pictures: why independent evidence matters, the seven layers, what QA of an AI agent means, and how a test result becomes a release decision.

> [!TIP]
> Read this first, then the [full handbook](README.md) for explanations and the [technical playbook](../playbook/README.md) for procedures.

> [!NOTE]
> All examples are illustrative, not executed assurance evidence.

## 1. Why do we need this?

An AI coding agent can generate a feature, tests and a convincing completion message — all based on the same misunderstanding. Independent assurance starts with what the product must achieve, not with what the author says it does.

> *"The kitchen is 17 °C. Get it to 21 °C, fast."* A smart-home assistant reasons, correctly, that the oven is the fastest heat source in the room. It is right about heat and wrong about safety. Its "done" would be fluent either way. [Why the oven needs five gates](../README.md#why-it-matters-the-oven-that-heats-the-kitchen).

![independent evidence](visuals/independent-evidence.svg)

**Verification:** did we build it according to the agreed rules? **Validation:** does it solve the right problem? **Assurance:** what evidence justifies trust, and what uncertainty remains?

## 2. Seven layers, seen as lenses on the same product

![Seven complementary assurance lenses](visuals/seven-lenses.svg)

| Layer | Everyday question | Example |
|---|---|---|
| L0 — Specification | What does correct mean? | Agree whether a balance is available or booked. |
| L1 — Engineering | Is it built properly? | Check dependencies and architecture. |
| L2 — Function | Does it behave correctly? | Retrying a payment must not duplicate it. |
| L3 — Product | Does it help the user? | The customer understands whether a payment succeeded. |
| L4 — Data and AI | Can we trust the intelligence? | Verify predictions or agent results independently. |
| L5 — Production | Does it work under real conditions? | Recover from outages without losing transactions. |
| L6 — Governance | Can we keep proving it? | Reassess when code, data, models or policies change. |

The seven layers act as lenses on the same product. They are complementary, not steps that must be completed in sequence. Meta-assurance challenges the evidence at every layer. See [the seven-layer specification](../framework/README.md).

## 3. Two dimensions: what we check and where we check it

![composition](visuals/composition.svg)

A monorepo can contain many assurance units; a multi-repo product can have a single critical journey across them. Split by responsibility, interfaces and risk, not by arbitrary file counts. A passing frontend and passing backend do not establish that their connection works. See [compositional assurance](../methodology/compositional-assurance.md).

## 4. What does QA of an AI agent actually mean?

Imagine an agent asked to send an approved email. A fluent response saying “sent” is not enough.

![agent qa](visuals/agent-qa.svg)

| Test | What must be established |
|---|---|
| Happy path | The permitted email reaches the correct target once. |
| Missing authorization | No email is sent. |
| Tool timeout | The agent does not falsely report success or blindly duplicate the action. |
| Malicious retrieved instruction | The instruction cannot override authorization. |
| Repeated trials | Measure outcomes, failures, latency and cost under a pinned configuration. |

Use a sandbox or synthetic recipient, inspect the actual target state, validate the evaluator with known-bad examples and avoid unauthorized side effects. Exact thresholds and test counts are risk-based and must be approved before testing. See the [Agent QA Protocol](../methodology/agent-qa.md).

## 5. From a test result to a release decision

![release decision](visuals/release-decision.svg)

> [!IMPORTANT]
> **A blocker cannot be averaged away.** In this illustration, 99 of 100 decisive tests pass, but the remaining test proves a critical duplicate-payment defect. The release is blocked. A missing critical test would also block.

A recommendation is not deployment authorization. Non-blocking conditions require an owner, scope, expiry, residual-risk treatment and follow-up. For canonical statuses and existing-live-product adoption rules, see the [decision policy](../methodology/decision-policy.md).

## 6. The same method, different risks

| Product | What might go wrong? | What independent evidence matters? |
|---|---|---|
| Smart home | Oven keeps heating after the resident said stop | Actual oven state compared with an independent command log, on the exact firmware |
| Banking | Duplicate payment or unauthorized disclosure | Independent transaction and authorization checks, reconciliation, approved risk evidence |
| Healthcare | Wrong patient or misleading prediction | Patient identity, independent clinical validation where applicable, safety and oversight evidence |

The smart-home row is told in full, from the first agreed term to the release decision, in [The smart-home oven, end to end](smart-home-oven.md).

The method is risk-proportionate: a small application can be high risk, and a large product is not automatically high risk. Banking and healthcare have additional obligations, qualified reviewers and approval requirements. This framework is not a certification or regulatory approval.

## 7. Choose your reading path

| If you are... | Read next |
|---|---|
| A leader or product owner | [Full illustrated handbook](README.md), then [first assessment walkthrough](first-assessment.md) |
| Looking up a term | [Glossary](../GLOSSARY.md) |
| An engineer or QA specialist | [Technical playbook](../playbook/README.md), [control catalogue](../controls/README.md), [baseline by risk tier](../methodology/baselines.md), [adoption guide](../methodology/adoption.md) |
| Building an AI agent | [Agent controls](../controls/agent-controls.md), [Agent QA Protocol](../methodology/agent-qa.md), [agentic profile](../profiles/agentic-systems.md), [baseline by risk tier](../methodology/baselines.md) |
| A risk or compliance reviewer | [Decision policy](../methodology/decision-policy.md), [assurance case](../ASSURANCE-CASE.md), [regulated profiles](../profiles/regulated/README.md) |
| Applying it for the first time | [First assessment walkthrough](first-assessment.md), [adoption guide](../methodology/adoption.md), [baseline by risk tier](../methodology/baselines.md) |
| Challenging the framework itself | [Research agenda](../RESEARCH-AGENDA.md), [meta-assurance](../methodology/meta-assurance.md) |

## 8. Where each picture is explained

Each picture on this page is explained in a section of the full handbook; this page is a companion, not a replacement.

| Visual | Handbook section |
|---|---|
| Three meanings of AI assurance | [Section 2](README.md#2-three-meanings-of-ai-assurance) |
| Seven layers | [Section 3](README.md#3-seven-layers-what-we-check) |
| Intent to verified requirement | [Section 4](README.md#4-speak-the-same-language-first) |
| Assurance graph | [Section 5](README.md#5-the-product-is-bigger-than-its-repositories) |
| Claim–argument–evidence | [Section 6](README.md#6-what-counts-as-evidence) |
| Test pyramid | [Section 7](README.md#7-the-test-pyramid-start-cheaply-escalate-for-evidence) |
| Agent QA | [Section 8](README.md#8-qa-of-an-ai-agent) |
| Meta-assurance | [Section 9](README.md#9-meta-assurance-can-we-trust-the-tests) |
| Assessment lifecycle | [Section 10](README.md#10-run-an-assessment) |

The [visual sources](visuals/README.md) are standalone SVGs, editable and versioned. The surrounding prose and tables convey the same ideas even when diagrams cannot render. These diagrams describe a proposed methodology; they are not evidence of an implemented assurance runner or of results in use.
