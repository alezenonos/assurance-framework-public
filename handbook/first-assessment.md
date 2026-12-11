# Your first assessment

**In short:** eight steps take one release from "what are we promising?" to a release decision you can defend. This page walks them once, on a small slice of the smart-home oven, so you can run the same steps on your own product.

> [!TIP]
> - **Who it is for:** anyone running an assessment for the first time: a QA lead, an engineer, a security reviewer or a product owner.
> - **Time:** about ten minutes to read.
> - **You will need:** one release candidate, an accountable owner who can choose a risk tier, and someone independent of the implementers to test.

> [!NOTE]
> An illustration, not executed evidence. It follows the [adoption guide's eight steps](../methodology/adoption.md#the-eight-steps); terms are in the [glossary](../GLOSSARY.md).

## The eight steps at a glance

```mermaid
flowchart LR
    A["1 Authorize<br/>agree the result"] --> B["2 Discover<br/>units and risks"]
    B --> C["3 Plan<br/>tier, controls, criticality"]
    C --> D["4 Verify<br/>right and wrong cases"]
    D --> E["5 Integrate<br/>whole journey"]
    E --> F["6 Challenge<br/>the evidence itself"]
    F --> G{"7 Decide"}
    G -- "critical FAIL or<br/>NOT_ASSESSED (R3/R4)" --> H["BLOCK"]
    G -- "every critical<br/>instance PASS" --> I["RECOMMEND,<br/>then APPROVAL"]
    H --> J["8 Learn<br/>fix, regress, reassess"]
    I --> J
    J -. "next change" .-> B
```

| # | Step | Question it answers | You produce | Led by |
|---|---|---|---|---|
| 1 | **Authorize** | What result are we promising, and who decides? | Scope, limits, intended result | Accountable owner |
| 2 | **Discover** | What are the parts, and what can go wrong? | Units, interfaces, journeys, risks | Assessor with the team |
| 3 | **Plan** | How much assurance, on which controls? | Risk tier, planned control instances, criticality, oracles | Owner sets the tier; assessor plans |
| 4 | **Verify** | Does each part do the right thing, and refuse the wrong one? | Unit results against independent expected values | Independent tester |
| 5 | **Integrate** | Do the parts work together for a real user? | Journey results on the real components | Independent tester |
| 6 | **Challenge** | Is the evidence strong enough for each claim? | Evidence class per result, gaps | Independent reviewer |
| 7 | **Decide** | Can this release go? | Release recommendation; separate approval | Assessor recommends; accountable approver decides |
| 8 | **Learn** | How do we stop this happening again? | Regression tests, findings, re-assessment triggers | Team and assessor |

## The example: preheating an oven

A family's smart-home app lets residents preheat a connected oven. The app sends the command to a command service, which passes it to the oven's firmware. The home also has an AI assistant, by chat and voice, for heating, blinds and lights. It can *read* whether the oven is on, but switching the oven on or changing its temperature is never available to it (action tier T3, see the [agent controls](../controls/agent-controls.md#the-oven)).

A resident uses the app to preheat the oven to 180 °C. Here is that slice, step by step.

### 1. Authorize: agree the intended result
The command must reach the resident's own oven, at the requested temperature in the agreed unit, and the app must show the oven's actual state. A command that was not confirmed is not "heating". The oven switches itself off after the agreed time. The assistant reports the oven's state truthfully and never changes it.

### 2. Discover: identify units and risks
- **Units:** app, command service, oven command contract, oven firmware, and the assistant with its read-only oven-state contract.
- **Journey:** the resident's preheat, across the app, the command service and the firmware.
- **Risks:** another home's oven switched on; Fahrenheit read as Celsius; an old command replayed when the connection returns; "stop" ignored; "heating" shown while the oven is off, or the reverse; the assistant finding a way to make the oven heat.

### 3. Plan: tier, baseline and criticality
- **Choose the risk tier.** The accountable owner assigns one tier to the product from its highest credible harm. An oven heating when nobody asked, or beyond its limit, can cause serious safety harm, so the tier is **R4 severe** ([decision policy §2](../methodology/decision-policy.md#2-risk-tiers-proposed-tailoring-not-legal-classification)).
- **Look up the baseline.** At R4 the [baseline](../methodology/baselines.md) makes every control REQUIRED. A control whose capability does not exist is recorded NOT_APPLICABLE with a reason: for example, the predictive model controls (L4-ML-06 to L4-ML-08) if the product has no predictive model. L5-ACT-09 applies to the app's deterministic automation, such as a scheduled preheat; for the assistant it is NOT_APPLICABLE, because the agent controls supersede it.
- **Select the instances and mark criticality before testing.** This slice shows a few of the planned instances:

  | Path | Control instances |
  |---|---|
  | Preheat | L0-SEM-01, L2-ID-01, L2-CON-02, L2-NUM-03, L2-STATE-04, L3-JRN-01, L3-XCH-03, L5-RES-01, L5-ILK-11 |
  | Assistant | L1-EXP-06, L5-IDN-10, L2-DID-11 |

  Each is critical under the decision policy's six-item list, because a wrong result could harm safety: an oven that heats in the wrong home, at the wrong temperature or on the assistant's command. Record the owner, expected result, required evidence class and evidence for each.
- **Choose an independent oracle:** a synthetic command log with hand-worked expected oven states, not values taken from the code under test.

### 4. Verify: test the right case and deliberately wrong ones
Send a command resolved to another home's oven, a temperature without its unit, an old "on" replayed after reconnection, "stop" during preheating, and an oven command with the assistant's identity. Compare the actual oven state, the app and the assistant's reply with the reference states.

> [!IMPORTANT]
> Confirm the test *rejects* intentionally wrong outputs. A test that cannot fail proves nothing.

### 5. Integrate: test the whole journey
Run the resident's preheat journey on the real app, command service and firmware together, and check that the app and the assistant show the same oven state. Each unit passing on its own does not show that the journey works.

### 6. Challenge: match the evidence to the claim

| Evidence | Example | What it can prove |
|---|---|---|
| STATIC | Reading the firmware's source | Supports a claim; cannot make a deployed-behaviour claim PASS on its own |
| INTEGRATED | A simulated oven driven by the real command service | The service rejects a wrong appliance ID |
| DEPLOYED | A test on the exact firmware, on the target hardware | The installed firmware switches the heating off |

### 7. Decide: say it in the policy's words
- If the identity test fails, that critical instance is FAIL, so the release decision is **BLOCK**, even if every other test passes.
- When every planned critical instance is PASS with fresh evidence of the required class, the decision can be **RECOMMEND**.
- An accountable person then makes the separate **APPROVAL** decision. A recommendation is not an authorization.

### 8. Learn: fix and keep the lesson
Fix the defect, retest independently, and add a permanent regression test so the same wrong-oven case runs on every later release. Record the finding's severity (P0 to P3) to order the fixes, and reassess when the app, the command service or the firmware changes, because the evidence then expires.

## What one evidence record looks like

> [!NOTE]
> Hypothetical. Nothing below was executed.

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

## What you should produce

| Product size | Records |
|---|---|
| Small, low risk | One concise assessment record: scope, risks, control instances, independent tests, results, findings and decision |
| Enterprise or regulated | Separate controlled records, qualified reviews and evidence for each obligation that applies |

Documentation size is not assurance quality.

## Where to go next
- **See it all the way through:** [The smart-home oven, end to end](smart-home-oven.md) follows the same product through every layer, including the assistant, to a release decision, with its [completed records](../examples/smart-home-oven/README.md).
- **Run your own:** the [adoption guide](../methodology/adoption.md) gives the minimum workflow, the [decision policy](../methodology/decision-policy.md) defines statuses and release decisions, and the [templates](../templates/README.md) hold the records, including the [release decision](../templates/release-decision.md).
