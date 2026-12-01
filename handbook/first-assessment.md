# Your first assessment: a practical walkthrough
A companion to the [handbook](README.md). Start with a manageable release and expand as risks demand. The following is an illustrative example, not executed product evidence.

Imagine a smart-home app with an assistant that can control a connected oven. A resident asks it to preheat the oven to 180 °C.

1. Agree on the intended result. The command must reach the resident's own oven, at the requested temperature in the agreed unit, and the app must show the oven's actual state. A command that was not confirmed is not "heating". The oven switches itself off after the agreed time.
2. Identify units: assistant, command service, oven interface, oven firmware, app display. Add the resident's journey across them.
3. Identify risks: another home's oven switched on, Fahrenheit read as Celsius, an old command replayed when the connection returns, a request to stop ignored, "heating" shown while the oven is off or the reverse. Choose an independent synthetic command log with hand-worked expected oven states.
4. Select controls: L0-SEM-01, L2-ID-01, L2-CON-02, L2-NUM-03, L2-STATE-04, L3-JRN-01, L3-XCH-03 and L5-RES-01. Record owner, risk, expected result and evidence for each; this is only a slice, not all applicable controls.
5. Test the correct case and deliberately wrong cases (a command resolved to another home's oven, a temperature without its unit, an old "on" command replayed after reconnection, "stop" sent during preheating). Compare the actual oven state, the app and the assistant's reply to the reference states. Confirm the test rejects intentionally wrong outputs.
6. Assess evidence. A simulated oven can prove the command service rejects a wrong appliance ID, not that the installed firmware switches the heating off. A test on the exact firmware, on the target hardware, is needed for that claim.
7. Make a decision. If the identity test fails, release of the affected scope is blocked even if every other test passes. Fix, independently retest, and add permanent regression.

## Example evidence record (hypothetical)
| Field | Example |
|---|---|
| Claim | A command reaches only the resident's own oven |
| Unit/interface | Assistant -> command service -> oven interface |
| Requirement | Home and appliance ID must match the authorised request before the command is sent or shown as done |
| Oracle | Fixture: home H1 has oven O1; home H2 has oven O2 |
| Negative case | A resident of H1 asks to preheat; the service resolves O2 |
| Expected | Reject; O2 never heats; no "heating" shown for H1 |
| Actual evidence | Not executed in this document |
| Status | NOT_ASSESSED |
| Release implication | No assurance credit; execute against actual candidate |

## What should be produced?
For a small low-risk system, a single concise assessment record may hold scope, risks, control instances, independent tests, results, findings and decision. For an enterprise or regulated product, retain separate controlled records, qualified reviews and applicable obligation evidence. Do not confuse documentation size with assurance quality. The [adoption guide](../methodology/adoption.md) describes the minimum workflow and the [decision policy](../methodology/decision-policy.md) defines status and gates.
