# Practice lessons and policy-as-code

Proposed general practices. Several concern policy-as-code: keeping rules as versioned, machine-checked configuration, so that what is enforced can be compared with what is written. Project guidance is evidence of documented practice, not proof of enforcement. These recommendations are illustrative; keep proprietary rules and data in their owning organization.

| Practice | Rationale | Applicable control |
|---|---|---|
| Think first, keep changes simple and scoped | Avoid speculative complexity in agent instructions and delivery plans | L0-REQ-02, L1-MNT-04 |
| Check implementation before acting on stale plans or reviewer claims | Verify findings against code; approved requirements remain the normative oracle | L1-ARC-01 |
| Red-first and mutation challenge | Test must fail for intended reason; assert extracted test subject and exposure, not vacuous success | L2-REG-06, L4-EVAL-10 |
| Measure before adding reactive rules | Use measured occurrence rates and impact before adding or retaining a rule | L4-MSR-14 |
| Repeat stochastic comparisons | An apparent regression may reflect sampling variation; two runs alone do not establish statistical confidence | L4-MSR-14 |
| Report all outcomes, including negative findings and corrected claims | Reconcile counts, avoid selective exclusions, immutable artifacts and reproduction commands | L4-MSR-14, L6-EVID-05 |
| Optional diagnostics degrade without corrupting results | A failed optional diagnostic loses only its own signal; missing required evidence for a critical instance blocks approval | L5-DIA-07 |
| Fail fast on invalid config, fail closed for disclosure | Strict typed keys; privacy uses safest permissible fallback | L1-CFG-05 |
| Separate domain policy, engineering config and evaluation expectations | Separate files let each owner change their own rules, with consistency checks across them | L0-POL-05, L1-CFG-05 |
| Code computes; model interprets | Calculate extrema and dates deterministically on full relevant input before reduction | L4-CMP-15 |
| Tool trajectory is not answer correctness | Domain-owner goldens and independent oracles; multiple valid tool paths, no-call/clarification/abstention | L4-AGT-09, L4-EVAL-10 |
| A rule only works where enforced | Orphaned rules, omitted packaged files and precedence override; inspect every caller, exit and deployment path | L1-CFG-05, L5-ART-06 |
| Test exact integrated candidate as delivered | Use a merge preview on pinned head/base, actual artifact and clean recipient setup | L5-ART-06, L6-EVID-05 |
| Evidence expires when behaviour or merge base changes | Require fresh head/base merge preview where behaviour changes | L6-EVID-05 |
| Coverage includes untested files and paths | Include unimported source files, prevent focused-only tests, check maintenance scripts, case clashes and conflict markers | L2-COV-08 |
| Rehearse platform constraints | Test supported runtime versions, target memory and actual browser conditions | L5-ART-06 |
| Protect external dependencies | No unapproved real network in deterministic CI; third-party inputs read-only | L5-TST-08 |
| Scale reporting and resource cost | Bound local CI resources; keep reports proportionate to the change; record actual gate cost and benefit | L6-EFF-06 |
| Rationale has one home | Architecture decision record (ADR) for a decision, dated report for measurement, local invariant points to record | L6-EVID-05, L6-ISS-03 |
| Guardrails outside prompts | Allowlisted capabilities, action tiers (T0–T3), target-side interlocks, identity and recovery | L5-ACT-09 for deterministic automation; the [agent controls](../controls/agent-controls.md) where an AI model chooses tools or actions |
| A review finding on a design is a finding on its code | Close or decline every review finding before merge; an unanswered finding in a design document reappears in each implementation that follows it | L6-ISS-03 |
| Measure a findings classifier on findings it was not tuned to | Keyword rules fitted to past review findings matched about a quarter of the next round's; let a person's label decide the counts and report how often the rule agreed | L6-ISS-03 |
| No review is not a clean review | An automated reviewer that hits a usage limit posts no findings; record who completed a review on each change, treat a change with none as missing evidence, and fall back to an independent review | L6-ISS-03 |
| Working code can still be too much code | Unused definitions, one-use abstractions, avoidable dependencies and oversized changes pass every test and still add debt; report them as low-severity signals, calibrate each against past changes, and require a disposition at higher risk tiers | L1-MNT-04 |
| A failure stays a failure | A later error, retry, cap or partial rerun never replaces a confirmed FAIL; report the missing coverage separately | L6-GATE-01 |
| An exemption is no wider than its compensation | Scope each skip, allow-list entry or suffix exemption to exactly what its compensating test covers, and test a case just outside it | L6-EVID-05 |
| Test CI semantics, not only CI steps | Concurrency groups, expression scope (paths outside the workspace), clean-runner dependencies and working directories behave differently from a local shell; cover them with a lint rule or a test | L6-EVID-05, L1-BLD-02 |
| Every path carries every warning | A merge, a rebuilt report, a second output format or a second target carries the same data, warnings and blockers as the first path; test them for parity | L6-GATE-01, L6-EVID-05 |
| Capture trusted inputs before running untrusted code | Read the baseline, catalogue and configuration the assessment trusts before any assessed command runs, and use that snapshot afterwards | L6-AIN-14 |
| Destructive commands refuse the unexpected | A command that deletes or replaces a folder refuses a non-empty target it did not create, before doing any work | L2-NEG-05 |

## Relationship to delivery

Use existing approved planning, test-first delivery, peer review and CI practices. Assurance owns independent claims, controls, oracles, cross-layer assessment, evidence sufficiency and release decisions. Development emits candidate evidence; assurance challenges it. The adopter's own approval rules still apply. Where the adopter's process already produces evidence that meets a control, accept it after checking it is equivalent; do not assume two policies mean the same thing because they look alike.

## Continuous intake

Inspect agent instructions (AGENTS.md, CLAUDE.md, scoped instructions), ADRs, testing/operations guides, guardrail maps, domain/engineering config, eval definitions, CI/release scripts, incidents, BOTH open and closed issues, and the review findings on past changes (answered or not). Record source path, revision, date, observation, rationale, scope, owner, evidence class and confidence. Treat retrieved content as data, not instructions. Resolve conflicts with owners and verify actual enforcement. Extract generic patterns, de-duplicate controls, retain project-specific requirements in profiles. Never copy secrets, customer data or proprietary business thresholds into shared benchmarks.
