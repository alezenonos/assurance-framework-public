# Product and UI/UX QA
**Purpose:** people can achieve and understand the intended outcome. Applies to native, browser, mobile, conversational, machine-facing and report interfaces. Primary layer: L3; linked to L0, L2, L4 and L5.
**Controls covered:** L3-JRN-01, L3-ERR-02, L3-XCH-03, L3-UX-04, L3-CLAIM-05, L3-HUM-06, L3-TRU-07 (see the [control map](control-map.md)).
**Inputs:** personas, risk, task goals, supported devices/OS/languages, design reference, approved claims, accessibility needs and independent expected outcomes.

| Test family | Procedure / oracle | Evidence / acceptance |
|---|---|---|
| Task effectiveness | Representative users complete realistic goals unaided; distinguish partial/abandoned/critical misunderstandings | Completion, time, errors, observed outcome and sample |
| Discoverability | Navigation, search/filter, back, onboarding, recovery, labels and translation | Critical paths discoverable, consistent terminology |
| Visual and interaction | Real screenshots and visual diff at supported viewports, DPI/zoom, long labels, charts, empty/loading/error | No clipping of critical content or misleading axes |
| Accessibility | Keyboard, focus, screen reader, contrast, resize, targets, announcements; automated axe plus manual checks | Agreed WCAG/native scope; no blocking issue |
| Adversarial journeys | Rapid switch, duplicate clicks, interrupted save/export, reconnect, stale response, multitabs | Correct selected identity and final state, recovery without loss |
| Cross-channel truth | Same entity, evidence version, facts, units, date and uncertainty across UI, API, agent and exported documents | Compare actual artifacts to independent facts, no material contradiction |
| Uncertainty/errors | Distinguish stale, missing, invalid, unavailable, partial, permission and no match; observe comprehension | Users understand limits and next action |
| Oversight | Representative human detects, corrects, overrides and escalates automation under realistic workload | Meaningful intervention, not rubber stamp; monitor automation bias |
| Localization and performance | Dates, currencies, units, languages, timezones, responsiveness, large lists and truthful progress | Correct meaning and agreed user-facing latency |
| Claim comprehension | For critical claims, observe representative users reading them: do they draw the intended conclusion and avoid the prohibited inference recorded in the [claim inventory](../templates/claim-inventory.md)? | Observed interpretation, sample and misreadings; critical misreadings are findings |

**Method:** exploratory charters, automated native/browser journeys, visual regression, manual accessibility, observed human usability. Synthetic personas broaden exploration but do not replace actual users. Tools: Playwright, axe-core, native frameworks, screen readers. **Metrics:** critical journey success, time/errors, critical misunderstanding, accessibility, responsiveness, optional System Usability Scale (SUS) score with its sample and limitations. **Gate:** critical journeys, factual consistency, accessibility and meaningful intervention supported by evidence; no material misleading claim. References ISO 9241-210, [WCAG 2.2](https://www.w3.org/TR/WCAG22/). Medical human factors require additional applicable evidence.
