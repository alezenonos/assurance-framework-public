# L4 — Data, domain and AI assurance

> **Question:** Is the intelligence defensible for its intended use? Apply the relevant parts (L4A to L4D) independently.

**In the oven example:** the assistant is attacked through every channel it reads, and results are judged by group, never averaged: 3 failures in 20 high-impact requests stop go-live even at a 99.4% overall pass rate. [Read the step](../handbook/smart-home-oven.md#7-l4-evaluate-the-assistant).

## L4A — Data quality
Define schema and semantic data contracts, units, source identities, time/vintage, freshness, coverage, completeness, validity, consistency, duplication, licensing, retention and lineage. Profile distributions, detect upstream changes even if field names/values remain unchanged, quarantine invalid or incompatible data. Distinguish observation time, retrieval time and effective time. Verify data/model compatibility at the serving boundary.

## L4B — Domain assurance
Domain experts approve substantive rules, source precedence, uncertainty, limitations and claims. Compare to independent authoritative references, not only derived copies. Quantify the coverage of the evidence behind each claim (population, time and, where relevant, area); incomplete support must not yield confident absence. Maintain golden cases separate from scientific holdouts.

## L4C — Predictive model assurance
- Declare intended population, unsupported cases, objective, comparison models, loss and evaluation plan before tuning.
- Split training, calibration, tuning and locked evaluation by time, entity and geography as relevant. Prevent leakage (including point-in-time feature availability and repeated use of test data). External or prospective validation when feasible.
- Report accuracy, bias, tail errors, subgroup metrics, sample counts, uncertainty/calibration, width, coverage, abstention and served-population performance. Compare with the incumbent and a simple comparison model; test rare cases and out-of-distribution inputs.
- Quantify sensitivity, counterfactual stability and feature value; independently assess explanations. Verify rounding, range ordering, numeric limits and all real wire representations against consumers.
- Pin artifact, features, training data, maps, dependencies, configuration and evaluation. Challenger validation and controlled promotion; monitor drift and outcomes with label delay accounted for.
- Choose metrics that fit the task and its harms, with domain experts; domain profiles list field-specific metrics.

## L4D — Agentic AI assurance
Evaluate tools deterministically and agent outcomes probabilistically. Use independently authored tasks with required facts, acceptable alternative tool trajectories, arguments, state, permissions and grounding. Score task success, argument/identity accuracy, necessary tool selection and order, completeness, unsupported claims, false reassurance, abstention, prompt injection, recovery, latency and cost; [L4-TOK-20](../controls/model-usage-controls.md#token-and-cost-envelope-l4-tok-20) sets the pass conditions for tokens and cost per successful task. Repeat runs: report pass@1, probability at least one succeeds (pass@k) versus all k succeed (pass^k), with model/harness versions, sample size and uncertainty. Use human adjudication for material disagreements; judge models alone are insufficient. Where a model chooses tools or actions, the [agent controls](../controls/agent-controls.md) set the pass conditions (action tiers, runtime gates, go-live evidence, containment); L4-ADV-16, L4-TRJ-17, L4-STR-18 and L4-MEM-19 belong to this layer.

## Gate
Applicable quality and model/agent thresholds predeclared and met; no material leakage, incompatible vintage, unsupported high-impact claims or unapproved data use. Independent benchmark and model release evidence; evaluate risk subgroups and abstentions. Unknown evidence is not pass. NIST AI RMF, ISO/IEC 23894 and AI testing guidance inform this layer.

## Agent-specific QA protocol
The [Agent QA Protocol](../methodology/agent-qa.md) says how to test L4D together with all the other layers; the agent controls say what must pass. Grade actual outcome, trajectory, state, safety and repeated reliability independently; validate the grader, terminal state, exposure and version identity before crediting a pass.

## Controls
The controls of this layer, in the order of the [baseline](../methodology/baselines.md), which says when each must be planned:
- [L4-DAT-01](../controls/README.md) Semantic freshness
- [L4-DAT-02](../controls/README.md) Data consistency
- [L4-DAT-03](../controls/README.md) Provenance & rights
- [L4-COV-04](../controls/README.md) Evidence coverage
- [L4-DOM-05](../controls/README.md) Domain validity
- [L4-ML-06](../controls/README.md) Independent validation
- [L4-ML-07](../controls/README.md) Served model validity
- [L4-ML-08](../controls/README.md) Model release contract
- [L4-AGT-09](../controls/README.md) Agent evaluation
- [L4-EVAL-10](../controls/meta-assurance.md) Evaluator and test validity
- [L4-DER-11](../controls/meta-assurance.md) Derived artifact provenance
- [L4-RET-12](../controls/meta-assurance.md) Retrieval readiness and utility
- [L4-INF-13](../controls/meta-assurance.md) Information sufficiency and reduction
- [L4-MSR-14](../controls/practice-controls.md) Measurement integrity
- [L4-CMP-15](../controls/practice-controls.md) Deterministic computation
- [L4-ADV-16](../controls/agent-controls.md#l4-adv-16-adversarial-goal-pressure-and-injection-suite) Adversarial goal-pressure and injection suite
- [L4-TRJ-17](../controls/agent-controls.md#l4-trj-17-trajectory-rules) Trajectory rules
- [L4-STR-18](../controls/agent-controls.md#l4-str-18-risk-stratified-evaluation) Risk-stratified evaluation
- [L4-MEM-19](../controls/agent-controls.md#l4-mem-19-memory-and-context-integrity) Memory and context integrity
- [L4-TOK-20](../controls/model-usage-controls.md#token-and-cost-envelope-l4-tok-20) Token and cost envelope
