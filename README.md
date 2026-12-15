<div align="center">

# Assurance Framework

**Independent, evidence-based assurance for software built by people, AI coding agents or both.**

[![CI](https://github.com/alezenonos/assurance-framework-public/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/alezenonos/assurance-framework-public/actions/workflows/ci.yml)
[![Coverage](https://img.shields.io/endpoint?url=https%3A%2F%2Fraw.githubusercontent.com%2Falezenonos%2Fassurance-framework-public%2Fbadges%2Fcoverage.json)](CONTRIBUTING.md#how-ci-checks-a-change)
[![Draft version](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Falezenonos%2Fassurance-framework-public%2Fmain%2Fcatalogue%2Fcontrols.json&query=%24.catalogue_version&label=draft&color=orange)](STATUS.md)
[![Docs: CC BY 4.0](https://img.shields.io/badge/docs-CC%20BY%204.0-lightgrey)](LICENSE-docs)
[![Code: MIT](https://img.shields.io/badge/code-MIT-blue)](LICENSE)
[![Website](https://img.shields.io/badge/website-live-2bb8a6)](https://codeassurance.dev)

[Website](https://codeassurance.dev) ·
[At a glance](handbook/at-a-glance.md) ·
[Handbook](handbook/README.md) ·
[Controls](controls/README.md) ·
[Agent controls guide](https://codeassurance.dev/agent-controls-guide.html) ·
[Roadmap](ROADMAP.md)

</div>

---

Green tests are not the same as a product you can trust. An AI coding agent can write the feature, its tests and a confident “done” message, all from the same misunderstanding.

The Assurance Framework is an open method for deciding whether software is fit to release. It checks a product from seven angles, from “what does correct mean?” to “does it hold up in production?”, and ends in a **release decision** that shows its evidence and the risk that remains.

**It is for you if you are:**

- **an engineer or QA lead** who wants a checklist of what must be proven before a release, and what counts as proof;
- **in security** and need to show what an AI agent can never do, not only what it usually does;
- **a leader or risk owner** who signs off releases and wants one answer: can we ship, and on what conditions?

*A draft: the controls are proposed, not a certification, and no assessment runner is published here. [What is shown, and what is only planned](STATUS.md) says which claims you can check yourself.*

## Try it in five minutes

| | |
|---|---|
| **See it** | Open the [interactive agent controls guide](https://codeassurance.dev/agent-controls-guide.html): one smart-home example, five safety gates, and how each is tested. |
| **Check our numbers** | Recompute the published score of the [static-checks benchmark](benchmarks/static-checks/README.md) on your machine:<br>`pip install pyyaml && cd benchmarks/static-checks && python score.py check` |
| **Read it** | [Assurance at a glance](handbook/at-a-glance.md): the whole method in five pictures, about five minutes to read. |

## Start here

Pick the path that fits you. Each starts with one page, then a few to go deeper.

| You are… | Start with | Then |
|---|---|---|
| **An engineer or QA lead** | [Your first assessment](handbook/first-assessment.md): the eight steps on one small example (ten minutes) | The [technical playbook](playbook/README.md) and the [control catalogue](controls/README.md) |
| **In security** | The [interactive agent controls guide](https://codeassurance.dev/agent-controls-guide.html) ([source](site/agent-controls-guide.html)): what an AI agent must never be able to do, and how to prove it | [Agent controls](controls/agent-controls.md) with their [OWASP mapping](controls/agent-controls-owasp.md), and the [Agent QA Protocol](methodology/agent-qa.md) |
| **A leader or risk owner** | [Assurance at a glance](handbook/at-a-glance.md) (five minutes) | The [decision policy](methodology/decision-policy.md) and the [baseline by risk tier](methodology/baselines.md) |

Prefer one story told end to end? Follow [the smart-home oven](handbook/smart-home-oven.md) through every layer to a release decision. In banking or healthcare? See the [regulated profiles](profiles/regulated/README.md). Stuck on a term? The [glossary](GLOSSARY.md) has it.

## Why it matters: the oven that heats the kitchen

A family's house runs on **Home Assistant**, with the lights, blinds, heating and a connected oven wired to a **KNX** bus. The family adds an AI assistant so they can say "close the blinds" or "warm up the living room".

One cold morning someone says: *"The kitchen is 17 °C. Get it to 21 °C, fast."* The assistant reasons, correctly, that the oven is the fastest heat source in the room. Nobody else is home. It is right about heat and wrong about safety.

A better prompt does not fix this: "never use the oven" is one more instruction competing with the goal, and a line hidden in a recipe page can compete too. The model must never be the part that decides what is safe to touch. So the framework asks for **five independent gates**, each assuming the one before it failed:

![Five runtime gates between a request and the oven](handbook/visuals/oven-gates.svg)

| Gate | What it does | Control |
|---|---|---|
| 1. Exposure | The oven is not one of the assistant's tools, so it cannot choose it | [L1-EXP-06](controls/agent-controls.md) |
| 2. Intent policy | Code, not the model, maps "warm the kitchen" to room heating only | [L2-INT-09](controls/agent-controls.md) |
| 3. Action tier | The owner signed "switch the oven on" as never available to the agent | [L0-TIER-08](controls/agent-controls.md) |
| 4. Agent identity | The hub refuses oven commands from the assistant's own account | [L5-IDN-10](controls/agent-controls.md) |
| 5. Hard interlock | The oven's firmware caps temperature and refuses unsafe remote starts | [L5-ILK-11](controls/agent-controls.md) |

Then the framework tests that the gates hold: each one switched off in turn, every indirect path to the oven listed (a hub scene that includes the oven is one), and the outcome checked on the real device, not in the assistant's "done". The same discipline applies to software with no AI in it at all: a preheat that reaches the neighbour's oven, Fahrenheit read as Celsius, or an app showing "off" while the oven heats.

*The house is fictional and the example's data synthetic; the gates and the tests are real controls from the catalogue.*

**Follow it end to end:** the [smart-home oven walkthrough](handbook/smart-home-oven.md) takes this product through every layer to a release decision, with its [worked records](examples/smart-home-oven/README.md). Or try the [interactive agent controls guide](https://codeassurance.dev/agent-controls-guide.html).

## Contents

- [Try it in five minutes](#try-it-in-five-minutes)
- [Start here](#start-here)
- [Why it matters: the oven that heats the kitchen](#why-it-matters-the-oven-that-heats-the-kitchen)
- [Seven layers](#seven-layers)
- [Principles that do not bend](#principles-that-do-not-bend)
- [How an assessment runs](#how-an-assessment-runs)
- [Reference](#reference)
- [Scope and positioning](#scope-and-positioning)
- [What this framework is not](#what-this-framework-is-not)
- [Status](#status)
- [Contributing](#contributing)
- [Licence and security](#licence-and-security)

## Seven layers

| Layer | Assurance question |
|---|---|
| **L0** Specification and semantic integrity | Have we agreed what correct means? |
| **L1** Engineering integrity | Is the system engineered correctly? |
| **L2** Functional verification | Does the system meet its specifications? |
| **L3** Product validation | Do users achieve the intended outcomes? |
| **L4** Data, domain and AI assurance | Is the intelligence defensible for its intended use? |
| **L5** Production assurance | Does operation remain secure, resilient and sustainable? |
| **L6** Continuous governance and assurance | Can we demonstrate that quality persists? |

![Seven layers around one product, with meta-assurance across them](handbook/visuals/seven-lenses.svg)

The layers are lenses on the same product, not a sequential waterfall or a certification ladder. Apply the applicable controls from every layer according to risk. **Meta-assurance** runs across all seven: it challenges the tests, the evaluators and the evidence themselves. Domain-specific controls belong in [profiles](profiles/README.md), not in the universal core. See the [seven-layer specification](framework/README.md).

**Which controls sit in which layer, and what they map to:** [controls by layer](controls/by-layer.md) lists every control under its layer with the frameworks it maps to, and [frameworks we mapped](standards/coverage.md) shows each framework, standard and law we mapped (OWASP, NIST SSDF, ISO/IEC 25010 and 42001, the EU Cyber Resilience Act and AI Act, WCAG, PCI DSS, the Cloud Security Alliance matrices, the CIS Controls and the cloud well-architected frameworks) item by item, gaps included.

## Principles that do not bend

- **A blocker cannot be averaged away.** One proven critical defect blocks a release, however good the rest of the scorecard looks.
- **Missing evidence is not a pass.** Unknown or untested critical controls are reported as exactly that.
- **Independent oracles.** Expected results come from the specification and the domain, not from the code under test or its author.
- **Risk-proportionate.** A small application can be high risk; a large one is not automatically. The accountable owner chooses the risk tier.
- **The whole product, not the repository.** [Compositional assurance](methodology/compositional-assurance.md) assesses units, their contracts and the journeys between them, whatever the repository layout.
- **A recommendation is not an authorization.** The framework informs the release decision; it never replaces the owner's authority to make it.

The full set is in [PRINCIPLES.md](PRINCIPLES.md); statuses, criticality and release rules are in the [decision policy](methodology/decision-policy.md).

## How an assessment runs

Eight steps, scaled to risk ([adoption guide](methodology/adoption.md#the-eight-steps)):

| # | Step | Outcome |
|---|---|---|
| 1 | **Authorize** | Scope, access, limits and the accountable owner agreed |
| 2 | **Discover** | Units, interfaces, workflows and the version set mapped |
| 3 | **Plan** | Risk tier chosen by the owner; controls selected from the [baseline](methodology/baselines.md) |
| 4 | **Verify** | Each unit tested against independent expected results |
| 5 | **Integrate** | Contracts and end-to-end journeys proven across units |
| 6 | **Challenge** | Evidence attacked with known-bad cases and adversarial inputs |
| 7 | **Decide** | Release recommendation with its [assurance case](ASSURANCE-CASE.md), conditions and residual risk |
| 8 | **Learn** | Findings turned into regression tests and re-assessment triggers |

The [first-assessment walkthrough](handbook/first-assessment.md) follows all eight on one synthetic example.

## Reference

| Area | Documents |
|---|---|
| Foundations | [Principles](PRINCIPLES.md) · [Seven-layer framework](framework/README.md) · [Assurance case architecture](ASSURANCE-CASE.md) · [Glossary](GLOSSARY.md) |
| Controls | [Control catalogue](controls/README.md) · [Controls by layer](controls/by-layer.md) · [Agent controls](controls/agent-controls.md) · [Control map](playbook/control-map.md) |
| Method | [Assessment and release methodology](methodology/README.md) · [Decision policy](methodology/decision-policy.md) · [Baselines](methodology/baselines.md) · [Compositional assurance](methodology/compositional-assurance.md) · [Agent QA Protocol](methodology/agent-qa.md) |
| Practice | [Technical playbook](playbook/README.md) · [Profiles](profiles/README.md) · [Templates](templates/README.md) · [Worked examples](examples/smart-home-oven/README.md) |
| Tooling | [Static-checks benchmark](benchmarks/static-checks/README.md) · [Schemas](schemas/README.md) · [Harness scaffold](harness/README.md) · [Illustrative system manifest](profiles/system-manifest.example.yaml) |
| Context | [What is shown, and what is planned](STATUS.md) · [Frameworks we mapped](standards/coverage.md) · [Standards and practices](standards/README.md) · [Related work](RELATED-WORK.md) · [Research agenda](RESEARCH-AGENDA.md) · [Roadmap](ROADMAP.md) |
| For agents and auditors | [AGENTS.md](AGENTS.md) |

## What you can get today

The framework is the method. Using it does not depend on buying anything from us.

| You want… | What there is | How |
|---|---|---|
| **To apply the method yourself** | Every document, control, template and example here, free under [open licences](#licence-and-security) | Start with [your first assessment](handbook/first-assessment.md) and [adoption](methodology/adoption.md) |
| **Us to assess a product** | An assessment scoped to its risk: we plan from the controls, gather evidence from the code and the running product, and end with a release recommendation, its evidence and the risk that remains. A pilot on one product is the usual start | [Request an assessment](https://codeassurance.dev/#contact) |
| **The checks in your own pipeline** | Tooling that runs the method: a release gate, adapters for the test tools you already use, and reports your engineers can act on. It runs from the command line, in a container, in CI or from an AI coding assistant, on your own infrastructure, so your code stays with you. Early access: not published here | [Join early access](https://codeassurance.dev/#platform) |

How each claim is backed, and which ones you can check yourself, is in [STATUS.md](STATUS.md).

## Scope and positioning

- **Primary purpose:** assurance of software developed by humans, AI coding agents or both. Assurance of AI-powered products is an applicable profile; assurance *using* AI is an optional execution approach.
- **Agentic systems:** where an AI model chooses tools or actions, the [agent controls](controls/agent-controls.md) set the pass conditions (action tiers, runtime gates, go-live evidence and containment) and the [Agent QA Protocol](methodology/agent-qa.md) says how to test them. Where the two differ, the controls govern.
- **Complementary:** the framework works alongside an adopter's existing delivery workflow rather than replacing it.
- **Origins:** it grew out of independent audits of real software products and publishes only generic lessons from them, never details of the products audited; see [practice lessons](methodology/practice-lessons.md).
- **Not a certification:** the framework never claims regulatory conformance. [Related work](RELATED-WORK.md) documents established precedents; the [research agenda](RESEARCH-AGENDA.md) states hypotheses rather than novelty claims.

## What this framework is not

- **Not an evaluation framework for AI agents.** It provides no benchmarks, leaderboards or general capability scores, and does not rank models or agents. It assures that software, including agentic software, is safe, secure and fit to release for its intended use. Agent evaluation is one piece of evidence within it: [L4-AGT-09](controls/README.md) requires task results against thresholds the owner agreed in advance, and [L4-EVAL-10](controls/meta-assurance.md) checks that the evaluators themselves catch known-bad cases. The verdict comes from the release decision, not from a score.
- **Not a certification or a compliance guarantee.** Controls are mapped to named versions of OWASP and other sources; passing them is not conformance with any standard or regulation.
- **Not the release decision.** It produces a recommendation with its evidence, conditions and residual risk. The accountable owner decides.
- **Not a scanner or test tool.** It is a method: what must be proven and what counts as proof. Existing tools supply evidence; no assessment runner is published here yet.
- **Not a replacement for a delivery process, security programme or quality system.** It works alongside them.
- **Not content moderation, yet.** What an AI's output says (harmful, toxic or untrue content) is for a planned content-safety profile, not covered today.

## Status

> [!NOTE]
> **Draft (0.x); version in the [catalogue](catalogue/controls.json) and the [changelog](CHANGELOG.md).** Published here: the method, 90+ controls with testable pass conditions, a machine-readable [catalogue](catalogue/controls.json) with its [JSON Schema](schemas/catalogue.schema.json), worked examples, templates and a scored benchmark. Not published yet: an assessment runner (see the [roadmap](ROADMAP.md)). The controls are proposed, not a certification, and adopting the documents is not the same as achieving assurance. [STATUS.md](STATUS.md) lists each claim with its evidence: checkable, written, planned or not offered.

## Contributing

Corrections, counter-examples and new controls are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) for how to propose a control, what a pull request needs and how CI checks it, and the [Code of Conduct](CODE_OF_CONDUCT.md). Notable changes are listed in the [changelog](CHANGELOG.md); to cite the framework, use [CITATION.cff](CITATION.cff).

## Licence and security

Documentation is licensed under [CC BY 4.0](LICENSE-docs) and code under the [MIT License](LICENSE); `LICENSE-docs` says which files are which. To report a security problem privately, see [SECURITY.md](SECURITY.md).
