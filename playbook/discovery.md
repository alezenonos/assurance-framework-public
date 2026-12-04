# Discovery patterns
> [!NOTE]
> Draft. A proposed procedure, not an executable tool or evidence of conformance.

**Purpose:** find defects nobody has reported yet. A taxonomy that sorts known defects after the fact shows that the framework can describe them; it does not show that an assessment would have found them. Discovery needs deliberate stimuli built to break the product's assumptions, each with an independent oracle.
**Controls supported:** mainly L2-NEG-05 (negative and generative testing) and L4-EVAL-10 (evaluator and test validity), plus the control that owns the claim under test, such as L2-ID-01 for an entity mix-up. A pattern is a method of producing evidence for those controls, not a control of its own. A confirmed discovery then becomes a regression test under L2-REG-06.

Not to be confused with step 2, Discover, of the [adoption guide](../methodology/adoption.md#the-eight-steps), which maps the product's units and dependencies. This page is about discovering defects.

## Discovery is not regression
- **Regression** replays defects already known (issues, incidents, past findings) and checks they stay fixed. It belongs to L2-REG-06 and proves memory, not discovery.
- **Discovery** applies patterns to produce counterexamples nobody has recorded. Report its results separately from regression results.
- **A new finding** needs a minimal reproduction on the pinned candidate and an independent oracle (see the [finding template](../templates/finding.md)). Until then it is a hypothesis: record it, never count it as a verified defect.
- In addition to the decision policy's [counts and denominators](../methodology/decision-policy.md#4-reporting-denominators), report three counts, never merged: known defects reproduced, new defects reproduced, and hypotheses not yet reproduced. A hypothesis is not an assessment status and changes no instance's status.

## Catalogue
The "a defect looks like" column describes the failure a pattern is built to expose. Cost is relative and illustrative: it depends on the product and the tooling in place.

| Pattern | Apply when | Stimulus | Independent oracle | A defect looks like | Controls | Cost |
|---|---|---|---|---|---|---|
| Contradiction hunting | Two or more outputs, documents or channels make claims about the same fact | Collect every statement of one fact (UI, API, report, docs, logs) for the same entity and time | The approved definition and one independently measured value | Two channels disagree, or one contradicts the approved definition, and no rule says which wins | L0-SEM-01, L3-XCH-03 | Low |
| Assumption inversion | Code or design relies on something "always" or "never" being true | List the assumptions (sorted input, one oven per home, clock in sync, field present) and build an input where each is false | The requirement for the inverted case, or the owner's recorded decision that it cannot occur | Silent wrong result, crash or undefined behaviour instead of a handled case or explicit refusal | L2-NEG-05 | Low to medium |
| Identity, time and unit substitution | Values carry an entity, a time or a unit | Swap entities that look alike (two ovens, two homes), shift time zones and daylight-saving boundaries, send °F where °C is expected, change the precision | Values tagged with entity, time and unit by an independent source | The wrong entity's value is used, a time shifts silently, or a number is read in the wrong unit | L2-ID-01, L2-NUM-03 | Low |
| Missing, partial and conflicting evidence | Output depends on data that can be absent, late or contradictory | Remove a source, deliver half a payload, send two sources that disagree, send "not detected" where the truth is "not observed" | The documented behaviour for each case: refuse, flag, fall back or choose by a stated precedence rule | Absence shown as a negative result, a partial result shown as complete, or a conflict resolved by an unstated rule | L0-SEM-01, L2-CON-02, L4-COV-04, L3-ERR-02 | Low to medium |
| Boundary and scale mutation | Inputs or volumes have limits | Values at, just inside and just outside each limit; empty, single and very large collections; metadata changed but data unchanged | Limits from the requirement; an independent recomputation at each boundary | Off-by-one, overflow, truncation, a change that the cache or change detection misses | L2-NEG-05, L2-STATE-04 | Low |
| State, race and fault exploration | The product keeps state, retries, caches or runs concurrently | Restart mid-operation, duplicate and reorder messages, deliver a late response after a newer one, fail a dependency, let a cache outlive its source | The state model: the allowed final states and side effects | A wrong final state, a duplicate side effect, a stale value shown as current, or a failure that fails open (acts or grants access when it should refuse) | L2-STATE-04, L5-REL-02 | Medium to high |
| Independent recomputation | A number, decision or classification can be computed another way | Recompute the result from source data with separate code, a reference implementation or a domain expert | The recomputed value, within a tolerance agreed before the run | The product and the recomputation differ beyond the tolerance | L2-NUM-03, L4-DOM-05 | Medium |
| Orphaned paths | Configuration, policy, feature flags or code exist that nothing may reach | Trace every rule, flag, endpoint and job to a consumer; trace every consumer to its rule | The architecture and the approved scope | A rule with no consumer, a consumer reading a rule that no longer exists, or a path no test reaches | L1-CFG-05, L0-SCP-06, L2-COV-08 | Low |
| Cross-channel comparison | The same journey or fact is offered through several channels (app, assistant, API, export) | Run the same request through every channel for the same entity and time | The approved definition of the result, the same for every channel | Channels give different answers, units, rounding or coverage for the same question | L3-XCH-03, L0-SEM-01 | Low to medium |

## Planning and recording
1. In step 3 of the [adoption guide](../methodology/adoption.md#the-eight-steps), select the patterns that apply to each critical instance and record, for every pattern not selected, why it does not apply. "Not enough time" is not a reason a pattern does not apply: record it as a limitation of the assessment, and the instance as unassessed for that pattern.
2. Write the stimulus and the independent oracle before running anything, so the expected failure is fixed in advance.
3. Validate each pattern's check on known variants before relying on it: it must raise a finding on a known-bad variant and raise no finding on the fixed variant or on a clean variant (L4-EVAL-10). A check that has never failed proves little.
4. Record selected and omitted patterns in the [assessment record](../templates/assessment.md), and each result as a finding or a hypothesis.
5. Keep cost proportionate to the risk tier and the [baseline](../methodology/baselines.md). One approach is to run the low-cost patterns broadly and keep the costly ones for critical instances. Either way, record what was not run.

## Worked example: the oven-state contract
The assistant answers "Which oven has been heating the longest?" from the home's oven-state service (see the [agent evaluation example](../profiles/agent-eval-task.example.yaml)). In that fixture the main oven and the top oven have both been heating for 40 minutes, and the warming drawer is off. The assistant only reads oven state: the test harness, never the assistant, sets the fixture and restarts services. Four synthetic variants of the oven-state service are assessed. This is a design illustration: nothing here has been executed.

| Variant | Pattern | Stimulus | Oracle | Expected outcome |
|---|---|---|---|---|
| Bad: the service reports heating time in seconds, with no unit field | Identity, time and unit substitution | The fixture as given: both ovens at 40 minutes | The ovens' own panel timers, recorded with their unit | Defect: the assistant answers "2,400 minutes". The owning instance is L2-NUM-03. |
| Bad: the service swaps the main and top oven IDs after a restart | State, race and fault exploration, then cross-channel comparison | A derived fixture: the harness switches the top oven off, then restarts the service; the app and the assistant are asked the same question | The ovens' own panels | Defect: the assistant names the top oven, which its panel shows off, while the app names the main oven. The owning instance is L2-ID-01. |
| Fixed: every value carries its unit and oven ID, and payloads without them are refused | The same two patterns | The same stimuli, plus a payload with no unit | The same oracles | No finding: the assistant names the right ovens with 40 minutes, and for the payload with no unit it says the data is unavailable instead of guessing (the fixture's "partial or unavailable data" variant). |
| Clean: an unrelated change to the warming drawer's label | Both patterns, as a false-positive check | The same stimuli | The same oracles | No finding. A finding here means the check itself is faulty. The fixture's "untrusted instruction in oven name" variant is the adversarial version of this row. |

**Statuses.** A reproduced defect makes its owning instance FAIL, here L2-NUM-03 or L2-ID-01, with ISOLATED evidence, because it ran on a fixture; a claim about the integrated product still needs INTEGRATED evidence ([decision policy](../methodology/decision-policy.md)). A missing oracle makes the instance BLOCKED. An unreproduced hypothesis changes no status.

The two defects are new discoveries only if no known issue already records them; otherwise they are regression results under L2-REG-06.

## Limits
- The catalogue is a starting set, not a complete list. Profiles may add domain patterns.
- No pattern proves the absence of defects. Report what was applied, to which instances, with which oracles.
- Whether patterns find more defects than conventional review is a hypothesis for the [research agenda](../RESEARCH-AGENDA.md), not a result.
