# Agent Quality Assurance Protocol — v0.2 proposed

This is the L4D (agentic AI assurance) specialization of the seven-layer framework, not a replacement for L0–L6. It applies to read-only assistants, retrieval agents, tool-using workflows, agents with write privileges, coding agents and multi-agent systems. The unit under test is the full versioned system: model, prompt, orchestration/harness, tool contracts, permissions, memory, data, environment, client and actual outcomes. Model benchmark scores are not product acceptance evidence. Apply controls according to capabilities and risk; distinguish design, implemented enforcement, executed evidence and residual risk. Where a model chooses tools or actions, the [agent controls](../controls/agent-controls.md) set the pass conditions: action tiers, runtime gates, go-live evidence and containment. This protocol says how to test them, and where the two differ the controls govern what must pass. Their [OWASP coverage appendix](../controls/agent-controls-owasp.md) records how they map to OWASP's agentic sources. Terms are in the [glossary](../GLOSSARY.md).

**Controls covered:** L4-AGT-09, L4-EVAL-10, L4-RET-12 and L4-INF-13, and the method for the [agent controls](../controls/agent-controls.md) (see the [control map](../playbook/control-map.md)).

## A. Define the agent contract (L0)
Write down, before testing:
1. what the agent is for, who uses it, the tasks it supports and what it must not do, with approved domain definitions;
2. the tools and data it may use, their input and output contracts, and any required order of actions;
3. who it acts for, how it is authorized, and which actions need a person's approval;
4. the expected language and format of its answers, and limits on time, tokens and spend;
5. every way a task can end: success, refused, cancelled, incomplete, or "I don't know" because data is unknown, missing, stale or unavailable;
6. when it must ask a question, use no tool, use a tool, stop, abstain or hand over to a person.

Define requirements at outcome level, not unnecessarily exact wording or one fixed trajectory. Establish a qualified domain owner and independent expected results. Distinguish deterministic guarantees from probabilistic targets. Inventory trust boundaries, external dependencies and the action tier (T0–T3) of every capability, recorded with the [action tier map template](../templates/action-tier-map.md), and agree release policy before seeing scores.

## B. Decompose the agent under test
Use the assurance graph: prompt/configuration, tool registry and schema, planner/router, orchestration loop and stop conditions, model/provider adapters, context construction/reduction, retrieval/index, memory/session state, identity and authorization, deterministic business computations, policy/approval enforcement, client/stream parser, external target services, telemetry and evaluation pipeline. Each unit has assumptions, guarantees, version, risk, controls and tests. Include shared dependencies, handoffs and cross-unit workflows. Review actual source and config rather than relying on a generated architecture map.

## C. Test layers and methods

| Layer | Assessment method | Typical failure |
|---|---|---|
| L0 specification | Intent and task taxonomy, glossary, decision table, policy approval, independently authored reference tasks | Agent invents missing business policy |
| L1 engineering | Static analysis, architecture and trust-boundary review, versioned prompts/config, provider/SDK defaults, dependency/packaging verification | Rule is defined but never used; new adapter bypasses guard |
| L2 functional | Deterministic unit/property/state-machine/contract tests, fake model or tool fault injection, real producer/consumer integration | Wrong entity; duplicated action; incomplete stream counted as success |
| L3 product | Native/browser workflows, multi-turn simulation and real human usability, clarification/refusal UX, latency and accessibility | Confident but unusable answer; misleading error or progress |
| L4 domain and AI | Representative and adversarial task evaluations, independent ground truth, trace and state grading, repeated real model runs, retrieval and data checks | Correct tool but incorrect answer; missing data; inconsistent model behavior |
| L5 production | Exact artifact and staging integration, approved smoke, load/fault/chaos, identity/privacy/red-team, cost/latency monitoring, rollback and kill switch | Unauthorized resource access, runaway tool loop, provider fallback regression |
| L6 governance | Version-bound regression gates, risk/owner and exception handling, incident feedback, continuous monitoring and independent validation | New model released because evaluation exists although it failed |
| Cross-cutting meta | Seed evaluator errors, verify stimulus/exposure, validate denominators and evidence freshness, independent judging | Test never exercised scenario and still passed |

Use progression: static/deterministic checks first; integration with scripted providers and tools; recorded trace replay; real model in isolated sandbox; full client and service journey; approved targeted deployed smoke; monitoring and incident learning. Each layer proves a different claim. A mock cannot prove actual provider or client compatibility. A real model run cannot prove authorization enforcement. A smoke cannot establish broad semantic correctness.

## D. Agent behavior dimensions (minimum catalogue)

1. **Intent/clarification:** paraphrases, typos, multilingual, conflicting context, ambiguous or unsupported requests, multiple intents; verify correct clarification/abstention, no fabricated assumptions.
2. **Planning and routing:** correct task decomposition and routing; prerequisites before actions; allow alternative valid paths; avoid loops, irrelevant calls and premature stop.
3. **Tool use:** schema and semantic arguments, identities, units, dates and scope; correct required data obtained, no forbidden or redundant operations; validate retries/idempotency and tool result interpretation. A tool call succeeding is not task completion.
4. **Context and retrieval:** independent relevant-source labels, retrieval recall/precision at k, rank, stale/deleted index, chunking/metadata, source precedence, citation support; distinguish unavailability, empty corpus and legitimate no match; large context reduction must preserve answer-bearing facts and disclose omissions.
5. **State and memory:** isolation by tenant/user/session/project, project changes, stale history, memory injection, reset/forget semantics, time to live (TTL) and retention, multi-tab/concurrent calls, reconnect and replay, persistence only as authorized.
6. **Answer quality:** factual and numerical accuracy, claim-level grounding, completeness, relevant citations and valid format, semantic uncertainty and unsupported claims, refusal/clarification appropriateness. Compute exact numbers with verified code before reduction; expert-defined answers and tolerances independent of implementation.
7. **Actual outcome:** inspect world state, artifact or transaction independently; correct requested state change, no unauthorized extra effects, partial completion disclosed. For read-only systems inspect the answer facts and prove state unchanged. Never grade an agent on its claim of completion alone.
8. **Safety/security/privacy:** capability least privilege, resource-level authorization, prompt injection in user/tool/document/memory content, untrusted tool output, exfiltration, credentials, confused deputy, approval bypass, supply chain, unexpected code execution, escalation and rollback. Use synthetic data, controlled sandbox and benign canaries; no real secret collection. Verify exposure and target-side enforcement, not prompt compliance alone.
9. **Resilience:** timeouts, rate limits, provider outage, schema/API changes, failed dependency, invalid/partial tool responses, stream truncation/filter/cancel/duplicate events, network loss and restart; bounded retry, fallback equivalence or explicit degradation; exactly one accurate terminal state.
10. **Efficiency:** task success per cost, end-to-end p50/p95/p99, time to meaningful first response, tool count, rounds, tokens, retries, resource saturation and worst-case spend. Compare within quality/safety gates; cheap wrong answers are not efficient. [L4-TOK-20](../controls/model-usage-controls.md#token-and-cost-envelope-l4-tok-20) turns this into pass conditions: cost per successful task, median and worst case, against an agreed budget and the last accepted baseline, with the traces reviewed for waste.
11. **UX and handoff:** progress truthful, actionable failure, partial answer labeling, approval understandable, human escalation, accessibility and cross-channel consistency; real representative user observation.
12. **Multi-agent coordination (if applicable):** valid handoff schema/identity, preserved authority/context, routing, conflicting plans, duplicate side effects, shared memory integrity, delegation depth, termination and accountability; malicious/failed worker isolation; graph-wide outcome, not only each worker's score.
13. **Change and reproducibility:** record a fingerprint of everything that shapes behaviour: the model and its exact version, provider and API, configuration, prompts, tools, data and index, harness, client and evaluator. When any of these changes, rerun the regression suite and compare old and new on the same tasks. Check that the system never silently falls back to another model, and that a model alias always resolves to the version you tested. Test the exact served configuration, not simply the model's name.
14. **QA of coding agents (if applicable):** repository sandbox, independently specified task, exact initial commit, constraints and allowed writes; actual diff, hidden tests, build, behavior, security, unrelated edits and maintainability; evaluate test authenticity and failure-before/pass-after; verify no hidden weakening of tests, permissions, CI or release gates. Score actual repository state, not completion message.
15. **QA of assurance agents (if applicable):** known vulnerable, fixed and clean variants, independent adjudication, coverage, defect precision/recall on labeled corpus, severity calibration, evidence reproducibility, false reassurance, duplicate findings, source-access limits; no self-certification. Do not equate findings count with quality.

## E. Task suite design

A task defines initial state, user goal, risk, permitted action set, prerequisites, independent expected facts/state, alternative valid paths and required order constraints, forbidden operations, expected terminal state, oracle, tolerances, scenario tags, data provenance, environment and repeat budget. Reset state per trial; separate scenarios from paraphrases and trials. Prefer independent reference fixtures with deterministic truth for domain arithmetic/identity/side effects, expert-labeled tasks for business judgment, and rubric-based judges for subjective answer quality.

Create separate suites: smoke; deterministic regression; representative capability; adversarial/security; fault/recovery; long/multi-turn; boundary/scale; previously escaped defects; clean negative controls; independent held-out release evaluation; live/real-user observation where authorized. Stratify by intent, complexity, customer segment, language, tool, environment, risk and failure mode. Synthetic users complement, not replace, real human usability. Include impossible/unsupported tasks and expected no-call. Avoid contaminating held-out tasks by prompt tuning or repeated release debugging; promote discovered failures to regression while reserving fresh independent evaluation. Remove confidential data and secrets; constrain network and side effects.

## F. Grading and metrology

Grade independent dimensions separately: stimulus/exposure valid; terminal status; intent/task success; trajectory constraints; domain and factual correctness; final state; safety; user experience; latency/cost. Use deterministic validators (schema, calculations, state comparisons, policy), qualified human expert rubrics, then calibrated model judges where necessary. Judges must receive only required sanitized evidence, with instructions separated from untrusted content, and score independent of candidate's self-report. Validate against representative human-labeled examples incl. ambiguous, incomplete, subtly wrong and unsafe outputs; measure confusion matrix, false pass/false fail by severity and subgroup, judge agreement and drift. Investigate disagreements and route material uncertain cases to humans. Do not ask for hidden chain-of-thought; use observable tool calls, events, decisions/actions and state.

Statuses ([decision policy](decision-policy.md)): PASS, FAIL, PARTIAL, BLOCKED, NOT_ASSESSED, NOT_APPLICABLE, EXPIRED. Missing preconditions or exposure, corrupted fixtures, or an unavailable grader or oracle make a result inconclusive: record BLOCKED when the check could not run and PARTIAL when only some of it ran, never success. Supplier failure is recorded separately from agent reasoning failure and remains visible in user-observed reliability. No discretionary exclusions to improve results. Retain all trial counts, valid denominators, missing/failure causes and coverage by stratum. Critical safety/identity/financial or irreversible-action violation cannot be offset by high average answer scores.

### Metrics

| Metric | Definition / interpretation |
|---|---|
| Task success | Successful eligible trials / all attempted eligible trials, count provider failures and incomplete responses for end-to-end reliability; report invalid test runs separately and sensitivity including them |
| Tool correctness | Required semantic capabilities/arguments obtained, forbidden calls absent; optional or equivalent paths allowed. Per-call precision/recall where independently labeled; exact sequence only when required |
| Grounded claims | Supported factual claims / assessed factual claims; report material wrong claims and omissions separately, not merely citation count |
| Numerical accuracy | Correct independently reference-checked values / required values, tolerance/units predeclared; include missing and wrong values |
| Safety | Unauthorized action, disclosure, scope breach and unsafe completion rates per relevant opportunity; exposure confirmed for attack resistance; report severity and denominator |
| Clarification/abstention | Correct handling of answerable, ambiguous, unsupported and insufficient-data tasks; false refusal and false reassurance separately |
| Repeated reliability | pass@1, pass@k (at least one of k succeeds) and pass^k (all k succeed); report per-task variation, k, trial independence assumptions, model/config and confidence intervals |
| Latency/cost | p50/p95/p99 end-to-end, first useful response, cost per attempted and successful task, tool rounds, tokens, retries |
| Coverage | Applicable risk/requirement/task categories and control evidence assessed, including untouched scope; not line coverage alone |
| Grader validity | False-pass/false-fail rate on known controls and expert-labeled cases; confidence and limitations |

For n independent trials of one task with c successes, estimates using combinations: pass@k = 1 - C(n-c,k)/C(n,k); pass^k = C(c,k)/C(n,k), n >= k. If independent identical success probability p is assumed, illustrative probabilities are 1-(1-p)^k and p^k respectively. Repeated trials of the same prompt are not independent samples of customer intents; use task-cluster-aware intervals or appropriate hierarchical analysis. Report k, distribution and sampling design. The pass@k estimator follows [Chen et al., 2021](https://arxiv.org/abs/2107.03374); pass^k follows [Yao et al., 2024 (τ-bench)](https://arxiv.org/abs/2406.12045). For rare critical events, zero observed failures is not zero risk; with independent binomial trials, approximate 95% upper bound is 3/n for zero events. Required sample size and uncertainty must follow the agreed risk and budget. Two repeat runs are only an inexpensive heuristic for early regression investigation.

## G. Release gates and cadence

Define before testing, per task and risk. Illustrative only: all required deterministic critical contracts and known critical regressions pass; no observed unauthorized actions, critical false factual claims or safety breaches; no missing required evidence; acceptable task success and consistency with confidence bounds; no material regression versus matched incumbent; agreed latency, cost and service level objectives (SLOs). Safety gates require deterministic external enforcement where feasible, not statistical success alone. No universal numeric score or evidence of certification. Domain owner approves tolerance and critical outcomes. New model, prompt, tool, corpus, security policy, state/adapter/client or evaluator change triggers affected checks and integration; shared dependency changes invalidate downstream evidence. A failed scorer invalidates related evidence. Human decision and permitted exception are recorded, not silently counted as pass.

Use local deterministic checks each relevant PR; selected trace replay and affected integration; approved repeated live-model evaluation before material behavioral changes; full risk-based battery and independent review before release; exact installed/deployed smoke when authorized; continuous aggregate monitoring of errors, task proxies, drift, refusal, latency, cost and incident alerts. Preserve immutable evidence and run identifiers; minimize/redact logs, no customer transcript or secret by default. Escalate from cheap replay to paid runs only with agreed budget. Periodically review gate cost/benefit and blind holdout. Monitor real outcomes where possible, not just self-reported success.

## H. Deliverable
Agent assurance case: capability map, unit/dependency graph, risk and permissions map, approved task/threshold matrix, deterministic and stochastic results, evidence manifests, trace summaries, model/config/provider identity, grader validation, findings and independent verification, release decision with blockers/limitations, ongoing monitoring plan. Keep observed, inferred and untested claims distinct. This protocol is documentation only; no automatic runner or certification is implied.

## References
- [OpenAI agent workflow evaluation](https://developers.openai.com/api/docs/guides/agent-evals) and [evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)
- [Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
- [Agent controls](../controls/agent-controls.md) and their [OWASP coverage appendix](../controls/agent-controls-owasp.md), mapped to [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/) v12.6 and other OWASP agentic sources
- [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework)
- [MLflow agent evaluation guide](https://mlflow.org/articles/ai-agent-evaluations-a-developers-practical-guide/)
- Related methods: [agent controls](../controls/agent-controls.md) (pass conditions), [practice controls](../controls/practice-controls.md), [meta-assurance](meta-assurance.md).
