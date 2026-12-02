# Scientific and ML QA
**Purpose:** test whether numerical, statistical, scientific or learned conclusions are defensible for the intended use. Primary layers: L4B (domain assurance) and L4C (predictive model assurance); domain expertise required. Not limited to ML.
**Controls covered:** L4-DOM-05, L4-ML-06, L4-ML-07, L4-ML-08, L4-MSR-14, L4-CMP-15 (see the [control map](control-map.md)).
**Inputs:** intended population, outcome/label definition, independent reference, study design, inclusion/exclusion, hypotheses, comparison models, data lineage, artifact versions, risks, tolerances and preregistered evaluation.

| Family | Method / independent oracle | Acceptance |
|---|---|---|
| Domain logic | Qualified expert approves definitions, equations, units, limitations; analytical or independently computed goldens incl. extremes | Correct domain results and interpretation; ratios distinguished from probabilities |
| Study design | Freeze protocol, justify sample/power, confounders, missingness, representativeness and uncertainty; preserve negative results | Claims bounded by design; no post-hoc criteria presented as planned |
| Leakage | Check feature availability at decision time, target-derived features, entity/site/spatial/time grouping, duplicates; inspect all preprocessing | No material leakage; transformations fit training only |
| Split/tuning | Separate training, tuning, calibration, locked evaluation; nested selection as needed; external/out-of-time/site testing | No threshold choice on reported evaluation cohort; independent holdout protected |
| Comparison models | Matched comparison to a simple model, the current champion and relevant standard practice; test confounds | Predeclared meaningful improvement or noninferiority; a missing incumbent is not treated as a first release |
| Accuracy and calibration | Appropriate metrics (mean absolute error (MAE) or median absolute percentage error (MdAPE) for regression; sensitivity and specificity, positive and negative predictive value (PPV, NPV), and area under the ROC or precision–recall curve (AUROC, AUPRC) for classification, as relevant); calibration curves, interval coverage/width, tails, abstention | Thresholds justified by harms/use; report uncertainty, sample and prevalence |
| Subgroups | Risk-relevant strata, worst-group performance, confidence intervals, missingness, fairness/legal review | No unsupported cohort or hidden severe disparity; limits and mitigation |
| Robustness | Perturb inputs, rare cases, missing features, out-of-distribution, unit/vintage shifts; counterfactual stability and reproducible seed variation | Safe abstention or degradation; no false certainty |
| Serving and release | Verify actual trained artifact, full feature table digest, versions, preprocessing parity, metadata bins, rounding, consumer contract; negative gate tests | Candidate and verified evidence match; no stale/substituted data or skipped comparison |
| Monitoring | Drift, label lag, calibration/outcome feedback, trigger/retraining plan, rollback and independent promotion | Evidence freshness, alert ownership, controlled changes |

**Metrics:** fit to task, not generic AUC; clinical outcomes or financial harms where applicable; confidence bounds and subgroup denominators, utility/cost, false negative/positive harms. Multiple seeds alone do not ensure generalization. **Gate:** preapproved independent validation, risk/subgroup/utility criteria and exact serving compatibility; no critical leakage, unsupported conclusions or invalid provenance. References NIST AI RMF, ISO/IEC 23894; healthcare and banking profiles add obligations.
