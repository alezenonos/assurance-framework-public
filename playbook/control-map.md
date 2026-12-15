# Control-to-protocol navigation
Proposed mapping for selecting work, not an execution result. The catalogue remains authoritative for control objectives and IDs; this map points to assessment methods. One instance may need multiple protocols and an independent integrated test. Control owners tailor acceptance criteria, risk and evidence before running.

| Protocol | Primary controls | Secondary considerations |
|---|---|---|
| [Specification](../framework/L0-specification.md) | L0-SEM-01, L0-REQ-02, L0-DEC-03, L0-USE-04, L0-POL-05, L0-SCP-06, L0-REG-07, L0-TIER-08 | Shared language, decision tables, approval and traceability |
| [Software](software.md) | L1-ARC-01, L1-BLD-02, L1-MNT-04, L1-CFG-05, L1-FIT-09, L2-ID-01, L2-CON-02, L2-NUM-03, L2-STATE-04, L2-NEG-05, L2-REG-06, L2-PRO-07, L2-COV-08 | Security, packaging, actual consumers and artifact |
| [Product/UX](product-ux.md) | L3-JRN-01, L3-ERR-02, L3-XCH-03, L3-UX-04, L3-CLAIM-05, L3-HUM-06, L3-TRU-07, L3-ACC-08, L3-AID-09, L3-CHO-10, L3-EXIT-11, L3-PAY-12, L3-PRC-13, L3-CSP-14 | Human comprehension, outcomes and domain correctness |
| [Data](data.md) | L4-DAT-01, L4-DAT-02, L4-DAT-03, L4-COV-04, L4-DER-11 | Numeric reconciliation, permissions, source freshness and drift |
| [Scientific/ML](scientific-ml.md) | L4-DOM-05, L4-ML-06, L4-ML-07, L4-ML-08, L4-MSR-14, L4-CMP-15 | Calibration, independent ground truth and release provenance |
| [Agent](../controls/agent-controls.md) (method: [Agent QA Protocol](../methodology/agent-qa.md)) | L4-AGT-09, L4-EVAL-10, L4-RET-12, L4-INF-13, L1-EXP-06, L1-COM-08, L2-INT-09, L2-MSG-10, L2-DID-11, L2-OUT-12, L4-ADV-16, L4-TRJ-17, L4-STR-18, L4-MEM-19, L4-TOK-20, L6-SHD-10, L6-ENV-12 | L2 protocols/identity, domain and deterministic calculation, oversight, security, actual outcomes |
| [Security](security.md) | L1-SEC-03, L1-PRIV-10, L2-CTX-13, L5-SEC-03, L5-TST-08, L5-ACT-09, L1-SUP-07, L5-IDN-10, L5-ILK-11, L5-EXE-12 | Privacy, regulatory obligations and resilience across all layers |
| [Operations](operations.md) | L5-RES-01, L5-REL-02, L5-REC-04, L5-OBS-05, L5-ART-06, L5-DIA-07, L5-CAS-13, L5-KIL-14, L5-ROL-15 | Actual installed artifact, deployment and recovery |
| [Governance](../framework/L6-governance.md) | L6-GATE-01, L6-DRIFT-02, L6-ISS-03, L6-RISK-04, L6-EVID-05, L6-EFF-06, L6-COMP-07, L6-REG-08, L6-AUD-09, L6-AGR-11, L6-INC-13, L6-AIN-14, L6-TPA-15, L6-CHG-16 | Meta-assurance, approval, composition and continuous monitoring |

The [agent controls](../controls/agent-controls.md) apply to systems in which an AI model chooses tools or actions; the Test section of each agent control is its procedure, wherever its row is above. For those systems they supersede L5-ACT-09, which is then recorded NOT_APPLICABLE and stays in the Security row for deterministic automation; its recovery clause is carried by L5-REC-04, which includes reversal or compensation of automated actions.

Use the [decision policy](../methodology/decision-policy.md) for all control instances. If a control is not mapped to an actual independent test or review, record NOT_ASSESSED rather than implied compliance.
