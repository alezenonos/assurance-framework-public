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
All critical journeys pass on supported configurations; no critical accessibility or misleading-information blockers; representative user comprehension evidence for high-impact decisions. Define task success, error rates, time-on-task and accessibility scope. WCAG 2.2 AA is a recommended target, not a claim of conformance based on automated scanning. Example task completion target >=90%, with sample size and uncertainty reported; adapt to risk.

## Controls
The controls of this layer, in the order of the [baseline](../methodology/baselines.md), which says when each must be planned:
- [L3-JRN-01](../controls/README.md) Critical journeys
- [L3-ERR-02](../controls/README.md) Error comprehension
- [L3-XCH-03](../controls/README.md) Cross-channel facts
- [L3-UX-04](../controls/README.md) Usability/accessibility
- [L3-CLAIM-05](../controls/README.md) Claim interpretation
- [L3-HUM-06](../controls/regulated-controls.md) Meaningful human oversight
- [L3-TRU-07](../controls/agent-controls.md#l3-tru-07-trustworthy-human-approvals) Trustworthy human approvals
