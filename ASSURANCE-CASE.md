# Assurance case architecture

**In short:** the deliverable of an assessment is a written argument (claims, reasoning, evidence and what counters it) for one scoped release, not a checklist or a score.

> [!NOTE]
> Proposed, inspired by [ISO/IEC/IEEE 15026-2](https://www.iso.org/standard/80625.html), GSN (Goal Structuring Notation) and [SACM](https://www.omg.org/spec/SACM/2.3) (Structured Assurance Case Metamodel). No formal conformance or automated case checker is claimed.

![Claims, arguments and evidence in an assurance case](handbook/visuals/assurance-case.svg)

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

The [worked assurance case](examples/smart-home-oven/assurance-case.md) carries this case through two illustrative assessments, a BLOCK and then a RECOMMEND, and the handbook chapter [The smart-home oven, end to end](handbook/smart-home-oven.md) tells the story.

## Claim-centric traceability and semantic reconciliation

Each calculation in a product can be correct on its own while the claims built from them contradict each other or mislead. Two services can both compute how long the oven has been on correctly, one from the moment the start command was accepted and the other from the moment the oven reached temperature, and the app and the assistant then give different answers to the same question. Control results per unit do not catch this. The claim is the unit of review here: what the product tells a person or another system, and what they may do with it.

**Steps.** Record each claim with the [claim inventory template](templates/claim-inventory.md).
1. **Inventory.** List every claim the product makes that someone may act on, across every channel: screens, voice, API responses, exports, reports and messages. Include absences, such as "no oven is on" or "not found".
2. **Interpret.** For each claim, record what a reader is meant to conclude, the decisions it supports, and the inferences it does not support.
3. **Find competing definitions.** Search code, data, documentation and every channel for the concept behind the claim. List each definition found and where it is used. Two definitions of one name, or two names for one definition, are counterevidence until the owner resolves them.
4. **Reconcile.** The concept's owner chooses the canonical definition and records it (L0-SEM-01, L0-POL-05). Other uses are renamed, mapped or removed. For sources that can disagree, the owner records in advance what the product does: which source takes precedence, and what is shown when none can be trusted (L0-DEC-03, L4-DAT-02). An unresolved conflict is counterevidence: no PASS until it is resolved ([decision policy](methodology/decision-policy.md)).
5. **Bound the claim.** Record the entity, units, coverage and vintage of the evidence behind it (L4-COV-04, L4-DAT-01). A claim beyond its coverage is reported as unknown, never as a confident answer. Absence of a reading is not a reading of absence: the no-observation state is shown explicitly (L5-RES-01).
6. **Trace.** Link each claim to its requirement, the implementation that produces it, every channel that shows it, the oracle that tests it and the artifact actually deployed. A channel that shows the claim with no trace has status NOT_ASSESSED for that claim, and the gap is counterevidence.
7. **Test.** Check each channel's output against the canonical definition and an independent oracle (L3-XCH-03, L4-DOM-05, L2-NUM-03), including a case where the competing definitions disagree and a case where sources conflict. The minimum evidence class follows the decision policy: a claim about the deployed product needs DEPLOYED evidence.
8. **Check comprehension.** Where a claim is critical (the six-item test in the [decision policy](methodology/decision-policy.md)), gather evidence that the intended readers draw the intended conclusion and not the prohibited one (L3-CLAIM-05).

**Worked example (hypothetical; not executed).** The house has one connected oven. Its read-only contract tells the app and the assistant whether the oven is on and, for this example, the time it switched on.

| Field | Record |
|---|---|
| Claim and wording | "The oven has been on for 40 minutes", shown in the app and spoken by the assistant |
| Intended interpretation | The oven switched on 40 minutes ago and is still on, as of the time shown |
| Concept and owner | "On time": the product owner |
| Competing definitions | Command service: minutes since the start command was accepted. Oven firmware: minutes since the oven reached its set temperature. Neither is "minutes since the oven switched on", because the firmware can refuse a start command (SC4). |
| Reconciliation | The owner's recorded definition: minutes since the oven itself reported switching on. The command-service figure is removed from the claim; the firmware's figure is shown only as "minutes at temperature". |
| Entity, units and rounding | The oven, identified by its home and appliance ID; whole minutes, rounded down |
| Sources and precedence | The owner's recorded rule: the oven's own report wins over the hub's cached state. Hub cache "on, 40 min" with an oven report from 3 minutes ago saying "off": the app shows "off". With no oven report within the age the owner set: "last known on at 14:02", with its time. |
| Coverage and vintage | One home, one oven, as of the oven's last report |
| Decisions supported | Whether to go and switch the oven off, or leave it |
| Prohibited inference | No reading does not mean the oven is off: a lost connection is shown as "unknown", never as "off". The firmware's switch-off on hub loss (SC4) is a safety claim under test, not a reading; "off" is shown only from a fresh oven report. |
| Trace | Requirement, command-service and firmware code, the app screen, the assistant's answer, the oracle, the installed firmware and app versions |
| Oracle | Independent of the firmware under test: a bench oven running the exact installed firmware, with its power draw logged separately by the tester |
| Tests | Oven still warming up (the definitions differ); hub cache and oven disagree; connection dropped, checking both the "unknown" display and that the oven really switched off |
| Comprehension | Critical: an oven left heating can cause safety harm (R4). Evidence that residents read "unknown" as "go and check the oven" |
| Status | NOT_ASSESSED: nothing in this example was executed. Only DEPLOYED evidence can make it PASS. |

The example keeps the oven read-only contract of the illustrative case above: the assistant reads the oven's state and never commands it.

## Proposed implementation

Phase 1: a small structured representation of claims, arguments and evidence, with stable IDs, explicit required sub-claims, evidence applicability and invalidation. Evaluate interoperability with SACM and OSCAL (Open Security Controls Assessment Language) first. Deterministic validation checks references, status, scope, version and evidence freshness; human reviewers assess whether the argument is sufficient and domain-valid. Do not confuse graph validation with proof that a product is correct.

Use the [case template](templates/assurance-case.md).
