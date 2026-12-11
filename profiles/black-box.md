# Candidate profile — black-box assessment of a supplied product

Proposed, not adopted or executed. For a buyer assessing a product someone else built: a hosted service the buyer subscribes to, an API, a container image, a package, an installer or a mobile app, with or without its source code. The core controls still apply. This profile says how each one is checked from what the assessor is given, and it never lets a supplier's paperwork stand in for a test.

Machine-readable version: [black-box.pack.yaml](black-box.pack.yaml), a control pack in the reference tooling's format (not yet a schema in this repository). Loading the pack applies its overlays; `profile: black-box/hosted` or `profile: black-box/artifact` also selects the controls that route can test. The tooling refuses a pack that would lower a tier or unmark a critical control. The rules specific to supplied products are in [L6-TPA-15](../controls/third-party-controls.md).

## What the assessor is given
The more of the real product the assessor is given, the more controls it can test itself. Nothing else moves a control.

| Given | Examples | What can be tested | Evidence class |
|---|---|---|---|
| Source code | A repository, or source held in escrow | Everything a source assessment checks | STATIC, ISOLATED, INTEGRATED |
| Running product | An address and two test accounts in the buyer's own account | Critical journeys, error handling, accessibility, TLS, headers, cookie flags, exposed files and source maps, the browser libraries the product ships, the API it calls, isolation between the two accounts, the audit trail, a full data export, AI features | DEPLOYED |
| API only | A base address with an OpenAPI description, or recorded traffic | Responses against the published description, malformed and boundary input, access to another account's records, rate limits | DEPLOYED |
| Container image | An image reference or archive | The assessor's own software bill of materials and vulnerability scan, secrets left in layers, the user and capabilities it runs with; then the assessor's own copy, run in a sandbox, for restart, restore, load, concurrency and the network calls it attempts | INTEGRATED |
| Package, installer or app | A library package, an installer, a mobile app | Bill of materials and vulnerability scan of what ships, signature, requested permissions, network destinations when run in a sandbox | INTEGRATED |

## How each control is checked

| Route | Controls | Best status |
|---|---|---|
| Owned by the buyer | L0-USE-04, L0-REQ-02, L0-SCP-06, L0-REG-07, L0-TIER-08, L6-RISK-04, L6-REG-08: the buyer's own intended use, requirements, obligations and tier | PASS |
| Tested on the running product | L3-JRN-01, L3-ERR-02, L3-UX-04, L3-XCH-03, L2-CON-02, L6-AUD-09, L5-REC-04 (export and exit), L1-PRIV-10 (what the product is granted in the buyer's account) | PASS where the pass condition is fully observable; L3-UX-04 needs real people, as everywhere |
| Probed on the running product | L5-SEC-03, L2-NEG-05, L5-REL-02, L2-STATE-04; for AI features L2-OUT-12, L2-CTX-13 (planted canary secrets), L4-ADV-16, L4-AGT-09 | PARTIAL from passive checks alone; PASS when the probes cover the pass condition |
| Tested on shipped artifacts | L1-SEC-03 and L1-SUP-07 (scan of what ships), L1-PRIV-10 (user, capabilities, app permissions), L5-RES-01 and L5-REC-04 (restart and restore of the assessor's own copy) | PASS where the pass condition is fully observable |
| Tested in the code | Every control a source assessment checks, when code is given | As in a source assessment |
| Not shown by what was given | The rest of the tier, for example L1-ARC-01 and L2-REG-06 without code, L5-ROL-15 and L5-OBS-05 for a hosted product | NOT_ASSESSED, with the input that would close it; a critical one blocks the release, with no waiver, until it is tested or an approved narrowing of scope removes it |

A control nothing given can show is NOT_ASSESSED, never NOT_APPLICABLE: NOT_APPLICABLE says the requirement does not hold for the product, and a blind spot says nothing either way.

## Suppliers' documents
Certificates, audit reports, questionnaire answers and penetration test summaries may be filed as context. They can point the assessor at what to probe first. They never decide a control's status, and the report lists them apart from the evidence.

## Testing a product the buyer does not host
On an instance the supplier hosts, the buyer owns its account and data, not the supplier's servers. Testing beyond normal use without permission can breach the supplier's terms and computer-misuse law.

| Level | What it covers | What it needs |
|---|---|---|
| Passive | Public pages and the buyer's own account read the way a user reads them, at a low request rate and only on the product's own hosts | Nothing further |
| Normal use | Journeys, export, audit-trail reads, granted scopes and roles, planted test records in the buyer's own account | The buyer's own test accounts |
| Active, supplier-hosted | Malformed input, access to another account's records, load, injection and red-team suites | The supplier's written permission or its published customer testing policy, recorded with hosts, accounts, a time window and rate limits |
| Anything, on the assessor's own copy | All of the above, plus restart, restore, concurrency and network observation | The image or package, run with no route to the supplier's systems |

Never: other customers' accounts, denial of service against a hosted product, or contact with the supplier's staff as a test.

## Stricter at low tiers
A supplied product is exposed to the buyer's data and users whatever tier the buyer picks. The pack's overlays:

| Control | Baseline | Here | Why |
|---|---|---|---|
| L6-TPA-15 Third-party product assurance | OPTIONAL at R1, Default C | REQUIRED, critical | Pins what was assessed and keeps blind spots visible |
| L5-SEC-03 Runtime security | OPTIONAL at R1, Default C | REQUIRED, critical | The running product is often the only thing given |
| L5-REC-04 Recovery | OPTIONAL at R1 | REQUIRED | Leaving the product must be possible |
| L1-PRIV-10 Least privilege | OPTIONAL at R1 | REQUIRED | Scopes granted to a supplied product reach the buyer's data |
| L6-EVID-05 Evidence binding | OPTIONAL at R1 | REQUIRED | Results must trace to the digest, hash or version assessed |
| L6-AIN-14 Assessor integrity | OPTIONAL at R1 | REQUIRED | The supplier controls everything the assessor reads |

## Example
A buyer assesses a fictional hosted booking service at R2. Given an address and two test accounts, the assessor runs the journeys, the passive checks, the export and the audit-trail checks, and cross-account access tests inside a window the supplier authorised in writing. L1-ARC-01 and L5-ROL-15 are NOT_ASSESSED; the report says source access, or a staging copy, would close them. L5-ROL-15 is not critical for this buyer, so it stays visible without blocking. L1-ARC-01 is critical and blocks, because this profile applies the strict rule even at R2, so the buyer asks the supplier for source access under escrow before going live.

## Limits
- Without code, design and process controls stay blind spots; this profile makes them visible, it does not close them. This profile applies the decision policy's strict rule at every tier, R1 and R2 included, because a buyer cannot sign off what the supplier did not show: a critical blind spot blocks, so a buyer may need more than a hosted account to clear the gate.
- Active tests against a hosted product depend on the supplier's permission. Without it, runtime security stays PARTIAL.
- A hosted product changes without the buyer's say. A verdict holds for the version and date pinned, and the scheduled re-check under L6-TPA-15 is what keeps it current.
