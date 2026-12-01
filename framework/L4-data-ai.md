# L4 — Data, domain and AI assurance

**Question:** Is the intelligence defensible for its intended use? Apply the relevant subdomains independently.

## L4A — Data quality
Define schema and semantic data contracts, units, source identities, time/vintage, freshness, coverage, completeness, validity, consistency, duplication, licensing, retention and lineage. Profile distributions, detect upstream changes even if field names/values remain unchanged, quarantine invalid or incompatible data. Distinguish observation time, retrieval time and effective time. Verify data/model compatibility at the serving boundary.

## L4B — Domain assurance
Domain experts approve substantive rules, source precedence, uncertainty, limitations and claims. Compare to independent authoritative references, not only derived copies. Quantify the coverage of the evidence behind each claim (population, time and, where relevant, area); incomplete support must not yield confident absence. Maintain golden cases separate from scientific holdouts.

## L4C — Predictive model assurance
- Declare intended population, unsupported cases, objective, baselines, loss and evaluation plan before tuning.
- Split training, calibration, tuning and locked evaluation by time, entity and geography as relevant. Prevent leakage (including point-in-time feature availability and repeated use of test data). External or prospective validation when feasible.
- Report accuracy, bias, tail errors, subgroup metrics, sample counts, uncertainty/calibration, width, coverage, abstention and served-population performance. Compare incumbent and baseline; test rare cases and out-of-distribution inputs.
- Quantify sensitivity, counterfactual stability and feature value; independently assess explanations. Verify rounding, range ordering, numeric limits and all real wire representations against consumers.
- Pin artifact, features, training data, maps, dependencies, configuration and evaluation. Challenger validation and controlled promotion; monitor drift and outcomes with label delay accounted for.
- Choose metrics that fit the task and its harms, with domain experts; domain profiles list field-specific metrics.

## L4D — Agentic AI assurance
Evaluate tools deterministically and agent outcomes probabilistically. Use independently authored tasks with required facts, acceptable alternative tool trajectories, arguments, state, permissions and grounding. Score task success, argument/identity accuracy, necessary tool selection and order, completeness, unsupported claims, false reassurance, abstention, prompt injection, recovery, latency and cost. Repeat runs: report pass@1, probability at least one succeeds (pass@k) versus all k succeed (pass^k), with model/harness versions, sample size and uncertainty. Use human adjudication for material disagreements; judge models alone are insufficient.

## Gate
Applicable quality and model/agent thresholds predeclared and met; no material leakage, incompatible vintage, unsupported high-impact claims or unapproved data use. Independent benchmark and model release evidence; evaluate risk subgroups and abstentions. Unknown evidence is not pass. NIST AI RMF, ISO/IEC 23894 and AI testing guidance inform this layer.

## Agent-specific QA protocol
[Agent QA Protocol](../methodology/agent-qa.md) operationalizes L4D together with all other assurance layers. Grade actual outcome, trajectory, state, safety and repeated reliability independently; validate the grader, terminal state, exposure and version identity before crediting a pass.
