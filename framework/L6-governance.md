# L6 — Continuous governance and assurance

> **Question:** Can we demonstrate that quality persists?
>
> **References:** ISO/IEC 42001, NIST AI RMF, ISO 9001 principles, DORA, SRE.

**In the oven example:** the assistant ran four weeks in shadow mode with no write rights before go-live, and earns only the rights its evidence supports. [Read the step](../handbook/smart-home-oven.md#9-l6-govern-it).

- Assign an accountable product/risk owner and control owners. Separate implementer self-check, independent challenger and accountable release approval. In small teams compensate for limited separation with independent oracles, external expert review and explicit residual risk.
- Classify each change by affected risk, component, data/model revision and consumer. Run applicable controls before release; re-use evidence only when equivalence and freshness are documented.
- Maintain control catalogue, risk register, evidence register, issue lifecycle and versioned release decisions. Track remediation, verify independently, create regression tests and re-open ineffective fixes.
- Monitor source freshness/schema/semantic changes, production SLOs, model drift/outcomes, security and incident signals. Define owners, escalation and alert thresholds; do not infer safety from no alerts without monitoring coverage.
- Review incidents and escaped defects; improve the catalogue, benchmark and oracle; retire obsolete controls with rationale. Periodically review how effective the gates and controls are (L6-EFF-06).
- Review applicable laws, licenses, privacy and contractual obligations separately; record applicability and qualified advice. Formal certification requires separate assessment.

## Gate
Every applicable release has traceable evidence and decision; no expired or unauthorized exceptions; critical failures are escalated; production monitoring and response ownership proven. Assess monthly/quarterly as proportional to risk. DevOps Research and Assessment (DORA) delivery metrics are signals for improvement, not release gates by default; distinguish these metrics from the EU Digital Operational Resilience Act (also DORA).
Use the [decision policy](../methodology/decision-policy.md) for release gates and exceptions, and the [regulated profiles](../profiles/regulated/README.md) where applicable.

## Controls
The controls of this layer, in the order of the [baseline](../methodology/baselines.md), which says when each must be planned:
- [L6-GATE-01](../controls/README.md) Evidence-based release gate
- [L6-DRIFT-02](../controls/README.md) Monitoring and change
- [L6-ISS-03](../controls/README.md) Learning loop
- [L6-RISK-04](../controls/README.md) Governance
- [L6-EVID-05](../controls/meta-assurance.md) Evidence-to-behaviour binding and gate equivalence
- [L6-EFF-06](../controls/practice-controls.md) Proportionate effective gates
- [L6-COMP-07](../controls/composition-controls.md) Compositional assurance and impact
- [L6-REG-08](../controls/regulated-controls.md) Controlled regulatory evidence and decisions
- [L6-AUD-09](../controls/agent-controls.md#l6-aud-09-action-audit-trail) Action audit trail
- [L6-SHD-10](../controls/agent-controls.md#l6-shd-10-shadow-mode-and-evidence-earned-rights) Shadow mode and evidence-earned rights
- [L6-AGR-11](../controls/agent-controls.md#l6-agr-11-agent-registry-and-lifecycle) Agent registry and lifecycle
- [L6-ENV-12](../controls/agent-controls.md#l6-env-12-operating-envelope-and-runtime-monitoring) Operating envelope and runtime monitoring
- [L6-INC-13](../controls/agent-controls.md#l6-inc-13-agent-incident-response) Agent incident response
- [L6-AIN-14](../controls/meta-assurance.md#assessor-integrity-l6-ain-14) Assessor integrity
- [L6-TPA-15](../controls/third-party-controls.md#third-party-product-assurance-l6-tpa-15) Third-party product assurance
- [L6-CHG-16](../controls/change-controls.md#change-integrity-l6-chg-16) Change integrity
