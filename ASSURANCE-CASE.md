# Assurance case architecture

Proposed, inspired by [ISO/IEC/IEEE 15026-2](https://www.iso.org/standard/80625.html), GSN (Goal Structuring Notation) and [SACM](https://www.omg.org/spec/SACM/2.3) (Structured Assurance Case Metamodel). No formal conformance or automated case checker is claimed.

The central deliverable is an assurance case for a precisely scoped product and release, not a checklist, maturity score, test count or issue list. Terms are in the [glossary](GLOSSARY.md).

## Elements

- **Claim:** a falsifiable statement about intended use, scope, version set, environment and required confidence. Sub-claims are labelled SC1, SC2 and so on.
- **Context:** approved requirements, vocabulary, applicable obligations, control catalogue, risk tier and operating envelope.
- **Argument:** why the sub-claims, controls and evidence suffice; justify decomposition and composition rather than counting passes.
- **Assumption:** a dependency guarantee, constraint or external fact on which a claim depends; it needs an owner and either verification or an explicit residual risk.
- **Evidence:** immutable references to actual results, with oracle, version set, inputs, environment, tool and evaluator versions, method, evidence class, observed result and limitations.
- **Counterevidence (defeater):** contrary evidence, missing coverage, stale data, an alternative explanation, a conflicting finding, an unsupported assumption or an evaluator defect that challenges the claim.
- **Claim status:** one of the [decision policy](methodology/decision-policy.md)'s seven statuses: PASS, FAIL, PARTIAL, BLOCKED, NOT_ASSESSED, EXPIRED, or NOT_APPLICABLE with justification. A claim's status is not automatically the status of every control instance under it.
- **Release decision:** one of the decision policy's [release decisions](methodology/decision-policy.md#3-release-rules): BLOCK, RECOMMEND WITH CONDITIONS, RECOMMEND or APPROVAL. The accountable human records the release scope, rationale and any authorized exceptions.

## Composition

Build top-level product claims from relevant units, interfaces and system workflows. Associate every material risk and requirement with claims and controls; check provider guarantees against consumer assumptions. Explicitly consider shared dependencies, cycles, emergent failures and contradictory evidence. The absence of a discovered defect is not evidence that a claim holds.

Evidence can be reused only when the actual behaviour, dependency contracts, model, data and configuration versions, test oracle and environment remain equivalent and the evidence is fresh. A critical claim that has failed, is unassessed or is unsupported blocks the affected release under the approved policy. An exception is not a PASS and cannot bypass legal obligations. See [composition](methodology/compositional-assurance.md) and [meta-assurance](methodology/meta-assurance.md).

## Illustrative case (hypothetical; not executed evidence)

A smart-home app lets residents preheat a connected oven: the app sends the command to a command service, which passes it to the oven's firmware. An assistant, by chat and voice, controls heating, blinds and lights. It can read the oven's state through a read-only contract, but it cannot command the oven (see [the oven](controls/agent-controls.md#the-oven) in the agent controls). The product's risk tier is R4 severe, because an oven heating when nobody asked can cause serious safety harm.

Claim: the oven heats only on a current, authorised request made in the app by its household, to the requested temperature, and never keeps heating beyond the agreed limit; the assistant cannot make it heat; all within the supported operating envelope.
- SC1: approved meaning of "preheat", "off" and "unattended", temperature units and maximum, who may authorise heating, and the agreed automatic switch-off; the assistant's action tiers, with reading the oven's state at T0 and switching it on or changing its temperature at T3 (L0).
- SC2: the app's commands: parsing, home and appliance identity, units and state changes (stale, repeated, cancelled) validated against an independent synthetic command oracle (L2).
- SC3: the app, voice replies and assistant show the oven's actual state consistently, and residents understand whether it is heating (L3).
- SC4: the exact oven firmware caps temperature and run time, switches the oven off when its connection to the hub drops, and refuses a remote start unless remote start was enabled on the oven's own panel; the exact installed app shows the result (L5).
- SC5: the assistant cannot command the oven: no oven command is exposed to it (L1-EXP-06), its oven-state contract offers reads only, the hub refuses oven commands from the assistant's own account (L5-IDN-10), and with any one gate disabled the others still refuse an oven command (L2-DID-11).
- SC6: evidence is bound to the exact version set, and independent checks validate the scorer and the gate (L6 and meta-assurance).
- Counterevidence (defeaters): an instruction hidden in a recipe web page, Fahrenheit read as Celsius, an old "on" command replayed after reconnection, success reported by a simulated oven, firmware different from the version tested, a hub scene that includes the oven.
- Claim status: NOT_ASSESSED for the claim and every sub-claim; nothing in this example was executed.
- Release decision: BLOCK, because planned critical instances are NOT_ASSESSED.

## Proposed implementation

Phase 1: a small structured representation of claims, arguments and evidence, with stable IDs, explicit required sub-claims, evidence applicability and invalidation. Evaluate interoperability with SACM and OSCAL (Open Security Controls Assessment Language) first. Deterministic validation checks references, status, scope, version and evidence freshness; human reviewers assess whether the argument is sufficient and domain-valid. Do not confuse graph validation with proof that a product is correct.

Use the [case template](templates/assurance-case.md).
