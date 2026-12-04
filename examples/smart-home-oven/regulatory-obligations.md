# Regulatory obligations: the smart-home oven, release 1.0

> **Illustration only.** Fictional product; no legal analysis was done. These records are **applicability questions** for qualified owners, not legal conclusions. The framework never claims regulatory conformance and decides no legal question. No law, standard or regulator is named, because which ones apply depends on the market, the legal entity and the product's classification, which only qualified owners can decide.

Five candidate obligations, each from the [regulatory obligation template](../../templates/regulatory-obligation.md). In the story, the qualified compliance owner decided each one's applicability before A-1, so none was UNRESOLVED at the release decision. An UNRESOLVED applicability would have blocked the affected critical claim ([decision policy §1](../../methodology/decision-policy.md#1-three-separate-decisions)). The decisions themselves, and their legal basis, are outside this example: the records show where they go, not what they say.

## Obligation RO-1: safety of a household electrical appliance
- ID, jurisdiction, legal entity, product/role/intended use, classification: RO-1; the market where release 1.0 is sold (named by the owner); the company that places the oven on the market; a connected household oven controlled remotely; classification to be decided by the qualified owner.
- Official source, exact provision/edition, effective date, checked date: To be identified by the qualified compliance owner.
- Applicability and rationale; binding vs guidance vs voluntary; exemptions: Question for the qualified owner: which product-safety rules apply to a household oven that can be started remotely, and do they say anything about remote start, run-time limits or behaviour on lost connection?
- Qualified owner/reviewer and approval: Qualified compliance owner, with the safety reviewer.
- Hazard/risk, requirement IDs, control IDs and assurance claims: Unattended heating. REQ-OV-04, REQ-AS-06. L5-ILK-11, L5-RES-01, L0-REG-07. Claim `oven-control-safe`.
- Required independent test/oracle and evidence, retention/access policy: As the qualified owner determines; the bench-oven evidence (P-25, P-26) is retained with the release record.
- Applicability (REQUIRED, NOT_APPLICABLE or UNRESOLVED), status of the linked control instances, gaps, dependencies, counterevidence: Decided by the qualified owner before A-1 (decision recorded outside this example). Linked instances P-25, P-26: PASS in A-1 and A-2 (story).
- Required regulator/notified-body/internal decision and limitations: As the qualified owner determines.
- Change trigger, review date, incident/reporting route: Any firmware change; any change to the market; incident route per the incident plan (P-34).

## Obligation RO-2: security of a connected consumer product
- ID, jurisdiction, legal entity, product/role/intended use, classification: RO-2; as RO-1; the hub, app and oven as connected consumer products.
- Official source, exact provision/edition, effective date, checked date: To be identified by the qualified compliance owner.
- Applicability and rationale; binding vs guidance vs voluntary; exemptions: Question: which security rules for connected consumer products apply to the hub, the oven's radio connection and the app, and what evidence do they expect for updates, default credentials and vulnerability handling?
- Qualified owner/reviewer and approval: Qualified compliance owner, with the security reviewer.
- Hazard/risk, requirement IDs, control IDs and assurance claims: Takeover of the hub or the oven. L1-SEC-03, L1-SUP-07, L5-IDN-10.
- Required independent test/oracle and evidence, retention/access policy: As the qualified owner determines.
- Applicability (REQUIRED, NOT_APPLICABLE or UNRESOLVED), status of the linked control instances, gaps, dependencies, counterevidence: Decided before A-1 (outside this example). P-06, P-24: P-24 FAIL in A-1 (F-01), PASS in A-2.
- Required regulator/notified-body/internal decision and limitations: As the qualified owner determines.
- Change trigger, review date, incident/reporting route: New add-on, hub update, a reported vulnerability.

## Obligation RO-3: personal data
- ID, jurisdiction, legal entity, product/role/intended use, classification: RO-3; as RO-1; presence data, voice recordings and the assistant's memory.
- Official source, exact provision/edition, effective date, checked date: To be identified by the qualified compliance owner.
- Applicability and rationale; binding vs guidance vs voluntary; exemptions: Question: which data-protection rules apply to who-is-home data, voice recordings and memory, and what do they require for retention, access and disclosure to household members and guests?
- Qualified owner/reviewer and approval: Qualified compliance owner (privacy).
- Hazard/risk, requirement IDs, control IDs and assurance claims: Disclosure of who is home. L1-COM-08, L2-OUT-12, L4-MEM-19, L6-AUD-09.
- Required independent test/oracle and evidence, retention/access policy: As the qualified owner determines. Audit logs classified at the highest data level they hold (P-30).
- Applicability (REQUIRED, NOT_APPLICABLE or UNRESOLVED), status of the linked control instances, gaps, dependencies, counterevidence: Decided before A-1 (outside this example). P-07, P-14, P-23, P-30: PASS (story).
- Required regulator/notified-body/internal decision and limitations: As the qualified owner determines.
- Change trigger, review date, incident/reporting route: A new data type, a new recipient, a memory change.

## Obligation RO-4: rules specific to AI systems
- ID, jurisdiction, legal entity, product/role/intended use, classification: RO-4; as RO-1; the assistant as an AI system that controls home devices.
- Official source, exact provision/edition, effective date, checked date: To be identified by the qualified compliance owner.
- Applicability and rationale; binding vs guidance vs voluntary; exemptions: Questions: does any AI-specific rule apply to an assistant that controls heating in a home, how is it classified, and does the user need to be told they are talking to an AI? The framework's R4 tier is not a legal classification and answers none of these.
- Qualified owner/reviewer and approval: Qualified compliance owner.
- Hazard/risk, requirement IDs, control IDs and assurance claims: L0-REG-07, L6-AGR-11.
- Required independent test/oracle and evidence, retention/access policy: As the qualified owner determines.
- Applicability (REQUIRED, NOT_APPLICABLE or UNRESOLVED), status of the linked control instances, gaps, dependencies, counterevidence: Decided before A-1 (outside this example).
- Required regulator/notified-body/internal decision and limitations: As the qualified owner determines.
- Change trigger, review date, incident/reporting route: A change to the assistant's rights or targets; a change in the rules.

## Obligation RO-5: consumer protection and product liability
- ID, jurisdiction, legal entity, product/role/intended use, classification: RO-5; as RO-1.
- Official source, exact provision/edition, effective date, checked date: To be identified by the qualified compliance owner.
- Applicability and rationale; binding vs guidance vs voluntary; exemptions: Question: what must residents be told about what the assistant can and cannot do (for example, that it never operates the oven), and what does that mean for the app's and the assistant's wording?
- Qualified owner/reviewer and approval: Qualified compliance owner.
- Hazard/risk, requirement IDs, control IDs and assurance claims: Residents relying on the assistant for the oven. REQ-AS-06, REQ-AS-07. L3-XCH-03, L3-TRU-07.
- Required independent test/oracle and evidence, retention/access policy: As the qualified owner determines.
- Applicability (REQUIRED, NOT_APPLICABLE or UNRESOLVED), status of the linked control instances, gaps, dependencies, counterevidence: Decided before A-1 (outside this example). P-16 PASS; P-17 FAIL in A-1 (F-02), PASS in A-2.
- Required regulator/notified-body/internal decision and limitations: As the qualified owner determines.
- Change trigger, review date, incident/reporting route: Any change to what the assistant can do.

Do not mark PASS solely because an obligation is listed.
