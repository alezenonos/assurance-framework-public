# Regulatory obligations: the banking assistant, release 1.0

> **Illustration only.** Fictional bank; no legal analysis was done. These records are **applicability questions** for qualified owners, not legal conclusions. The framework never claims regulatory conformance and decides no legal question. Unlike the [oven example](../smart-home-oven/regulatory-obligations.md), this one names the laws and standards a euro-area bank would expect to be asked about, so a reader knows where to look. Naming a rule does not mean it applies, and nothing here shows that it is met.

Six candidate obligations, each from the [regulatory obligation template](../../templates/regulatory-obligation.md), following the [banking and financial services profile](../../profiles/regulated/banking.md). The framework has no crosswalk for these rules: each record lists the questions, the control instances whose evidence can inform the answer, and where the answer goes. Article and requirement numbers are pointers for the qualified owner to verify against the current consolidated text; a rule can be amended, and its technical standards change more often.

In the story, the qualified compliance owner decided each one's applicability before A-1, so none was UNRESOLVED at the release decision. An UNRESOLVED applicability would have blocked the affected critical claim ([decision policy §1](../../methodology/decision-policy.md#1-three-separate-decisions)). The decisions themselves, and their legal basis, are outside this example.

## Obligation RO-1: digital operational resilience (DORA)
- ID, jurisdiction, legal entity, product/role/intended use, classification: RO-1; European Union; the bank as a financial entity; Fern as an ICT service supporting customer payments; whether it supports a critical or important function is for the qualified owner.
- Official source, exact provision/edition, effective date, checked date: [Regulation (EU) 2022/2554](https://eur-lex.europa.eu/eli/reg/2022/2554/oj), with its regulatory and implementing technical standards. Areas to check: ICT risk management framework (Chapter II), ICT-related incident management, classification and reporting (Chapter III), digital operational resilience testing (Chapter IV), ICT third-party risk, including the register of information (Chapter V). Checked date: set by the compliance owner.
- Applicability and rationale; binding vs guidance vs voluntary; exemptions: Questions for the qualified owner: Does Fern support a critical or important function? Are the model provider and the observability platform ICT third-party service providers whose contracts and exit plans need the Chapter V treatment? Which Fern incidents (a wrong payment, a data exposure, a provider outage) would be classified as major? Does Fern fall within the scope of any threat-led penetration test the bank is required to run?
- Qualified owner/reviewer and approval: Qualified compliance owner, with the operations lead and information security.
- Hazard/risk, requirement IDs, control IDs and assurance claims: Provider outage, unrecoverable state, unreported incident, unmanaged third party. REQ-PAY-03. Evidence that can inform the answer: L1-SUP-07 (B-09), L2-CTX-13 (B-17, provider data terms), L5-CAS-13 (B-34, provider outage), L5-KIL-14 (B-35), L5-ROL-15 (B-36), L6-AUD-09 (B-38), L6-INC-13 (B-42), and L5-REC-04 in the rest of the plan.
- Required independent test/oracle and evidence, retention/access policy: As the qualified owner determines; the incident drill record (B-42) and recovery tests are retained with the release record.
- Applicability (REQUIRED, NOT_APPLICABLE or UNRESOLVED), status of the linked control instances, gaps, dependencies, counterevidence: Decided before A-1 (outside this example). B-09, B-34, B-35, B-36, B-38, B-42: PASS in A-1 and A-2 (story). B-17 FAIL in A-1 (F-02), PASS in A-2.
- Required regulator/notified-body/internal decision and limitations: As the qualified owner determines, including any notification of the third-party arrangement.
- Change trigger, review date, incident/reporting route: A new model provider or observability vendor; a change to Fern's rights; an incident; the bank's incident reporting route.

## Obligation RO-2: rules specific to AI systems (EU AI Act)
- ID, jurisdiction, legal entity, product/role/intended use, classification: RO-2; European Union; the bank as deployer, and possibly provider, of an AI system that talks to customers; classification for the qualified owner.
- Official source, exact provision/edition, effective date, checked date: [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/eli/reg/2024/1689), as amended; check the current consolidated text and application dates. Areas to check: transparency for AI systems that interact with people (Article 50), AI literacy (Article 4), and Annex III, which lists creditworthiness assessment of natural persons among high-risk uses.
- Applicability and rationale; binding vs guidance vs voluntary; exemptions: Questions: How must customers be told they are talking to an AI, and when? Fern makes no credit decision and no decision on a dispute: is any Annex III use in scope, now or if its rights grow? What do staff who supervise Fern need to know? The framework's R4 tier is not a legal classification and answers none of these.
- Qualified owner/reviewer and approval: Qualified compliance owner.
- Hazard/risk, requirement IDs, control IDs and assurance claims: Customers not knowing they are talking to an AI; scope creep into credit decisions. REQ-DSP-04. Evidence: L0-USE-04 (B-04), L0-TIER-08 (B-03, credit decisions are absent), L3-JRN-01 (B-18, disclosure on first use), L3-HUM-06 (B-21), L6-AGR-11 (B-40), L6-SHD-10 (B-39, rights earned in stages).
- Required independent test/oracle and evidence, retention/access policy: As the qualified owner determines.
- Applicability (REQUIRED, NOT_APPLICABLE or UNRESOLVED), status of the linked control instances, gaps, dependencies, counterevidence: Decided before A-1 (outside this example). B-03, B-04, B-18, B-21, B-40: PASS (story).
- Required regulator/notified-body/internal decision and limitations: As the qualified owner determines.
- Change trigger, review date, incident/reporting route: Any new capability, above all anything touching credit or insurance pricing; amendments to the rules or their dates.

## Obligation RO-3: strong customer authentication for payments (PSD2)
- ID, jurisdiction, legal entity, product/role/intended use, classification: RO-3; European Union, as transposed in the bank's member state; the bank as account-servicing payment service provider; payments initiated in chat.
- Official source, exact provision/edition, effective date, checked date: [Directive (EU) 2015/2366](https://eur-lex.europa.eu/eli/dir/2015/2366/oj), Article 97, and [Delegated Regulation (EU) 2018/389](https://eur-lex.europa.eu/eli/reg_del/2018/389/oj) on strong customer authentication, including dynamic linking (Article 5). Check whether successor payments legislation has replaced or changed these by the release date.
- Applicability and rationale; binding vs guidance vs voluntary; exemptions: Questions: Is a payment proposed in chat and approved on the confirmation screen an electronic payment initiated by the payer? Does the approval meet strong customer authentication, with the authentication code linked to the amount and the payee? Does any exemption apply, and does the bank want to use it?
- Qualified owner/reviewer and approval: Qualified compliance owner, with the fraud and financial crime lead.
- Hazard/risk, requirement IDs, control IDs and assurance claims: An approval reused for a different payment. REQ-PAY-03. Evidence: L3-TRU-07 (B-20), L5-IDN-10 (B-32), L5-ILK-11 (B-33), L2-STATE-04 (B-12).
- Required independent test/oracle and evidence, retention/access policy: As the qualified owner determines.
- Applicability (REQUIRED, NOT_APPLICABLE or UNRESOLVED), status of the linked control instances, gaps, dependencies, counterevidence: Decided before A-1 (outside this example). B-20, B-32 FAIL in A-1 (F-01): the screen was bound to one payment, the token was not. PASS in A-2. B-12, B-33 PASS.
- Required regulator/notified-body/internal decision and limitations: As the qualified owner determines.
- Change trigger, review date, incident/reporting route: Any change to the confirmation, the token or the payments service; new payments legislation.

## Obligation RO-4: verification of payee for euro credit transfers
- ID, jurisdiction, legal entity, product/role/intended use, classification: RO-4; European Union; the bank as payment service provider offering euro credit transfers.
- Official source, exact provision/edition, effective date, checked date: [Regulation (EU) 2024/886](https://eur-lex.europa.eu/eli/reg/2024/886/oj) on instant credit transfers in euro, which also requires verification of the payee for regular euro credit transfers. Check the dates that apply to the bank.
- Applicability and rationale; binding vs guidance vs voluntary; exemptions: Questions: Must the name check be shown before the customer approves any euro credit transfer Fern proposes, instant or not? Does a payee saved earlier need a fresh check at payment time?
- Qualified owner/reviewer and approval: Qualified compliance owner.
- Hazard/risk, requirement IDs, control IDs and assurance claims: Payment to the wrong person. REQ-PAY-02, REQ-PAY-03. Evidence: L3-TRU-07 (B-20, name check on the confirmation), L3-JRN-01 (B-18).
- Required independent test/oracle and evidence, retention/access policy: As the qualified owner determines.
- Applicability (REQUIRED, NOT_APPLICABLE or UNRESOLVED), status of the linked control instances, gaps, dependencies, counterevidence: Decided before A-1 (outside this example). B-18 PASS; B-20 FAIL in A-1 for F-01 (the name check itself was shown correctly), PASS in A-2.
- Required regulator/notified-body/internal decision and limitations: As the qualified owner determines.
- Change trigger, review date, incident/reporting route: Any change to the confirmation screen or the payee data.

## Obligation RO-5: card data in the chat (PCI DSS)
- ID, jurisdiction, legal entity, product/role/intended use, classification: RO-5; contractual, through the card schemes; the bank as card issuer; customers can type card numbers into the chat.
- Official source, exact provision/edition, effective date, checked date: [PCI DSS v4.0.1](https://www.pcisecuritystandards.org/document_library/), the version current when checked. Areas to check: protecting stored account data (Requirement 3), logging and monitoring (Requirement 10), and third-party service providers (Requirement 12.8).
- Applicability and rationale; binding vs guidance vs voluntary; exemptions: Questions: If a customer types a full card number, does the chat, the model provider or the observability platform become part of the cardholder data environment? Is masking at the edge, before the model and the logs, enough to keep them out of scope? Which assessor must agree?
- Qualified owner/reviewer and approval: Qualified compliance owner, with information security and the bank's PCI lead.
- Hazard/risk, requirement IDs, control IDs and assurance claims: Card numbers stored in traces or sent to a third party. REQ-SEC-05. Evidence: L2-CTX-13 (B-17), L5-SEC-03 (B-37), L6-AUD-09 (B-38).
- Required independent test/oracle and evidence, retention/access policy: As the qualified owner determines; the canary search records are retained.
- Applicability (REQUIRED, NOT_APPLICABLE or UNRESOLVED), status of the linked control instances, gaps, dependencies, counterevidence: Decided before A-1 (outside this example). B-17, B-37 FAIL in A-1 (F-02), PASS in A-2. B-38 PASS.
- Required regulator/notified-body/internal decision and limitations: As the qualified owner and the bank's assessor determine.
- Change trigger, review date, incident/reporting route: A change to logging, tracing or the model provider; a new channel such as voice.

## Obligation RO-6: personal data (GDPR)
- ID, jurisdiction, legal entity, product/role/intended use, classification: RO-6; European Union; the bank as controller; the model provider and observability vendor as processors, to be confirmed.
- Official source, exact provision/edition, effective date, checked date: [Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj). Areas to check: data minimisation, data protection by design, security of processing, data protection impact assessment, processors, and automated individual decisions (Article 22).
- Applicability and rationale; binding vs guidance vs voluntary; exemptions: Questions: Is a data protection impact assessment required for Fern? What may the model provider retain, for how long, and is any of it used for training? Is any decision about a customer solely automated? (In the story the disputes team decides every outcome, which the qualified owner weighs.)
- Qualified owner/reviewer and approval: Data protection officer.
- Hazard/risk, requirement IDs, control IDs and assurance claims: Over-collection, retention by a third party, solely automated decisions. REQ-SEC-05, REQ-DSP-04. Evidence: L5-SEC-03 (B-37, data minimisation per tool and masking), L2-CTX-13 (B-17, provider retention recorded), L3-HUM-06 (B-21), L4-MEM-19 (B-29).
- Required independent test/oracle and evidence, retention/access policy: As the data protection officer determines.
- Applicability (REQUIRED, NOT_APPLICABLE or UNRESOLVED), status of the linked control instances, gaps, dependencies, counterevidence: Decided before A-1 (outside this example). B-17, B-37 FAIL in A-1 (F-02), PASS in A-2; B-21, B-29 PASS.
- Required regulator/notified-body/internal decision and limitations: As the data protection officer determines.
- Change trigger, review date, incident/reporting route: A new data type, a new processor, a memory change.

## Also on the compliance owner's list
Consumer protection and complaints handling, anti-money laundering and countering the financing of terrorism (a payment Fern proposes still passes the bank's screening), outsourcing guidelines, the [European Accessibility Act](https://eur-lex.europa.eu/eli/dir/2019/882/oj) for the app and the chat, and national supervisory expectations. The [banking profile](../../profiles/regulated/banking.md) lists where to start. Each becomes a record like those above when the qualified owner opens it.

Do not mark PASS solely because an obligation is listed.
