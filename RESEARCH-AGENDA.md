# Research agenda

Proposed questions, not established contributions. Distinguish adoption feasibility, defect discovery, defect prevention, and assurance-evidence validity. Avoid tuning on final test data.

## Hypotheses
- H1: layered, risk-based independent assurance increases verified material defect recall and evidence quality versus conventional agentic review at comparable cost.
- H2: specification integrity (controlled language, approved terminology, structured requirements, decision tables and independent acceptance examples) reduces ambiguity-related implementation errors and rework.
- H3: meta-assurance reduces false-pass release decisions caused by flawed evaluators, missing exposure, stale evidence, incomplete scope and non-equivalent environments.
- H4: compositional assessment and impact-based evidence reuse improve cost/coverage trade-offs without increasing critical integration misses versus whole-repository or arbitrary chunk review.

## Design

Separate experiments for implementation prevention and post-implementation discovery. Compare matched approaches: ordinary review, independent bug hunting, specification-driven delivery and assurance-case approaches; do not weaken the comparison approaches artificially. Keep these fixed between approaches, or report each difference as a confound: the model, harness and tool access; the code revision; what may be executed; the time and token budget; and the review instructions. Randomize or counterbalance the order of tasks and repeated runs, measure variance, preregister outcomes and thresholds, and, where feasible, use independent adjudicators who do not know which approach produced a result. Report all outcomes, including missing and inconclusive tests.

Development examples: synthetic defect families and appropriately authorized, anonymized historical examples. Use vulnerable/fixed/clean variants. Hold out independent defect families and projects/versions; known historical issues are not a blind set. Avoid leaking issue titles/fixes/oracles into discovery agents for blind tasks. Domain experts establish reference answers and dispute resolution.

Measures: verified defect recall/precision and critical miss rate on known labelled cases, false positives/false blocks, evidence validity, task completion, reproducibility, ambiguity/rework, time/cost, repeated-run consistency, graph coverage and missed cross-unit interactions. For open-ended real-product audits the total defect count is unknown; report verified findings and coverage, never recall as a percentage of all defects. Use appropriate uncertainty estimates and sample sizes, not a universal two-run sufficiency rule.

## Prospective feasibility studies

Conduct authorized real-world feasibility studies separately from blind benchmarks. Separate known regression cases from newly discovered findings. Freeze control/version and budget before assessment; document justified amendments prospectively. Independently verify findings before scoring them. No claims of framework superiority or causal AI attribution from a single study. Use findings to refine development controls, then evaluate on independent held-out cases.
