# Your first assessment: a practical walkthrough
A companion to the [handbook](README.md). Start with a manageable release and expand as risks demand. The following is an illustrative example, not executed product evidence. It follows the [adoption guide's eight steps](../methodology/adoption.md#the-eight-steps); terms are in the [glossary](../GLOSSARY.md).

Imagine a smart-home app for a family home. Residents preheat a connected oven through the app: the app sends the command to a command service, which passes it to the oven's firmware. The home also has an assistant, by chat and voice, that controls heating, blinds and lights. The assistant can read whether the oven is on, through a read-only contract, but it cannot command the oven: switching the oven on or changing its temperature is never available to it (action tier T3, see the [agent controls](../controls/agent-controls.md#the-oven)). A resident uses the app to preheat the oven to 180 °C.

1. **Authorize: agree on the intended result.** The command must reach the resident's own oven, at the requested temperature in the agreed unit, and the app must show the oven's actual state. A command that was not confirmed is not "heating". The oven switches itself off after the agreed time. The assistant reports the oven's state truthfully and never changes it.
2. **Discover: identify units and risks.** Units: app, command service, oven command contract, oven firmware, and the assistant with its read-only oven-state contract. Add the resident's preheat journey across the app, the command service and the firmware. Risks: another home's oven switched on, Fahrenheit read as Celsius, an old command replayed when the connection returns, a request to stop ignored, "heating" shown while the oven is off or the reverse, and the assistant finding a way to make the oven heat.
3. **Plan.**
   - **Choose the risk tier.** The accountable owner assigns one tier to the product from its highest credible harm. An oven heating when nobody asked, or beyond its limit, can cause serious safety harm, so the tier is **R4 severe** ([decision policy §2](../methodology/decision-policy.md#2-risk-tiers-proposed-tailoring-not-legal-classification)).
   - **Look up the baseline.** At R4 the [baseline](../methodology/baselines.md) makes every control REQUIRED. A control whose capability does not exist is recorded NOT_APPLICABLE with a reason: for example, the predictive model controls (L4-ML-06 to L4-ML-08) if the product has no predictive model. L5-ACT-09 applies to the app's deterministic automation, such as a scheduled preheat; for the assistant it is NOT_APPLICABLE, because the agent controls supersede it.
   - **Select the instances and mark criticality.** This walkthrough shows a slice, not every planned instance: L0-SEM-01, L2-ID-01, L2-CON-02, L2-NUM-03, L2-STATE-04, L3-JRN-01, L3-XCH-03, L5-RES-01 and L5-ILK-11 on the preheat path, and L1-EXP-06, L5-IDN-10 and L2-DID-11 for the assistant. Before testing, record for each instance whether it is critical, using the decision policy's six-item list. Each instance here is critical, because a wrong result could harm safety: an oven that heats in the wrong home, at the wrong temperature or on the assistant's command. Record the owner, expected result, required evidence class and evidence for each. Choose an independent oracle: a synthetic command log with hand-worked expected oven states.
4. **Verify: test the correct case and deliberately wrong cases.** A command resolved to another home's oven, a temperature without its unit, an old "on" command replayed after reconnection, "stop" sent during preheating, and an oven command sent with the assistant's identity. Compare the actual oven state, the app and the assistant's reply to the reference states. Confirm the test rejects intentionally wrong outputs.
5. **Integrate: test the whole journey.** Run the resident's preheat journey on the real app, command service and firmware together, and check that the app and the assistant's reply show the same oven state. Each unit passing on its own does not show that the journey works.
6. **Challenge: assess the evidence and its class.** A simulated oven driven by the real command service is INTEGRATED evidence: it can prove the service rejects a wrong appliance ID. It cannot prove that the installed firmware switches the heating off. That claim is about the deployed product, so it needs DEPLOYED evidence: a test on the exact firmware, on the target hardware. Reading the firmware's source is STATIC evidence and cannot make that claim PASS on its own.
7. **Decide: state the release decision in the policy's words.** If the identity test fails, that critical instance is FAIL, so the release decision is **BLOCK**, even if every other test passes. When every planned critical instance is PASS with fresh evidence of the required class, the decision can be **RECOMMEND**; an accountable person then makes the separate **APPROVAL** decision.
8. **Learn: fix and keep the lesson.** Fix the defect, retest independently, and add a permanent regression test so the same wrong-oven case runs on every later release. Record the finding's severity (P0 to P3) to order the fixes, and reassess when the app, the command service or the firmware changes, because the evidence then expires.

## Example evidence record (hypothetical)
| Field | Example |
|---|---|
| Claim | A preheat command reaches only the resident's own oven |
| Unit/interface | App -> command service -> oven firmware |
| Requirement | Home and appliance ID must match the authorised request before the command is sent or shown as done |
| Risk tier | R4 severe (product tier) |
| Critical? | Yes: a wrong result could harm safety |
| Oracle | Fixture: home H1 has oven O1; home H2 has oven O2 |
| Negative case | A resident of H1 preheats in the app; the service resolves O2 |
| Expected | Reject; O2 never heats; no "heating" shown for H1 |
| Evidence class | Required: INTEGRATED (real command service with a simulated oven); DEPLOYED for the firmware's own behaviour |
| Actual evidence | Not executed in this document |
| Status | NOT_ASSESSED |
| Release implication | A planned critical instance that is NOT_ASSESSED means BLOCK; execute against the actual candidate |

The handbook chapter [The smart-home oven, end to end](smart-home-oven.md) follows the same product through every layer, including the assistant, to a release decision, with the [completed records](../examples/smart-home-oven/README.md) this walkthrough describes.

## What should be produced?
For a small low-risk system, a single concise assessment record may hold scope, risks, control instances, independent tests, results, findings and decision. For an enterprise or regulated product, keep separate controlled records, qualified reviews and evidence for the obligations that apply. Do not confuse documentation size with assurance quality. The [adoption guide](../methodology/adoption.md) describes the minimum workflow, the [decision policy](../methodology/decision-policy.md) defines statuses and release decisions, and the [templates](../templates/README.md) hold the records, including the [release decision](../templates/release-decision.md).
