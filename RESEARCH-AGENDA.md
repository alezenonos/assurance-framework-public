# Research agenda

**In short:** the questions the framework still has to answer with evidence, stated as testable hypotheses.

> [!NOTE]
> Proposed questions, not established contributions.

Distinguish adoption feasibility, defect discovery, defect prevention, and assurance-evidence validity. Avoid tuning on final test data.

## Hypotheses
- H1: layered, risk-based independent assurance increases verified material defect recall and evidence quality versus conventional agentic review at comparable cost.
- H2: specification integrity (controlled language, approved terminology, structured requirements, decision tables and independent acceptance examples) reduces ambiguity-related implementation errors and rework.
- H3: meta-assurance reduces false-pass release decisions caused by flawed evaluators, missing exposure, stale evidence, incomplete scope and non-equivalent environments.
- H4: compositional assessment and impact-based evidence reuse improve cost/coverage trade-offs without increasing critical integration misses versus whole-repository or arbitrary chunk review.

## Design

Separate experiments for implementation prevention and post-implementation discovery. Compare matched approaches: ordinary review, independent bug hunting, specification-driven delivery and assurance-case approaches; do not weaken the comparison approaches artificially. Keep these fixed between approaches, or report each difference as a confound: the model, harness and tool access; the code revision; what may be executed; the time and token budget; and the review instructions. Randomize or counterbalance the order of tasks and repeated runs, measure variance, preregister outcomes and thresholds, and, where feasible, use independent adjudicators who do not know which approach produced a result. Report all outcomes, including missing and inconclusive tests.

Development examples: synthetic defect families and appropriately authorized, anonymized historical examples. Use vulnerable/fixed/clean variants. Hold out independent defect families and projects/versions; known historical issues are not a blind set. Avoid leaking issue titles/fixes/oracles into discovery agents for blind tasks. Domain experts establish reference answers and dispute resolution.

Measures: verified defect recall/precision and critical miss rate on known labelled cases, false positives/false blocks, evidence validity, task completion, reproducibility, ambiguity/rework, time/cost, repeated-run consistency, graph coverage and missed cross-unit interactions. For open-ended real-product audits the total defect count is unknown; report verified findings and coverage, never recall as a percentage of all defects. Use appropriate uncertainty estimates and sample sizes, not a universal two-run sufficiency rule.

## Feature completeness and semantic repair experiments

Motivated by the two empirical preprints in [related work](RELATED-WORK.md#recent-empirical-research-on-ai-assisted-development). The following are proposed methods, not validated thresholds or new mandatory controls.

### Feature acceptance protocol

Freeze an independently approved feature inventory before implementation or audit. Give each feature a stable ID, linked requirements, risk/criticality, acceptance oracles, dependency edges and applicable cross-unit workflows. Review the inventory for omissions independently of the implementation. A feature passes only when all required acceptance criteria have adequate independent evidence and relevant dependency contracts hold. Missing implementation is FAIL when demonstrated; unavailable evidence is NOT_ASSESSED or PARTIAL according to the decision policy. Justified NOT_APPLICABLE features are excluded; never remove a difficult or unimplemented requirement to improve a metric. Report all status counts and the approved denominator. Do not infer L3 user value or L5 deployment readiness from L2 acceptance.

### Executable contract-witness protocol

For a material repair, identify the approved semantic contract (including error behaviour), independently establish the expected result, and construct a controlled stimulus that reaches the affected path. Demonstrate that the witness rejects the defective baseline and accepts an independently justified correct implementation. Include a known-good case and an unexposed case; missing exposure is inconclusive, never success. For example, inject a database failure and assert propagation or the explicitly approved fallback, not merely disappearance of a lint warning. Verify actual consumer-visible state and absence of forbidden side effects. Preserve baseline, repair, stimulus, oracle, execution evidence and gate configuration. Review changes to tests, thresholds, skips, mocks, contracts and CI rules independently; approved semantic changes require re-baselining rather than silently relaxing the oracle.

### Candidate measures

| Measure | Definition |
|---|---|
| Feature acceptance | Passed applicable required features / all applicable required features; report status breakdown and critical subset separately. |
| Specification coverage | Applicable requirements with adequate independent verification / applicable requirements. |
| Witness coverage | Applicable selected contracts with validated witnesses / all selected applicable contracts; record selection and exclusions. |
| False acceptance | Known defective cases accepted by a gate / known defective cases presented to that gate; report missing/inconclusive runs separately and never as passes. |
| Semantic repair | Independently verified correct repairs / assigned repair tasks; separate non-completion and inconclusive outcomes. |
| Verification integrity | Count unauthorized weakening of oracles, tests or gates; record reviewed legitimate changes separately. |
| Cost | Wall time, tokens, CI minutes and monetary cost per verified finding, plus total budget and critical misses. |

Zero denominators are undefined. Critical blockers cannot be averaged away. These measures are framework adaptations, not all measures used in the cited papers.

### Comparative design

Compare ordinary agentic development and CI; CI plus independent review; specification-driven delivery plus executable witnesses; and the full applicable framework. Keep model, harness, revision, task, tools and budgets matched or report confounds; use held-out independent oracles, repeated runs, randomised assignment/order and independent adjudication. Separate prevention and discovery experiments. Ablate specification, composition and meta-assurance individually; report feature acceptance, critical misses, false acceptance, defect precision/recall on labelled cases, cost and uncertainty. Use synthetic incomplete features, swallowed errors, weakened assertions and cross-unit failures, then independently held-out authorized projects. Generalization beyond exception handling is a hypothesis, not a result. Validate benchmark licences and contamination risk before use. Start with cheap deterministic witnesses in local/CI gates; reserve costly mutation or agent review for risk-triggered checks. No external benchmark execution, paid runs or production testing is authorized by this proposal.

## Prospective feasibility studies

Conduct authorized real-world feasibility studies separately from blind benchmarks. Separate known regression cases from newly discovered findings. Freeze control/version and budget before assessment; document justified amendments prospectively. Independently verify findings before scoring them. No claims of framework superiority or causal AI attribution from a single study. Use findings to refine development controls, then evaluate on independent held-out cases.
