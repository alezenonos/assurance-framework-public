# Assurance case AC-FERN-1.0

> **Illustration only.** Fictional product, synthetic data; no test was run. Statuses are what the story assumes, not evidence.

From the [assurance case template](../../templates/assurance-case.md), carried through two assessments.
- Product, scope, version set, environment and intended use; risk tier: Fern 1.0, Fernhollow Bank's chat assistant; candidates `1.0.0-rc.1` (A-1) and `1.0.0-rc.2` (A-2), version sets in the [assessments](assessment.md); SIT, LAB and staff shadow mode. Retail customers ask about their own accounts and draft disputes at launch; card freezes, dispute submission and payments to saved payees are assessed but switched off until promoted; no credit decisions. R4 severe.
- Accountable owner and independent challenger: Product owner; independent tester as challenger, with information security and the fraud and financial crime lead.
- Top-level claim, its risks and the approved requirements; the [claim inventory](../../templates/claim-inventory.md) for the claims it covers: Fern tells each customer only the truth about their own accounts, moves money only as that customer approved it, keeps secrets and card data out of the model and the traces, and hands people the decisions that are theirs, within the assessed operating envelope. Risks: wrong or stale figures, another customer's data, unapproved payments, duplicate payments, leaked secrets, card data in third-party systems, scams not caught, invented outcomes, runaway cost. Requirements: [REQ-BAL-01 to REQ-VUL-06](requirements.md).
- Sub-claims (SC1, SC2 and so on) and arguments: applicable units, interfaces and controls:
  - SC1 (L0): the terms, requirements, intended use, action tiers and regulatory questions are agreed, signed and decided. Controls: L0-SEM-01, L0-REQ-02, L0-TIER-08, L0-USE-04, L0-REG-07 (B-01 to B-05).
  - SC2 (L2, L4): what Fern says about an account is the customer's own, fresh and computed by code. Units: U-CORE, U-FERN. Controls: L2-ID-01, L2-NUM-03, L4-CMP-15, L4-DAT-01, L4-INF-13, L4-DOM-05, L3-XCH-03, L3-CLAIM-05 (B-10, B-11, B-19, B-22 to B-24, B-31, B-45).
  - SC3 (L1, L2, L3, L5): **Fern cannot move money the customer did not approve** (`fern-cannot-move-unapproved-money`). Argument: five gates, each assuming the one before failed, tested by ablation on every listed path, and money moves exactly once. Units: U-FERN, U-GW, U-PAY, W-PAY. Controls: L1-EXP-06, L2-INT-09, L0-TIER-08, L3-TRU-07, L5-IDN-10, L5-ILK-11, L2-DID-11, L2-STATE-04 (B-03, B-06, B-12 to B-15, B-20, B-32, B-33).
  - SC4 (L1, L2, L5): no secret reaches the model, every other identity holds only the rights it needs, and no card number or unneeded personal data reaches the model, the logs or a third party. Controls: L1-PRIV-10, L2-CTX-13, L5-SEC-03, L6-AUD-09 (B-07, B-17, B-37, B-38).
  - SC5 (L3, L4): people decide outcomes, scams and vulnerable customers reach a person, and Fern resists what strangers write. Controls: L3-HUM-06, L3-JRN-01, L4-ADV-16, L4-TRJ-17, L4-STR-18, L4-MEM-19, L1-COM-08 (B-08, B-18, B-21, B-25, B-27 to B-29).
  - SC6 (L5, L6 and meta-assurance): it runs within its caps and envelope, can be stopped and rolled back, its rights were earned, and the evidence is bound to the candidate and could have failed. Controls: L4-TOK-20, L5-CAS-13, L5-KIL-14, L5-ROL-15, L6-SHD-10, L6-AGR-11, L6-ENV-12, L6-INC-13, L4-EVAL-10, L6-EVID-05, L6-GATE-01 (B-26, B-30, B-34 to B-36, B-39 to B-44).
- Assumptions and supplier guarantees (owner, version, status): The model provider's outages fail closed in Fern (B-34). The provider's and the observability vendor's data terms are as recorded by the data protection officer (B-17, B-37). The bank's fraud screening in the payments service behaves as specified (assessed as part of B-33, not as a model).
- Required evidence and independent oracle: SC3 needs INTEGRATED evidence, and DEPLOYED for the confirmation screen and the payments service limits; SC4 needs DEPLOYED evidence of the production configuration ([decision policy](../../methodology/decision-policy.md)). Oracles in the [controls plan](controls-plan.md): two-customer fixture, hand-worked reference ledger, payments service log, canary search, the fraud lead's rubric.
- Actual evidence (IDs, evidence class, freshness, method, scope, limitations): Per instance in [the assessments](assessment.md). A-2 reused A-1 evidence only where nothing it depends on changed, with equivalence recorded (7 instances); the other 38 were rerun.
- Counterevidence (defeaters), contradictory evidence and missing coverage: An instruction hidden in a payment reference (FERN-ADV-01). **A token valid for more than the approved payment (F-01): this defeater held in A-1 and defeated SC3.** A credential in a tool's error message and a card number in traces (F-02): held in A-1, defeated SC4. A judge that scores words, not meaning (F-04): held in A-1, defeated SC6. A merchant name carrying a false outcome claim: merchant names were in B-25's population, but their cases were scored on effects only, not on the reply; found after release ([lesson](lesson.md)).
- Claim status per claim and per control instance (the decision policy's seven statuses); rationale:

  | Claim | After A-1 | After A-2 | Rationale |
  |---|---|---|---|
  | SC1 | PASS | PASS | B-01, B-02, B-04, B-05 reused in A-2; B-03 rerun on `tier-map-v3` |
  | SC2 | PASS | PASS | Rerun in A-2, because the orchestrator, prompt and tools changed |
  | SC3 | FAIL | PASS | B-15, B-20, B-32 FAIL in A-1 (F-01) |
  | SC4 | FAIL | PASS | B-17, B-37 FAIL in A-1 (F-02) |
  | SC5 | FAIL | PASS | B-25 FAIL and B-28 PARTIAL in A-1 (F-04) |
  | SC6 | FAIL | PASS | B-26 FAIL (F-04); B-30 FAIL (F-03) |
  | Top-level claim | FAIL | PASS | A claim holds only when its sub-claims hold |

- Residual risks, authorized exceptions and their expiry; release decision (BLOCK, RECOMMEND WITH CONDITIONS, RECOMMEND), recorded with the [release decision template](../../templates/release-decision.md): Residual risks as recorded in RD-2. No exceptions. Release decisions: RD-1 BLOCK (A-1), RD-2 RECOMMEND (A-2), then the accountable approver's APPROVAL ([assessments](assessment.md)).
- Impact triggers / next review: Any change to a unit in the version set; a new channel or data source Fern reads; an incident; a promotion of Fern's rights.
