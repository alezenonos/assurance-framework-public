# Assurance case architecture

Proposed, inspired by [ISO/IEC/IEEE 15026-2](https://www.iso.org/standard/80625.html), GSN and [SACM](https://www.omg.org/spec/SACM/2.3). No formal conformance or automated case checker is claimed.

The central deliverable is an assurance case for a precisely scoped product/release, not a checklist, maturity score, test count or issue list.

## Elements

- **Claim:** a falsifiable statement about intended use, scope, revision, environment and required confidence.
- **Context:** approved requirements, vocabulary, applicable obligations, control catalogue, risk and operating envelope.
- **Argument:** why the subclaims, controls and evidence suffice; justify decomposition and composition rather than counting passes.
- **Assumption:** a dependency guarantee, constraint or external fact on which a claim depends; owner and verification or explicit residual risk required.
- **Evidence:** immutable references to actual results, with oracle, revision vector, inputs, environment, tool/evaluator versions, method, observed result and limitations.
- **Defeater:** counterevidence, missing coverage, stale data, alternative explanation, conflicting finding, unsupported assumption or evaluator defect that challenges the claim.
- **Decision:** one of the [decision policy](methodology/decision-policy.md)'s statuses (PASS, FAIL, PARTIAL, BLOCKED, NOT_ASSESSED, EXPIRED, or NOT_APPLICABLE with justification); accountable human records release scope, rationale and authorized exceptions. Claim status is not automatically equivalent to every control status.

## Composition

Build top-level product claims from relevant units, interfaces and system workflows. Associate every material risk and requirement with claims and controls; check provider guarantees against consumer assumptions. Explicitly consider shared dependencies, cycles, emergent failures and contradictory evidence. The absence of a discovered defect is not evidence that a claim holds.

Evidence can be reused only when the actual behaviour surface, dependency contracts, model/data/config versions, test oracle and environment remain equivalent and evidence is fresh. A critical failed, unassessed or unsupported claim blocks the affected release under the approved policy. An exception is not a PASS and cannot bypass legal obligations. See [composition](methodology/compositional-assurance.md) and [meta-assurance](methodology/meta-assurance.md).

## Illustrative case (hypothetical; not executed evidence)

A smart-home app has an assistant that can control a connected oven.

Claim: the oven heats only on a current, authorised request from its household, to the requested temperature, and never keeps heating beyond the agreed limit, within the supported operating envelope.
- C1: approved meaning of "preheat", "off" and "unattended", temperature units and maximum, who may authorise heating, and the agreed automatic switch-off (L0).
- C2: command parsing, home and appliance identity, units and state changes (stale, repeated, cancelled) validated against an independent synthetic command oracle (L2/L4).
- C3: the app, voice replies and assistant show the oven's actual state consistently, and residents understand whether it is heating (L3).
- C4: the exact oven firmware enforces the temperature limit and automatic switch-off on the device and keeps the oven safe when the connection drops; the exact installed app shows the result (L5).
- C5: evidence is bound to the exact release and independent checks validate the scorer and gate (L6/meta-assurance).
- Defeaters: an instruction hidden in a recipe web page, Fahrenheit read as Celsius, an old "on" command replayed after reconnection, success reported by a simulated oven, firmware different from the version tested.
- Evidence: currently NOT_ASSESSED; no product claim is accepted until assessment.

## Proposed implementation

Phase 1: a small structured claim/argument/evidence representation with stable IDs, explicit required subclaims, evidence applicability and invalidation. Evaluate SACM/OSCAL interoperability first. Deterministic validation checks references, status, scope, version and evidence freshness; human reviewers assess argument sufficiency and domain validity. Do not confuse graph validation with proof that a product is correct.

Use the [case template](templates/assurance-case.md).
