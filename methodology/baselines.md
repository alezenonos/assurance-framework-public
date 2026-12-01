# Control baselines by risk tier

Proposed v0.1, for review by each adopter. This page answers one question: which controls must an assessment plan at each risk tier? Choose the tier with the [decision policy](decision-policy.md#2-risk-tiers-proposed-tailoring-not-legal-classification) first.

## How to use it
1. Choose the product's risk tier, R1 to R4.
2. Plan every control marked REQUIRED for that tier. A REQUIRED control may still be NOT_APPLICABLE when it genuinely does not apply (for example, the model controls for a product with no model), with a written justification.
3. Plan OPTIONAL controls when the product's risks call for them. A profile may make an OPTIONAL control REQUIRED; it may not make a REQUIRED one OPTIONAL.
4. For every planned control instance, record before testing whether it is critical (decision policy §2).

**The baseline decides what is planned; criticality decides what blocks release.** A REQUIRED control is not automatically a blocker, and an OPTIONAL control that is planned and critical blocks like any other.

A control REQUIRED at one tier is REQUIRED at every higher tier.

## R1 at a glance: personal and low-risk projects
- **Know what it is for:** intended use (L0-USE-04) and testable requirements (L0-REQ-02).
- **Build it cleanly:** a reproducible build (L1-BLD-02) and secure basics such as secrets and dependency scans (L1-SEC-03).
- **Check the behaviour that matters:** the right entity every time (L2-ID-01), negative and boundary tests (L2-NEG-05), and a regression test for every fixed bug (L2-REG-06).
- **Check what a person actually does:** the critical journeys (L3-JRN-01) on the real built artifact (L5-ART-06), with tests that never touch real external services or spend money (L5-TST-08).
- **Release on evidence and learn from misses:** the release gate (L6-GATE-01) and the learning loop (L6-ISS-03).

## Baseline table

| ID | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| L0-SEM-01 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L0-REQ-02 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L0-DEC-03 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L0-USE-04 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L0-POL-05 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L0-SCP-06 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L0-REG-07 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L1-ARC-01 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L1-BLD-02 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L1-SEC-03 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L1-MNT-04 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L1-CFG-05 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L2-ID-01 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L2-CON-02 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L2-NUM-03 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L2-STATE-04 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L2-NEG-05 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L2-REG-06 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L2-PRO-07 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L2-COV-08 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-JRN-01 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L3-ERR-02 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-XCH-03 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-UX-04 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L3-CLAIM-05 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-HUM-06 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L4-DAT-01 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-DAT-02 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-DAT-03 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-GEO-04 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L4-DOM-05 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L4-ML-06 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-ML-07 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L4-ML-08 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-AGT-09 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-EVAL-10 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-DER-11 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L4-RET-12 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-INF-13 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-MSR-14 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L4-CMP-15 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L5-RES-01 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L5-REL-02 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L5-SEC-03 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L5-REC-04 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L5-OBS-05 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L5-ART-06 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L5-DIA-07 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L5-TST-08 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L5-ACT-09 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L6-GATE-01 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L6-DRIFT-02 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L6-ISS-03 | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L6-RISK-04 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L6-EVID-05 | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L6-EFF-06 | OPTIONAL | OPTIONAL | OPTIONAL | REQUIRED |
| L6-COMP-07 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L6-REG-08 | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
