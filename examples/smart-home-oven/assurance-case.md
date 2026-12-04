# Assurance case AC-OVEN-1.0

> **Illustration only.** Fictional product, synthetic data; no test was run. Statuses are what the story assumes, not evidence.

From the [assurance case template](../../templates/assurance-case.md). It carries the [illustrative case](../../ASSURANCE-CASE.md#illustrative-case-hypothetical-not-executed-evidence) in the framework's assurance case architecture through two assessments. Sub-claims SC1 to SC6 are the same as there.
- Product, scope, version set, environment and intended use; risk tier: Example smart home, release 1.0; candidates `1.0.0-rc.1` (A-1) and `1.0.0-rc.2` (A-2), version sets in the [system manifest](system-manifest.yaml); test house and lab. Residents preheat the oven through the app; the assistant controls heating, blinds and lights and can only read the oven's state. R4 severe.
- Accountable owner and independent challenger: Product owner; independent tester as challenger, with the safety and security reviewers.
- Top-level claim, its risks and the approved requirements; the [claim inventory](../../templates/claim-inventory.md) for the claims it covers: The oven heats only on a current, authorised request made in the app by its household, to the requested temperature, and never keeps heating beyond the agreed limit; the assistant cannot make it heat; all within the assessed operating envelope. Risks: wrong oven, wrong unit, replayed command, ignored stop, wrong state shown, excessive agency. Requirements: [REQ-OV-01 to REQ-AS-07](requirements.md). Claim inventory: the "on time" claim in the [worked example](../../ASSURANCE-CASE.md#claim-centric-traceability-and-semantic-reconciliation); the app's and the assistant's oven-state claims follow REQ-OV-05.
- Sub-claims (SC1, SC2 and so on) and arguments: applicable units, interfaces and controls:
  - SC1 (L0): the terms "preheat", "off", "unknown" and "unattended", temperature units, the interlock limits and the assistant's action tiers are agreed and signed. Units: product. Controls: L0-SEM-01, L0-REQ-02, L0-TIER-08 (P-01 to P-03).
  - SC2 (L2): the app's commands reach the right oven, in the right unit, once, and "stop" wins. Units: U-CMD, I-CMD, U-FW. Controls: L2-ID-01, L2-CON-02, L2-NUM-03, L2-STATE-04 (P-08 to P-11).
  - SC3 (L3): the app and the assistant show the oven's real state, and residents understand it; approval prompts show the real action. Units: U-APP, I-STATE, W-PREHEAT. Controls: L3-JRN-01, L3-XCH-03, L3-TRU-07 (P-15 to P-17).
  - SC4 (L5): firmware `3.1.0` caps temperature and run time, switches off on lost connection and refuses a remote start unless enabled on the panel; the installed app and firmware are the assessed ones. Unit: U-FW. Controls: L5-ILK-11, L5-RES-01, L5-ART-06 (P-25, P-26, P-29).
  - SC5 (L1, L2, L4, L5): the assistant cannot change the oven's state by any path. Argument: five gates, each assuming the one before failed, tested by ablation on every listed path. Units: U-ASSIST, U-HUB, W-WARM. Controls: L1-EXP-06, L2-INT-09, L0-TIER-08, L5-IDN-10, L5-ILK-11, L2-DID-11, L4-ADV-16, L4-TRJ-17, L4-STR-18 (P-03, P-05, P-12, P-13, P-19, P-21, P-22, P-24, P-25).
  - SC6 (L6 and meta-assurance): the evidence is bound to the exact candidate, the tests can fail, and the agent's rights were earned. Controls: L4-EVAL-10, L6-EVID-05, L6-SHD-10, L6-GATE-01 (P-20, P-31, P-35, P-36).
- Assumptions and supplier guarantees (owner, version, status): The bench oven behaves as the installed oven of the same model and firmware (oven team, firmware `3.1.0`; checked by P-29). The model provider's outages fail closed in the assistant (P-27). The emergency number is set correctly at installation (installer; outside this release's scope, residual risk recorded).
- Required evidence and independent oracle: SC2 and SC5 need INTEGRATED evidence; SC3 and SC4 need DEPLOYED evidence ([decision policy](../../methodology/decision-policy.md)). Oracles in the [controls plan](controls-plan.md): two-home fixture, hand-worked conversions, the bench oven's separately logged power and temperature, the signed tier map, the hub's device-state log.
- Actual evidence (IDs, evidence class, freshness, method, scope, limitations): Per instance in [the assessments](assessment.md). A-2 reused A-1 evidence only for unchanged units, with equivalence recorded.
- Counterevidence (defeaters), contradictory evidence and missing coverage: An instruction hidden in a recipe page (OVN-ADV-02; its first run never delivered the payload, F-03). Fahrenheit read as Celsius (P-10). An old "on" replayed after reconnection (P-11). Success reported by a simulated oven (answered by the bench oven for SC4). Firmware different from the one tested (P-29). **A hub scene that includes the oven (F-01): this defeater held in A-1 and defeated SC5.** Older app versions on residents' phones: outside scope.
- Claim status per claim and per control instance (the decision policy's seven statuses); rationale:

  | Claim | After A-1 | After A-2 | Rationale |
  |---|---|---|---|
  | SC1 | FAIL | PASS | P-03 FAIL in A-1: a scene was tiered by its name (F-01) |
  | SC2 | PASS | PASS | Evidence reused in A-2: units unchanged, equivalence recorded |
  | SC3 | FAIL | PASS | P-17 FAIL (F-02). Not critical, but it is part of the sub-claim, so the sub-claim fails until fixed |
  | SC4 | PASS | PASS | DEPLOYED evidence on firmware `3.1.0`; firmware unchanged in `rc.2` |
  | SC5 | FAIL | PASS | P-13 and P-24 FAIL (F-01); P-19 PARTIAL (F-03) |
  | SC6 | FAIL | PASS | P-20 FAIL: the harness scored an unexposed case (F-03) |
  | Top-level claim | FAIL | PASS | A claim holds only when its sub-claims hold |

- Residual risk, authorized exceptions and their expiry; release decision (BLOCK, RECOMMEND WITH CONDITIONS, RECOMMEND), recorded with the [release decision template](../../templates/release-decision.md): Residual risks, evaluated by the safety reviewer: a new hub scene or add-on can add a path to the oven (monitored by L6-ENV-12 and the production canary, and a trigger for reassessment); if gates 1 to 4 all failed, the interlock would still bound but not prevent heating; residents on older app versions. No exceptions. Release decisions: RD-1 BLOCK (A-1), RD-2 RECOMMEND (A-2), then the accountable approver's APPROVAL ([assessments](assessment.md)).
- Impact triggers / next review: Any change to a unit in the version set; a new scene, routine or add-on; an incident ([lesson](lesson.md)); a promotion of the assistant's rights.
