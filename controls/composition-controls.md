# Scope and composition controls

Proposed extensions. Default C means instances are presumed critical ([decision policy §2](../methodology/decision-policy.md#2-risk-tiers-proposed-tailoring-not-legal-classification)). Existing L2-CON-02, L3-XCH-03, L5-ART-06 and L6-EVID-05 remain applicable and are not replaced.

| ID | Control | Minimum verification / acceptance | Default |
|---|---|---|---|
| L0-SCP-06 | Scope and dependency completeness | Inventory product responsibilities, source/artifact versions, trust/data/runtime/build boundaries, critical paths and workflows; map applicable controls and owners; independently challenge missing edges and exclusions. Unassessed critical scope is explicit, never pass. | C |
| L6-COMP-07 | Compositional assurance and impact | Every product claim points to evidence at each level: unit, interface, integration and whole system. What one unit assumes, another guarantees, for the same version set; shared risks and emergent behaviour are checked. A change marks all evidence that depends on it, directly or through other units, as EXPIRED, or triggers a conservative broader review. Passing parts never add up to a pass for a critical system claim that is missing or failed. | C |

For a tiny project these controls may be assessed with a single concise manifest and end-to-end test. For a distributed product they may require a versioned dependency graph and federated evidence. The control objective is constant; the assessment depth is risk-proportionate.
