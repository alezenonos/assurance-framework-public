# L3 — Product validation

> **Question:** Do users achieve the intended outcomes?
>
> **References:** ISO 9241-210 human-centred design, WCAG 2.2, exploratory testing and usability engineering.

**In the oven example:** the app and the assistant must agree about the oven, and an approval prompt must name the exact action. [Read the step](../handbook/smart-home-oven.md#6-l3-check-the-user-outcome).

- Use representative personas, tasks and realistic data. Observe discovery, decision-making, comparison, exports, recovery and understanding. Include expert and novice users.
- Execute browser journeys on supported desktop/mobile viewports and browsers; exercise keyboard, screen reader, zoom, focus, contrast and touch. Automated accessibility checks complement manual assessment.
- Challenge visual hierarchy, discoverability, cognitive load, inconsistent terminology, localisation, progress indicators, perceived latency, and error guidance.
- Adversarial journeys: rapid switching, back/forward, multi-tab, duplicate clicks, rotation, offline, timeout, restart, late responses, stale data and exporting during selection change.
- Compare facts and uncertainty across UI, reports, API and AI tools for the same entity and evidence versions. A correct number with a misleading label is a product defect.
- Use independently defined journey oracles; test comprehension with representative humans, not only AI screenshots. Capture before/after screenshots, traces, console/network logs and actual outcomes.

## Gate
All critical journeys pass on supported configurations; no critical accessibility or misleading-information blockers; representative user comprehension evidence for high-impact decisions. Define task success, error rates, time-on-task and accessibility scope. Where an accessibility law applies, WCAG 2.2 AA conformance is checked screen by screen under L3-ACC-08, never by automated scanning alone; elsewhere it is a recommended target. Example task completion target >=90%, with sample size and uncertainty reported; adapt to risk.

## Controls
The controls of this layer, in the order of the [baseline](../methodology/baselines.md), which says when each must be planned:
- [L3-JRN-01](../controls/README.md) Critical journeys
- [L3-ERR-02](../controls/README.md) Error comprehension
- [L3-XCH-03](../controls/README.md) Cross-channel facts
- [L3-UX-04](../controls/README.md) Usability/accessibility
- [L3-CLAIM-05](../controls/README.md) Claim interpretation
- [L3-HUM-06](../controls/regulated-controls.md) Meaningful human oversight
- [L3-TRU-07](../controls/agent-controls.md#l3-tru-07-trustworthy-human-approvals) Trustworthy human approvals
- [L3-ACC-08](../controls/user-facing-controls.md#accessibility-conformance-l3-acc-08) Accessibility conformance
- [L3-AID-09](../controls/user-facing-controls.md#ai-disclosure-and-content-marking-l3-aid-09) AI disclosure and content marking
- [L3-CHO-10](../controls/user-facing-controls.md#fair-consent-and-opt-out-choices-l3-cho-10) Fair consent and opt-out choices
- [L3-EXIT-11](../controls/user-facing-controls.md#exit-as-easy-as-entry-l3-exit-11) Exit as easy as entry
- [L3-PAY-12](../controls/user-facing-controls.md#payment-shows-what-is-authorised-l3-pay-12) Payment shows what is authorised
- [L3-PRC-13](../controls/user-facing-controls.md#truthful-price-and-order-commitment-l3-prc-13) Truthful price and order commitment
- [L3-CSP-14](../controls/user-facing-controls.md#script-integrity-on-payment-pages-l3-csp-14) Script integrity on payment pages
