# Practice control extensions

Proposed controls; criticality per instance follows the decision policy's critical list, presumed for Default C. Verify implementation and independent evidence; documentation alone never passes.

| ID | Control | Minimum verification / acceptance | Default |
|---|---|---|---|
| L0-POL-05 | Policy ownership and semantic consistency | Inventory domain, engineering, evaluation and security rules; identify canonical source, owner, scope, approval, precedence, change triggers; compare prose and executable values; no contradictory material policies. | C |
| L1-CFG-05 | Configuration and enforcement integrity | Strict schemas reject missing/unknown/invalid required fields; safe privacy fallback; trace every policy key to actual consumer and deployment path; test precedence, unused keys and malformed config; no orphaned mandatory rules. | C |
| L2-COV-08 | Test reach and meaningful coverage | Include unimported critical files, maintenance and supported paths; detect focused-only/skipped suites and vacuous assertions; verify risk-based thresholds and explicit exclusions; test denominator completeness. | R |
| L4-MSR-14 | Measurement integrity | Predefine population, hypotheses, matched baseline, repeats and uncertainty; retain negative results and all failure categories with reconciled denominators; distinguish observed failures from proactive regression guards; version exact run and derivation. | R |
| L4-CMP-15 | Deterministic computation | Compute exact figures, date lookup, extrema, counts, ties and aggregations using verified code and relevant complete inputs before context reduction; verify units and domain interpretation; model explains rather than invents calculations. | C |
| L5-DIA-07 | Diagnostic isolation | Simulate optional tracing/judge/report/upload failure; primary service or run remains safe; missing required signals explicitly inconclusive or blocked, never green. | R |
| L5-TST-08 | Safe test execution | Deterministic tests deny unapproved external calls, mutation and spend; use fixtures and controlled local integration; approved live tests use scoped synthetic data and budgets. | C |
| L5-ACT-09 | Runtime action guardrails | Inventory capabilities and risk tiers, enforce least privilege, typed policy checks and target-side authorization/interlocks; test bypass and cross-scope attempts; approval, audit, kill switch and recovery for impactful actions; prompt alone insufficient. | C |
| L6-EFF-06 | Proportionate effective gates | Measure each gate's caught/missed defects, cost and scope; test necessity and equivalent local/CI evidence; scale depth by risk; retire redundant controls only with documented risk review and replacement where necessary. | R |

## Guardrail mapping format
For each action/control record capability, risk tier, actor, resource scope, approved policy, runtime enforcement location, bypass paths, evidence type, rollback/kill switch and residual gaps. Distinguish holds by construction (with proof of reachability), verified by test, alternative/accepted trade-off, open, and not applicable. A read-only system still needs scope and privacy controls. Shadow tests and adversarial suites do not substitute for target-system enforcement. Rehearse recovery, do not merely document it.
