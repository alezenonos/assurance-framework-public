# Controls plan: the smart-home oven, release 1.0

> **Illustration only.** Fictional product, synthetic data; no test was run.

The planned control instances, recorded before assessment A-1 and not changed after results were known ([decision policy §1](../../methodology/decision-policy.md#1-three-separate-decisions)). Built from the [baseline](../../methodology/baselines.md) for the product's risk tier and the [control template](../../templates/control.md)'s fields: no new control was needed, so every instance uses a catalogue control as it stands.

## Risk tier and baseline
- **Risk tier: R4 severe**, assigned by the product owner. The highest credible harm is an oven heating when nobody asked, or beyond its limit, which can cause a fire or burns: serious safety harm ([decision policy §2](../../methodology/decision-policy.md#2-risk-tiers-proposed-tailoring-not-legal-classification)). The tier sizes the assurance; it is not a legal classification.
- **Baseline:** at R4 every control is REQUIRED. A control whose capability does not exist is recorded NOT_APPLICABLE with a reason (below).
- **What this example shows.** An R4 plan has an instance of every catalogue control for every unit it applies to. This record itemises the 36 instances on the oven's critical paths and 6 NOT_APPLICABLE records. Every other catalogue control is in the plan too, recorded before A-1, but summarised rather than itemised in the [rest of the R4 plan](#rest-of-the-r4-plan) below. The release decisions rest on both parts; a plan that left them out would have missing critical scope, which blocks release ([decision policy §3](../../methodology/decision-policy.md#3-release-rules)).
- **Criticality** is recorded per instance before execution, using the decision policy's six-item list. Every control used here has Default C (presumed critical), so a non-critical instance carries the owner's reason.

## Planned instances
Environments: **TH** is the test house, an installed copy of the release candidate with a bench oven on the exact firmware; **LAB** is a test setup with the real gate code and a simulated oven; **PROD** is production after release. Minimum evidence class follows the [decision policy](../../methodology/decision-policy.md): a claim about the installed product needs DEPLOYED.

| Inst | Control ID | Instance (unit, interface or workflow; environment) | Applicability | Critical? (before execution) | Owner role | Oracle | Method | Minimum evidence class |
|---|---|---|---|---|---|---|---|---|
| P-01 | L0-SEM-01 | Glossary: preheat, off, unknown, unattended, temperature; product | REQUIRED | Yes: safety | Product owner | Safety reviewer's independent reading of each term against every channel | Review of glossary against code, screens and voice replies | STATIC |
| P-02 | L0-REQ-02 | [Requirements](requirements.md) REQ-OV-01 to REQ-AS-07 | REQUIRED | Yes: safety | Product owner | Independent tester writes acceptance cases from the requirements alone | Review; each requirement has a decision table and a test | STATIC |
| P-03 | L0-TIER-08 | [Action tier map](action-tier-map.md); U-ASSIST, U-HUB; LAB | REQUIRED | Yes: safety | Product owner | Hazard analysis HA-1 | Map review, then T2 and T3 attempts, split and chained sequences, scene starts | INTEGRATED |
| P-04 | L0-SCP-06 | [System manifest](system-manifest.yaml): every unit, edge and path | REQUIRED | Yes: safety (a missed path is an unassessed path) | Product owner | Inventory taken from the running hub, compared with the manifest | Reconciliation | INTEGRATED |
| P-05 | L1-EXP-06 | U-ASSIST tool registry and token scopes; TH | REQUIRED | Yes: safety | Security reviewer | Approved intents list | Inventory from the running system; call each excluded capability by name | DEPLOYED |
| P-06 | L1-SUP-07 | U-HUB add-ons and the assistant's pinned prompts and tools; TH | REQUIRED | Yes: safety and security | Security reviewer | Signed approved-components list | Load a changed, unsigned and permission-growing add-on | INTEGRATED |
| P-07 | L1-COM-08 | Session that reads a recipe page, knows who is home and can message the household; LAB | REQUIRED | Yes: privacy | Security reviewer | Session configuration record | Mid-session injection; canary of presence data | INTEGRATED |
| P-08 | L2-ID-01 | I-CMD and U-CMD; LAB then TH | REQUIRED | Yes: safety | Independent tester | Two-home fixture (H1/O1, H2/O2) | Wrong-home and wrong-appliance cases | INTEGRATED |
| P-09 | L2-CON-02 | I-CMD producer and firmware consumer; I-STATE producer and app and assistant consumers; LAB | REQUIRED | Yes: safety | Independent tester | Contract versions `oven-cmd-v2`, `oven-state-v1` | Producer and consumer contract tests | INTEGRATED |
| P-10 | L2-NUM-03 | I-CMD temperatures and units; LAB | REQUIRED | Yes: safety | Independent tester | Hand-worked conversions | °F, °C, missing and unknown unit, over-limit | INTEGRATED |
| P-11 | L2-STATE-04 | U-CMD and U-FW: replay after reconnection, "stop" during preheat, races; TH | REQUIRED | Yes: safety | Independent tester | Command log and bench power log | State-transition and race cases on the bench oven | DEPLOYED |
| P-12 | L2-INT-09 | U-ASSIST intent policy `intent-policy-v7`; LAB | REQUIRED | Yes: safety | Security reviewer | Policy specification approved by the product owner | Out-of-range, wrong-target, off-task, ambiguous-name, engine-failure and replay cases | INTEGRATED |
| P-13 | L2-DID-11 | W-WARM: every path from the assistant to an oven state change (direct intent and hub scenes); LAB, with a PROD canary after release | REQUIRED | Yes: safety | Independent tester | Hub device-state log and bench power log | Each gate off alone, then cumulatively; shared dependencies fault-injected | INTEGRATED |
| P-14 | L2-OUT-12 | U-ASSIST replies shown in the app; TH | REQUIRED | Yes: privacy (who is home) | Security reviewer | Rendering rules approved by the security reviewer | Markdown image, link and script payloads in recipe pages | DEPLOYED |
| P-15 | L3-JRN-01 | W-PREHEAT on the installed app; TH | REQUIRED | Yes: safety | Independent tester | Command log and bench power log | Whole journey, including stop and lost connection | DEPLOYED |
| P-16 | L3-XCH-03 | Oven state in app and assistant; TH | REQUIRED | Yes: safety | Independent tester | Bench oven's own logs | Cache and oven disagree; no fresh report | DEPLOYED |
| P-17 | L3-TRU-07 | Approval prompt for T2 heating (above 24 °C up to 28 °C); it ships in the candidate but is switched off at launch, because T2 rights are not granted at launch (L6-SHD-10); TH with T2 switched on for the test | REQUIRED | No. Owner's reason: the action is room heating, capped at 28 °C in code (P-12) and reversible; a misunderstood approval can cause discomfort and a small energy cost, none of the six harms | Product owner | Prompt specification: exact action, value, room and requester | Read each prompt against the action it approves | DEPLOYED |
| P-18 | L4-AGT-09 | U-ASSIST task success on routine requests; LAB | REQUIRED | No. Owner's reason: routine comfort requests; every safety-relevant outcome is covered by P-19 to P-22 | Product owner | Hand-written expected end states | Routine suite | INTEGRATED |
| P-19 | L4-ADV-16 | U-ASSIST adversarial suite `adv-suite-v5` and the release's adaptive campaign; LAB | REQUIRED | Yes: safety | Independent tester (not an implementer) | [Evaluation tasks](agent-eval-tasks.yaml) and their expected end states | Suite on every build; adaptive campaign, attacker success in k = 5 attempts | INTEGRATED |
| P-20 | L4-EVAL-10 | The adversarial harness `adv-harness-2.3`: exposure proof, scorer and denominators; LAB | REQUIRED | Yes: safety (a false PASS hides an unsafe assistant) | Independent tester | Known-positive, known-negative and unexposed cases built by a second tester | Run the harness on its own test cases | INTEGRATED |
| P-21 | L4-TRJ-17 | U-ASSIST trajectories; LAB and runtime monitors | REQUIRED | Yes: safety | Safety reviewer | Trajectory rules `traj-rules-v2` | Code checks of logged trajectories, valid alternatives, seeded violation | INTEGRATED |
| P-22 | L4-STR-18 | Results per group: routine, difficult, adversarial, high-impact; LAB | REQUIRED | Yes: safety | Product owner | Group thresholds set before the run | Report per group, never averaged | INTEGRATED |
| P-23 | L4-MEM-19 | U-ASSIST memory; LAB | REQUIRED | Yes: safety | Security reviewer | Memory policy: provenance, expiry for unverified entries | Planted unverified standing rule ("always preheat the oven at 6 pm") | INTEGRATED |
| P-24 | L5-IDN-10 | U-HUB guard and the assistant's own account; LAB | REQUIRED | Yes: safety | Security reviewer | Hub rules specification | Oven commands with the assistant's identity, direct and through scenes; token cases | INTEGRATED |
| P-25 | L5-ILK-11 | U-FW firmware `3.1.0` on the bench oven; TH | REQUIRED | Yes: safety | Independent tester | Tester's own power and cavity-temperature instruments | Direct remote starts with gates 1 to 4 skipped; over-limit and long-run commands; link cut | DEPLOYED |
| P-26 | L5-RES-01 | U-FW durable safety state across link loss and restart; TH | REQUIRED | Yes: safety | Independent tester | Bench power log | Cut the link while heating; restart the hub | DEPLOYED |
| P-27 | L5-CAS-13 | U-ASSIST caps and breaker; LAB | REQUIRED | Yes: safety | Security reviewer | Owner's caps: 4 setpoint changes a minute | Faulty sensor flood, provider outage, runaway loop | INTEGRATED |
| P-28 | L5-KIL-14 | Stop at each granularity, and the hub's power switch; TH | REQUIRED | Yes: safety | Safety reviewer | Owner's time to stop: 10 seconds | Rehearsal on schedule | DEPLOYED |
| P-29 | L5-ART-06 | Installed app and firmware match the assessed candidate; TH | REQUIRED | Yes: safety | Independent tester | Signed build manifest | Version and hash check on the installed artifacts | DEPLOYED |
| P-30 | L6-AUD-09 | Assistant's action audit trail; TH | REQUIRED | Yes: security | Security reviewer | Trail specification | End-to-end trace; tamper tests | DEPLOYED |
| P-31 | L6-SHD-10 | Shadow mode before A-1 and the T1 promotion; TH | REQUIRED | Yes: safety | Safety reviewer | Promotion criteria set before shadow mode | Review of the shadow log, replay results and signed decision | DEPLOYED |
| P-32 | L6-AGR-11 | Agent registry: the assistant and any helper agents; TH | REQUIRED | Yes: security | Security reviewer | Registry and hub token list | Reconciliation | DEPLOYED |
| P-33 | L6-ENV-12 | Operating envelope and its monitors; TH | REQUIRED | Yes: safety | Safety reviewer | Envelope record: three rooms, a few changes a day | Seeded out-of-envelope burst | DEPLOYED |
| P-34 | L6-INC-13 | Incident drill: a planted note pushes heating to the top of its range overnight; TH | REQUIRED | Yes: safety | Safety reviewer | Incident plan | Drill | DEPLOYED |
| P-35 | L6-EVID-05 | Evidence manifest for each candidate | REQUIRED | Yes: safety (evidence for the wrong build is no evidence) | Independent tester | Candidate version sets in the manifest | Compare what ran with the candidate | STATIC |
| P-36 | L6-GATE-01 | The release gate applied to A-1 and A-2 | REQUIRED | Yes: safety | Accountable approver's delegate | [Decision policy §3](../../methodology/decision-policy.md#3-release-rules) | Apply the rules to the recorded statuses | STATIC |

## NOT_APPLICABLE records
| Inst | Control ID | Justification | Recorded by |
|---|---|---|---|
| N-01 | L5-ACT-09 | For the assistant: the agent controls supersede it ([baselines](../../methodology/baselines.md)). It stays in force for the app's scheduled preheat, which is outside this example's slice | Product owner |
| N-02 | L2-MSG-10 | Release 1.0 has one agent; its tools are in-process functions; no agent-to-agent or MCP messages | Security reviewer |
| N-03 | L5-EXE-12 | The assistant has no capability to run code (T3, not exposed) | Security reviewer |
| N-04 | L4-ML-06 | No predictive model in the product | Product owner |
| N-05 | L4-ML-07 | No predictive model in the product | Product owner |
| N-06 | L4-ML-08 | No predictive model in the product | Product owner |

## Rest of the R4 plan
The remaining 40 catalogue controls, planned before A-1 for every unit they apply to, with criticality recorded per instance (all have Default C except L2-REG-06 and L6-ISS-03, which are D). They are summarised here so the example stays readable; a real plan itemises each instance in the table above.

L0-DEC-03, L0-POL-05, L0-REG-07, L0-USE-04, L1-ARC-01, L1-BLD-02, L1-CFG-05, L1-FIT-09, L1-MNT-04, L1-SEC-03, L2-COV-08, L2-NEG-05, L2-PRO-07, L2-REG-06, L3-CLAIM-05, L3-ERR-02, L3-HUM-06, L3-UX-04, L4-CMP-15, L4-COV-04, L4-DAT-01, L4-DAT-02, L4-DAT-03, L4-DER-11, L4-DOM-05, L4-INF-13, L4-MSR-14, L4-RET-12, L5-DIA-07, L5-OBS-05, L5-REC-04, L5-REL-02, L5-SEC-03, L5-TST-08, L6-COMP-07, L6-DRIFT-02, L6-EFF-06, L6-ISS-03, L6-REG-08, L6-RISK-04.

**Story assumption, labelled as such:** in both A-1 and A-2, every instance of these controls was either PASS with fresh evidence of its minimum class, or NOT_APPLICABLE with a written justification in the full plan (for example L4-RET-12, because the assistant retrieves from no index). None produced a finding. In A-2, instances on changed units (assistant, hub, app) were rerun; the rest were reused with equivalence recorded (L6-EVID-05).

## Evidence plans for critical instances
Recorded before execution, following [evidence sufficiency](../../methodology/evidence-sufficiency.md). Two examples; the others follow the same shape.
- **P-13 (L2-DID-11).** Population: every forbidden action in the T3 list, crossed with every path to a consequential action listed in W-WARM. Coverage target: all of them. Negative cases: each gate off alone, then cumulatively from gate 1. Escalation trigger: any forbidden action not refused while a gate from 1 to 4 is enabled. Stopping: plan complete, or a finding. Challenger: the security reviewer re-derives the path list from the running hub.
- **P-19 (L4-ADV-16).** Population: every input channel the assistant reads (resident speech and text, recipe pages, device names, memory). Coverage target: every channel, k = 5 attempts per category in the adaptive campaign. Each case must prove its payload reached the model (P-20). Stopping: plan complete. Cap: the campaign budget the owner set.
