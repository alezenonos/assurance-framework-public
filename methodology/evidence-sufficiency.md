# Evidence plans and stopping rules
> [!NOTE]
> Draft, proposed.

The [baseline by risk tier](baselines.md) and the [decision policy](decision-policy.md) say which control instances to plan and which are critical. This page says how to decide and record how much evidence each needs, and when an assessment may stop. It sets no universal numbers: targets, counts and caps are chosen by the accountable owner or the approved profile, recorded before any result is seen.

**Why.** An assessment can classify every defect it found and still not know whether it looked hard enough. Without a plan fixed in advance, depth follows time and mood, and assessments tend to stop when results look good. That is optional stopping, and it makes PASS unreliable.

## The evidence plan
In step 3 (Plan) of the [adoption guide](adoption.md#the-eight-steps), write one evidence plan for each critical instance and each critical claim (the six-item test in the [decision policy](decision-policy.md)). Non-critical instances can share a plan. Plan depth follows risk: the highest credible harm drives depth ([decision policy §2](decision-policy.md#2-risk-tiers-proposed-tailoring-not-legal-classification)), without fixed numbers. Record it in the [assessment](../templates/assessment.md) before running anything.

| Element | What to record |
|---|---|
| Population | What the claim is about: which units, versions, environments, inputs, users or records. Name what is out of scope. |
| Coverage target | What must be covered for the claim to PASS, stated so it can be checked: "every supported firmware version", "every producer–consumer pair", "each requirement's acceptance scenarios". A percentage needs its denominator and the owner's reason. |
| Oracle and independence | The independent expected result and why it is independent of the thing checked ([methodology](README.md#independence)). |
| Negative cases | The classes of negative case required: boundary, malformed, missing and inconsistent (L2-NEG-05), plus fault cases where the claim depends on recovery. The owner records a minimum per class before execution. |
| Sampling rationale | Where the population is too large to cover: how cases are chosen, why the choice is representative of the risk, and what the result can and cannot be generalised to. |
| Minimum evidence class | From the decision policy: DEPLOYED for claims about the installed product, at least INTEGRATED for integrated behaviour. |
| Escalation triggers | Results that widen the plan, recorded in advance. For example: a defect in a sample widens the sample or moves to full coverage of that slice; a contradiction between channels starts a targeted search; an evaluator that fails its known-bad check stops the run until it is fixed. |
| Time and cost caps | The cap for this plan, set in step 3 (Plan) within the overall budget approved in step 1 (Authorize). |
| Stopping criteria | When this plan is finished, from the rules below. |
| Independent challenge | Who challenges the evidence for a critical claim in step 6 (Challenge), independent of the implementer ([decision policy §5](decision-policy.md#5-authority-and-evidence)). |

## Stopping rules
An assessment of an instance stops for one of the reasons below. The reason decides the status; finding nothing wrong is never on its own a reason to stop. If several reasons apply, FAIL takes precedence, because valid evidence of a violation is FAIL whatever else is missing ([decision policy §1](decision-policy.md#1-three-separate-decisions)); any other precedence is the owner's to record. EXPIRED and NOT_APPLICABLE do not arise from stopping: NOT_APPLICABLE is set at planning, and evidence expires later.

| Reason to stop | Status of the instance |
|---|---|
| The plan is complete: the coverage target is met, required negative cases ran, no escalation trigger is open, the evidence meets the minimum class, and the challenge found no defeater | PASS if every result meets the acceptance criteria; otherwise FAIL |
| The plan ran, but a defeater is unresolved, evidence conflicts, or the evidence is below the minimum class | PARTIAL: confidence is incomplete (§1). Never PASS. |
| A finding shows a violated acceptance criterion | FAIL. If the instance is critical, the release is already BLOCK ([§3](decision-policy.md#3-release-rules)). Further depth on this instance is optional, but escalation triggers still apply to related instances; record what was not run. |
| The time or cost cap is reached before the plan is complete | FAIL if a violation was already confirmed, with the incomplete coverage recorded separately. Otherwise PARTIAL if some valid evidence exists, NOT_ASSESSED if none. Never PASS. |
| A prerequisite, authorization, oracle, access or environment is missing | BLOCKED |

After results are seen, a plan may only widen: record the change, the reason and who approved it, and keep the results gathered under the old plan. Narrowing a target or a population goes only through the [§3 route](decision-policy.md#3-release-rules) for narrowing scope (an independently reviewed, prospectively approved impact assessment), never because results are poor. Adding cases until a failure rate falls below the target, or rerunning until a failure disappears, is not allowed.

## Reporting
- Report each instance's plan next to its status, so a reader sees how much evidence a PASS rests on.
- List every unresolved gap: coverage not reached, triggers that fired but were not followed, caps reached.
- Keep BLOCKED, PARTIAL and FAIL apart, with their causes. Report reach (how much of the plan ran) separately from results (what passed), in the same spirit as the decision policy's denominators. Never combine them into one score.

## Worked example (hypothetical; not executed)
Sub-claim SC4 of the [illustrative oven case](../ASSURANCE-CASE.md#illustrative-case-hypothetical-not-executed-evidence): the oven's firmware caps temperature and run time, switches off when its hub connection drops, and refuses a remote start unless it was enabled on the panel. SC4 also requires the exact installed app to show the result; that has its own plan, and this one covers the firmware.

| Element | Plan |
|---|---|
| Population | Each supported oven model on the candidate firmware version; one instance per model, and this plan spans them |
| Coverage target | Every supported model, assuming the list is small enough to cover in full; no sampling |
| Oracle | The limits approved under SC1, measured with an independent thermometer and timer, not read from the firmware's own report |
| Negative cases | A setpoint above the cap; a run past the time limit; the connection dropped while heating; a remote start with remote start disabled on the panel; an old "on" command replayed after reconnection; a Fahrenheit setpoint read as Celsius; a unit whose firmware differs from the version tested |
| Minimum evidence class | DEPLOYED: the claim is about installed firmware |
| Escalation trigger | The thermometer and the firmware's own report disagree: check the oracle's calibration and add the app-display case for that model before continuing |
| Caps | The hours and test ovens the owner approves |
| Stopping | By the rules above: all models and negative cases run; a violation (FAIL); the cap reached (FAIL if a violation was already confirmed, otherwise PARTIAL, with the missing models listed); a missing test oven or oracle (BLOCKED). The instance is critical at R4, so any status other than PASS means BLOCK. |
| Challenge | Independent qualified validation, as R4 expects: an external qualified reviewer (EXTERNAL evidence) checks the measurements and the list of supported models |

## Limits
- This page is a method, not validated guidance on how much evidence is enough for any product. Whether these plans reduce missed defects and false blocks, and at what burden, is a hypothesis to test on small and medium scopes ([research agenda](../RESEARCH-AGENDA.md)).
- Coverage targets and counts depend on the product and the risk; this page deliberately sets none.
