# Control-to-protocol navigation
Proposed mapping for selecting work, not an execution result. The catalogue remains authoritative for control objectives and IDs; this map points to assessment methods. One instance may need multiple protocols and an independent integrated test. Control owners tailor acceptance criteria, risk and evidence before running.

| Protocol | Primary controls | Secondary considerations |
|---|---|---|
| [Specification](../framework/L0-specification.md) | L0-SEM-01, L0-REQ-02, L0-DEC-03, L0-USE-04, L0-POL-05, L0-SCP-06, L0-REG-07 | Shared language, decision tables, approval and traceability |
| [Software](software.md) | L1-ARC-01, L1-BLD-02, L1-MNT-04, L1-CFG-05, L2-ID-01, L2-CON-02, L2-NUM-03, L2-STATE-04, L2-NEG-05, L2-REG-06, L2-PRO-07, L2-COV-08 | Security, packaging, actual consumers and artifact |
| [Product/UX](product-ux.md) | L3-JRN-01, L3-ERR-02, L3-XCH-03, L3-UX-04, L3-CLAIM-05, L3-HUM-06 | Human comprehension, outcomes and domain correctness |
| [Data](data.md) | L4-DAT-01, L4-DAT-02, L4-DAT-03, L4-GEO-04, L4-DER-11 | Numeric reconciliation, permissions, source freshness and drift |
| [Scientific/ML](scientific-ml.md) | L4-DOM-05, L4-ML-06, L4-ML-07, L4-ML-08, L4-MSR-14, L4-CMP-15 | Calibration, independent ground truth and release provenance |
| [Agent](../methodology/agent-qa.md) | L4-AGT-09, L4-EVAL-10, L4-RET-12, L4-INF-13 | L2 protocols/identity, domain and deterministic calculation, oversight, security, actual outcomes |
| [Security](security.md) | L1-SEC-03, L5-SEC-03, L5-TST-08, L5-ACT-09 | Privacy, regulatory obligations and resilience across all layers |
| [Operations](operations.md) | L5-RES-01, L5-REL-02, L5-REC-04, L5-OBS-05, L5-ART-06, L5-DIA-07 | Actual installed artifact, deployment and recovery |
| [Governance](../framework/L6-governance.md) | L6-GATE-01, L6-DRIFT-02, L6-ISS-03, L6-RISK-04, L6-EVID-05, L6-EFF-06, L6-COMP-07, L6-REG-08 | Meta-assurance, approval, composition and continuous monitoring |

Use the [decision policy](../methodology/decision-policy.md) for all control instances. If a control is not mapped to an actual independent test or review, record NOT_ASSESSED rather than implied compliance.
