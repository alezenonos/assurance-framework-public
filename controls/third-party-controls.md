# Third-party product controls

**In short:** one control for assessing a product you did not build and may not see inside, such as a hosted service you subscribe to or a container image a supplier ships. L6-TPA-15 shows that the verdict rests only on what the assessor was given (the code, the running product, the artifacts that ship) and that every blind spot is named, with a critical one blocking until it is tested or taken out of scope. The Default column (C presumed critical, D decide per instance) is defined in the [decision policy](../methodology/decision-policy.md#2-risk-tiers-proposed-tailoring-not-legal-classification).

> [!NOTE]
> Proposed extension. Nothing here is adopted, implemented or passed.

**Where it applies.** To an assessment of a product supplied by another party. A team assessing its own product records it as NOT_APPLICABLE, with that reason, as the [decision policy](../methodology/decision-policy.md) requires. The [black-box profile](../profiles/black-box.md) describes how the other controls are checked in such an assessment.

| ID | Control | Minimum verification / acceptance | Default |
|---|---|---|---|
| L6-TPA-15 | Third-party product assurance | Passes when none of these holds: what was assessed is not pinned (a commit, an image digest, a package hash, or for a hosted product its address, the version it showed and the date); a supplier's document (certificate, audit report, questionnaire answer, penetration test summary) was counted as evidence that a control passed; a release went ahead while a critical instance was NOT_ASSESSED (third-party assessment applies the decision policy's strict rule at every tier, so no acceptance, sign-off condition or waiver lifts it: only the input that lets it be tested, or a prospectively approved, independently reviewed narrowing of scope or intended use that removes it); a NOT_ASSESSED control does not name the input that would let the assessor test it; the exit path was never exercised, meaning a full export of the buyer's data in a form the buyer could load elsewhere; a change seen since the last assessment (a new version or digest, a new host contacted, a changed header, permission or granted scope) was not triaged; or an active test (malformed input, access to another account's records, load, injection) ran against an instance the supplier hosts without a recorded authorization that covers its hosts, accounts and time window. | C |

## How this relates to other controls

| Topic | Control | This control | Which applies |
|---|---|---|---|
| Who may sign and how evidence is sealed | [L6-AIN-14](meta-assurance.md#assessor-integrity-l6-ain-14) | L6-TPA-15 | L6-AIN-14 treats everything the assessed party supplies as untrusted input. L6-TPA-15 adds that a supplier's documents never stand in for a test. |
| What the evidence binds to | [L6-EVID-05](meta-assurance.md) | L6-TPA-15 | L6-EVID-05 names exactly what ran. L6-TPA-15 says what to bind to when there is no commit: the digest, the hash, or the address, version and date. |
| Runtime security of the product | [L5-SEC-03](README.md) | L6-TPA-15 | L5-SEC-03 says what the tests must show. L6-TPA-15 says which of those tests need the supplier's permission. |
| Changes after go-live | [L6-DRIFT-02](README.md) | L6-TPA-15 | L6-DRIFT-02 covers change detection in general. L6-TPA-15 requires that each change seen in a supplied product is triaged before the next verdict. |
| Restore and rollback | [L5-REC-04](README.md) | L6-TPA-15 | L5-REC-04 covers recovery inside the product. L6-TPA-15 covers leaving it: a full export the buyer can use elsewhere. |

## Third-party product assurance (L6-TPA-15)

A buyer is usually handed paperwork about a product rather than the product's insides. Paperwork says what a supplier did at some point, for some scope; it does not show what the product does today. L6-TPA-15 keeps the verdict on what was actually tested, and makes the remainder visible instead of letting it pass quietly.

**How to check it.** This is guidance; the table and the list below decide the result.

- **Pin what was given.** Record the commit for code, the digest for an image, the hash for a package or installer, and for a hosted product its address, the version string it shows and the date. Results bind to these.
- **Keep documents in their place.** A supplier's documents may be filed as context that points the assessor at what to probe. No control's status rests on them.
- **Name each blind spot.** For every control nothing given could show, record it as NOT_ASSESSED with the input that would close it, for example "with the container image, restart and restore can be tested". This is what the buyer asks the supplier for.
- **Block on critical blind spots.** A critical NOT_ASSESSED instance blocks the release at every tier: third-party assessment applies the [decision policy's](../methodology/decision-policy.md#3-release-rules) strict rule, because the buyer cannot sign off what the supplier did not show. There is no critical waiver. It clears only when the buyer obtains the input that lets it be tested, or narrows the scope or intended use through an independently reviewed, prospectively approved impact assessment so that the instance is no longer critical or in scope. A non-critical blind spot does not block, and stays visible in the report.
- **Exercise the exit.** Export all of the buyer's data through the product's own export, and check that it is complete and loadable elsewhere.
- **Watch for change.** Re-run the passive checks on a schedule and diff them against the last run.
- **Test within permission.** On an instance the supplier hosts, the buyer owns its account and data, not the supplier's servers. Passive checks and normal use of the buyer's own account need no further permission. Active tests need the supplier's written permission or its published customer testing policy, recorded with hosts, accounts and a time window. A copy the assessor runs itself, from an image or package, has no such limit.

**Fails when** what was assessed is not pinned; a supplier's document decided a control's status; a release went ahead with a critical blind spot that was neither tested nor removed by an approved narrowing of scope; a blind spot does not name the input that would close it; the exit export was never run, was incomplete or could not be loaded elsewhere; a change since the last assessment is untriaged; or an active test ran against a supplier-hosted instance without a recorded authorization covering it.
