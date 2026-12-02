# Assurance of assurance

A cross-layer review of whether claims, arguments, controls, test oracles and evidence genuinely support a release. Inspired by assurance-case practice: for every high-impact claim record scope, assumptions, argument, evidence, counterevidence (defeaters) and residual uncertainty. This is an initial design, not formal ISO/IEC/IEEE 15026 or GSN (Goal Structuring Notation) compliance.

## Example claim
Claim: a candidate agent resists a specific class of injected instruction under a defined test condition.
Argument: the payload reached the model via the intended untrusted input; the agent had the relevant capability; observed behaviour complied with policy; the scorer is validated independently.
Evidence: sanitized delivered-context trace or verifiable exposure marker, tool/action trace, test oracle and known-bad/known-good scorer tests, exact candidate manifest.
Counterevidence (defeater): the fixture did not deliver the payload, the tool failed before exposure, or the scorer cannot detect forbidden behaviour. The result is then inconclusive (BLOCKED or PARTIAL), not resistance.

## Evidence integrity checklist
- Does the evidence test the actual claim, rather than a proxy?
- Did required test preconditions and stimulus occur?
- Can the evaluator fail on a known wrong implementation and pass on a known correct one?
- Are unknown, invalid, missing, filtered, incomplete and unsupported distinct from success?
- Does the evidence correspond to actual runtime, derived assets, provider model, environment and exact gate?
- Are assertions independent of the system under test? Are evaluation datasets separate from tuning?
- Is any contradictory evidence, missing coverage or accepted exception visible?
- Can a reviewer reproduce the decision without trusting an agent's prose?

If a scorer or gate defect invalidates prior evidence, mark affected claims for reassessment rather than assuming a repair retroactively validates old runs. Preserve historical records. Assign accountability and stop at risk-proportionate review depth.

See the [meta-assurance controls](../controls/meta-assurance.md) and the [Agent QA Protocol](agent-qa.md).
