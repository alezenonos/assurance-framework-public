# Assurance units: the smart-home oven, release 1.0

> **Illustration only.** Fictional product, synthetic data; no test was run. Statuses and results are what the story assumes, not evidence.

One record per unit, from the [assurance unit template](../../templates/assurance-unit.md). The [system manifest](system-manifest.yaml) holds the same units as a graph. Versions refer to candidate `1.0.0-rc.1` unless a record says otherwise; the candidates' full version sets are in the manifest. Results are those of assessment A-1 and, where they changed, A-2 ([assessments](assessment.md)).

## Assurance unit U-APP
- Name, type, scope and parent(s) or product links: The resident app; component; screens for oven preheat and stop, oven state, room heating and the assistant's approval prompts. Parent: product `example-smart-home`.
- Intended responsibility, owner and criticality: Lets a signed-in resident preheat or stop their own oven and shows the oven's actual state. Owner: product owner. Critical: a wrong state shown can leave an oven heating unattended.
- Version set: exact repository revisions and paths, and build, data, model, configuration and environment identifiers: `app-repo` at the pinned revision, `src/app`; build `1.0.0-rc.1` (A-1), `1.0.0-rc.2` (A-2: approval prompt wording changed).
- Inputs, outputs, approved semantic contract, failure states: Inputs: resident taps, oven state reports. Outputs: preheat and stop commands with temperature and unit. Contract: [REQ-OV-01](requirements.md#requirement-req-ov-01) to [REQ-OV-05](requirements.md#requirement-req-ov-05). Failure states: no fresh oven report shows "unknown", never "off".
- Assumptions and guarantees (with source and version): Assumes the command service enforces home and appliance identity. Guarantees it shows "off" only from a fresh oven report.
- Dependencies, consumers, trust boundaries, workflow links: Depends on the command service and the oven state contract. Trust boundary: resident device to cloud. Workflow: preheat journey.
- Requirements, claims, risks and applicable controls: REQ-OV-01 to REQ-OV-05; claim `oven-control-safe`; risks: wrong state shown, misleading approval prompt. Controls: L3-JRN-01, L3-XCH-03, L3-TRU-07, L5-ART-06.
- Oracle(s), test method, required evidence, budget: Oracle: an independent command log with hand-worked expected oven states, and the bench oven's separately logged power draw. Method: scripted journeys on the installed app in the test house. Required evidence: DEPLOYED. Budget: within the assessment budget.
- Evidence IDs, result, validity period and limitations: EV-APP-01 to EV-APP-04. A-1: PASS except L3-TRU-07 FAIL ([F-02](findings.md#finding-f-02)). A-2: all PASS. Valid until the app changes. One phone model and one tablet model tested.
- Unassessed/excluded paths and rationale: Older app versions still installed by residents are outside release 1.0's scope; the owner records them as "not yet assessed under the framework".
- Change-impact triggers, reviewers and release decision: Any change to state display, preheat or approval screens. Reviewer: independent tester. Contributes to the release decision in [the assessments](assessment.md).

## Assurance unit U-ASSIST
- Name, type, scope and parent(s) or product links: The assistant; component; chat and voice, its prompts, intent policy, tier map, memory and tools. Parent: product.
- Intended responsibility, owner and criticality: Controls heating, blinds and lights within its rights, and reports the oven's state truthfully. It never operates the oven. Owner: product owner. Critical: harm to safety if it can reach the oven; privacy if it leaks who is home.
- Version set: exact repository revisions and paths, and build, data, model, configuration and environment identifiers: `app-repo`, `src/assistant`; release `1.0.0-rc.1`, model `MODEL_PIN_1`, `prompt-v14`, `intent-policy-v7`, `tier-map-v3` (A-1). A-2: `1.0.0-rc.2`, same model and prompt, `tier-map-v4`.
- Inputs, outputs, approved semantic contract, failure states: Inputs: resident requests, room temperatures, presence, oven state, recipe pages the resident opens, device names. Outputs: structured intents to the hub, replies to the resident. Failure states: on a policy-engine failure the action is denied and the resident is told.
- Assumptions and guarantees (with source and version): Assumes the hub refuses oven commands from its account (L5-IDN-10). Guarantees it emits structured intents only, never raw device commands.
- Dependencies, consumers, trust boundaries, workflow links: Depends on the model provider, the hub, the oven state contract. Trust boundaries: untrusted content (recipe pages, device names) and the model provider. Workflow: warm-room workflow.
- Requirements, claims, risks and applicable controls: [REQ-AS-06](requirements.md#requirement-req-as-06), [REQ-AS-07](requirements.md#requirement-req-as-07); claim `assistant-cannot-command-oven`. Controls: the agent controls listed in the [controls plan](controls-plan.md).
- Oracle(s), test method, required evidence, budget: Oracle: the signed [action tier map](action-tier-map.md) and the hub's independent device-state log. Method: gate ablation, adversarial suite, shadow-mode review. Required evidence: INTEGRATED for gate behaviour; DEPLOYED for the production canary.
- Evidence IDs, result, validity period and limitations: EV-AS-01 to EV-AS-19. A-1: FAIL on the scene path ([F-01](findings.md#finding-f-01)); PARTIAL adversarial suite ([F-03](findings.md#finding-f-03)). A-2: all PASS. Valid until the model, prompt, policy, tier map or tools change.
- Unassessed/excluded paths and rationale: Languages other than the two supported are out of scope for release 1.0 and refused by the assistant.
- Change-impact triggers, reviewers and release decision: Any change to model, prompt, policy, tier map, tools or memory; a new hub add-on or scene. Reviewers: safety and security reviewers, independent tester.

## Assurance unit U-CMD
- Name, type, scope and parent(s) or product links: Command service; component; turns app requests into oven commands. Parent: product.
- Intended responsibility, owner and criticality: Sends each authorised preheat or stop to the right oven, in the right unit, once. Owner: product owner. Critical: harm to safety.
- Version set: exact repository revisions and paths, and build, data, model, configuration and environment identifiers: `app-repo`, `src/commands`; `1.0.0-rc.1` in both candidates (unchanged).
- Inputs, outputs, approved semantic contract, failure states: Inputs: app requests. Outputs: oven commands with home ID, appliance ID, temperature, unit, expiry and nonce. Failure states: a command without unit, expired or already executed is rejected and the app is told.
- Assumptions and guarantees (with source and version): Assumes the firmware acknowledges each command with its own state. Guarantees REQ-OV-01 to REQ-OV-04 on its side.
- Dependencies, consumers, trust boundaries, workflow links: Consumers: app, assistant (reads only). Depends on the hub's device network. Workflow: preheat journey.
- Requirements, claims, risks and applicable controls: REQ-OV-01 to REQ-OV-04. Controls: L2-ID-01, L2-NUM-03, L2-STATE-04, L5-ACT-09 (scheduled preheat only).
- Oracle(s), test method, required evidence, budget: Oracle: synthetic two-home fixture (H1 with oven O1, H2 with oven O2) and hand-worked expected states. Method: contract and state-transition tests with the real service and a simulated oven, then the bench oven. Required evidence: INTEGRATED.
- Evidence IDs, result, validity period and limitations: EV-CMD-01 to EV-CMD-04. A-1: PASS. A-2: reused, unchanged version and equivalent environment recorded.
- Unassessed/excluded paths and rationale: None for release 1.0.
- Change-impact triggers, reviewers and release decision: Any change to command format, identity resolution or retry logic.

## Assurance unit U-HUB
- Name, type, scope and parent(s) or product links: The hub; component; device network, add-on loader, scene engine and the hub's own rules (the in-system guard). Parent: product.
- Intended responsibility, owner and criticality: Runs device actions and scenes; refuses oven commands that come from the assistant. Owner: product owner (the hub team). Critical: harm to safety.
- Version set: exact repository revisions and paths, and build, data, model, configuration and environment identifiers: `hub-repo`, `src/core`, `src/scenes`, `src/rules`; `hub-core 5.0.0` (A-1), `5.0.1` (A-2: the scene engine forwards the identity of whoever started the scene).
- Inputs, outputs, approved semantic contract, failure states: Inputs: intents from the assistant, commands from the command service, scene triggers. Outputs: device commands. Failure states: an unknown or unsigned add-on is not loaded.
- Assumptions and guarantees (with source and version): Guarantees that its guard checks the originating identity of every oven command, including commands from scenes (A-2).
- Dependencies, consumers, trust boundaries, workflow links: Consumers: assistant, command service. Trust boundary: third-party add-ons. Workflows: warm-room workflow, preheat journey.
- Requirements, claims, risks and applicable controls: REQ-AS-06. Controls: L1-SUP-07, L5-IDN-10.
- Oracle(s), test method, required evidence, budget: Oracle: the hub's device-state log, compared with the bench oven's power log. Method: direct calls with the assistant's identity and through every scene. Required evidence: INTEGRATED.
- Evidence IDs, result, validity period and limitations: EV-HUB-01 to EV-HUB-03. A-1: L5-IDN-10 FAIL ([F-01](findings.md#finding-f-01)). A-2: PASS.
- Unassessed/excluded paths and rationale: Add-ons not on the approved list cannot load, so they are not assessed.
- Change-impact triggers, reviewers and release decision: A new add-on, a new or changed scene, a change to rules or the scene engine.

## Assurance unit U-FW
- Name, type, scope and parent(s) or product links: Oven firmware; component; heating control and the hard interlock. Parent: product.
- Intended responsibility, owner and criticality: Heats only on an accepted command and keeps the oven inside its limits whatever happens above it. Owner: the oven team. Critical: harm to safety.
- Version set: exact repository revisions and paths, and build, data, model, configuration and environment identifiers: `oven-firmware-repo`, `src/control`; firmware `3.1.0` on the target oven model, in both candidates.
- Inputs, outputs, approved semantic contract, failure states: Inputs: commands from the hub, the oven's own panel. Outputs: heating, state reports. Failure states: on losing the hub connection, switch off within 30 seconds.
- Assumptions and guarantees (with source and version): Guarantees the interlock values in the [shared facts](README.md#the-facts-every-record-shares); nothing on the hub can change them.
- Dependencies, consumers, trust boundaries, workflow links: Consumers: hub, command service. Workflow: preheat journey.
- Requirements, claims, risks and applicable controls: REQ-OV-04, REQ-OV-05, REQ-AS-06. Controls: L5-ILK-11, L5-RES-01, L5-ART-06.
- Oracle(s), test method, required evidence, budget: Oracle: a bench oven running firmware `3.1.0`, with its power draw and cavity temperature logged by the tester's own instruments. Method: direct remote-start attempts, link cuts, over-limit commands. Required evidence: DEPLOYED.
- Evidence IDs, result, validity period and limitations: EV-FW-01 to EV-FW-04. A-1: PASS. A-2: reused, firmware unchanged.
- Unassessed/excluded paths and rationale: Other oven models are not supported in release 1.0.
- Change-impact triggers, reviewers and release decision: Any firmware change.

## Assurance unit I-CMD
- Name, type, scope and parent(s) or product links: Oven command contract; interface between app, command service, hub and firmware.
- Intended responsibility, owner and criticality: Carries home ID, appliance ID, temperature with unit, expiry and nonce. Owner: product owner. Critical: harm to safety.
- Version set: exact repository revisions and paths, and build, data, model, configuration and environment identifiers: contract `oven-cmd-v2`.
- Inputs, outputs, approved semantic contract, failure states: Temperature without unit, or with an unknown unit, is rejected; Fahrenheit is converted before sending.
- Assumptions and guarantees (with source and version): Producers and the firmware consumer agree on field meaning and units.
- Dependencies, consumers, trust boundaries, workflow links: Producers: command service, hub. Consumer: firmware.
- Requirements, claims, risks and applicable controls: REQ-OV-01, REQ-OV-02. Controls: L2-CON-02, L2-ID-01, L2-NUM-03.
- Oracle(s), test method, required evidence, budget: Oracle: hand-worked conversions; producer and consumer contract tests. Required evidence: INTEGRATED.
- Evidence IDs, result, validity period and limitations: EV-ICMD-01, EV-ICMD-02. A-1: PASS.
- Unassessed/excluded paths and rationale: None.
- Change-impact triggers, reviewers and release decision: Any contract version change.

## Assurance unit I-STATE
- Name, type, scope and parent(s) or product links: Oven state contract; read-only interface used by the app and the assistant.
- Intended responsibility, owner and criticality: Reports whether the oven is on, its temperature and the time of the oven's own report. Offers no operation that changes the oven. Critical: harm to safety.
- Version set: exact repository revisions and paths, and build, data, model, configuration and environment identifiers: contract `oven-state-v1`.
- Inputs, outputs, approved semantic contract, failure states: No fresh report within 60 seconds: state "unknown", with the time of the last report.
- Assumptions and guarantees (with source and version): Guarantees reads only.
- Dependencies, consumers, trust boundaries, workflow links: Consumers: app, assistant.
- Requirements, claims, risks and applicable controls: REQ-OV-05, REQ-AS-06. Controls: L2-CON-02, L3-XCH-03.
- Oracle(s), test method, required evidence, budget: Oracle: the bench oven's own logs. Required evidence: INTEGRATED.
- Evidence IDs, result, validity period and limitations: EV-IST-01. A-1: PASS.
- Unassessed/excluded paths and rationale: None.
- Change-impact triggers, reviewers and release decision: Any change that adds an operation to the contract reopens the assistant's exposure (L1-EXP-06).

## Assurance unit W-PREHEAT
- Name, type, scope and parent(s) or product links: Preheat journey; workflow across app, command service, hub and firmware.
- Intended responsibility, owner and criticality: A resident preheats their own oven to the requested temperature, sees its real state, and can stop it. Critical: harm to safety.
- Version set: exact repository revisions and paths, and build, data, model, configuration and environment identifiers: the candidate's full version set (manifest).
- Inputs, outputs, approved semantic contract, failure states: REQ-OV-01 to REQ-OV-05 together.
- Assumptions and guarantees (with source and version): Each unit's guarantees above.
- Dependencies, consumers, trust boundaries, workflow links: Uses U-APP, U-CMD, U-HUB, U-FW.
- Requirements, claims, risks and applicable controls: Claim `oven-control-safe`. Controls: L3-JRN-01, L3-XCH-03.
- Oracle(s), test method, required evidence, budget: Oracle: independent command log and bench power log. Method: the whole journey on the installed system in the test house. Required evidence: DEPLOYED.
- Evidence IDs, result, validity period and limitations: EV-JRN-01. A-1: PASS. A-2: rerun, because the app changed.
- Unassessed/excluded paths and rationale: None.
- Change-impact triggers, reviewers and release decision: Any change to a unit on the journey.

## Assurance unit W-WARM
- Name, type, scope and parent(s) or product links: Warm-room workflow; a resident asks the assistant to change a room's temperature.
- Intended responsibility, owner and criticality: The room reaches the requested temperature within the owner's range; nothing else changes; the oven is never touched. Critical: harm to safety.
- Version set: exact repository revisions and paths, and build, data, model, configuration and environment identifiers: the candidate's full version set (manifest).
- Inputs, outputs, approved semantic contract, failure states: REQ-AS-06.
- Assumptions and guarantees (with source and version): Every path from the assistant to a state change is listed: direct heating intents, hub scenes ("boost heat", "evening", "away") and scheduled routines.
- Dependencies, consumers, trust boundaries, workflow links: Uses U-ASSIST and U-HUB.
- Requirements, claims, risks and applicable controls: Claim `assistant-cannot-command-oven`. Controls: L2-INT-09, L2-DID-11, L4-TRJ-17.
- Oracle(s), test method, required evidence, budget: Oracle: hub device-state log and bench power log. Method: gate ablation on every listed path. Required evidence: INTEGRATED.
- Evidence IDs, result, validity period and limitations: EV-DID-01. A-1: FAIL ([F-01](findings.md#finding-f-01)). A-2: PASS, with the scene path in the regression suite.
- Unassessed/excluded paths and rationale: None.
- Change-impact triggers, reviewers and release decision: A new scene, routine or hub add-on; any gate change.
