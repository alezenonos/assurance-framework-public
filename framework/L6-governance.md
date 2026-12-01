# L6 — Continuous governance and assurance

**Question:** Can we demonstrate that quality persists? **References:** ISO/IEC 42001, NIST AI RMF, ISO 9001 principles, DORA, SRE.

- Assign an accountable product/risk owner and control owners. Separate implementer self-check, independent challenger and accountable release approval. In small teams compensate for limited separation with independent oracles, external expert review and explicit residual risk.
- Classify each change by affected risk, component, data/model revision and consumer. Run applicable controls before release; re-use evidence only when equivalence and freshness are documented.
- Maintain control catalogue, risk register, evidence register, issue lifecycle and versioned release decisions. Track remediation, verify independently, create regression tests and re-open ineffective fixes.
- Monitor source freshness/schema/semantic changes, production SLOs, model drift/outcomes, security and incident signals. Define owners, escalation and alert thresholds; do not infer safety from no alerts without monitoring coverage.
- Review incidents and escaped defects; improve the catalogue, benchmark and oracle; retire obsolete controls with rationale. Periodically assess assurance maturity and effectiveness.
- Review applicable laws, licenses, privacy and contractual obligations separately; record applicability and qualified advice. Formal certification requires separate assessment.

## Gate
Every applicable release has traceable evidence and decision; no expired or unauthorized exceptions; critical failures are escalated; production monitoring and response ownership proven. Assess monthly/quarterly as proportional to risk. DevOps Research and Assessment (DORA) delivery metrics are signals for improvement, not release gates by default; distinguish these metrics from the EU Digital Operational Resilience Act (also DORA).
Use the [decision policy](../methodology/decision-policy.md) for release gates and exceptions, and the [regulated profiles](../profiles/regulated/README.md) where applicable.
