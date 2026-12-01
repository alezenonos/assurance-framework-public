# Scope and composition controls

Proposed extensions. Default C means instances are presumed critical on an applicable path (decision policy §2). Existing L2-CON-02, L3-XCH-03, L5-ART-06 and L6-EVID-05 remain applicable and are not replaced.

| ID | Control | Minimum verification / acceptance | Default |
|---|---|---|---|
| L0-SCP-06 | Scope and dependency completeness | Inventory product responsibilities, source/artifact versions, trust/data/runtime/build boundaries, critical paths and workflows; map applicable controls and owners; independently challenge missing edges and exclusions. Unassessed critical scope is explicit, never pass. | C |
| L6-COMP-07 | Compositional assurance and impact | Product claims link to unit, contract, integration and system evidence; verify assumption/guarantee compatibility, version vector, shared risk and emergent behaviour. Changes invalidate affected evidence transitively or trigger conservative broader review. No local-pass aggregation can bypass missing or failed critical system claims. | C |

For a tiny project these controls may be assessed with a single concise manifest and end-to-end test. For a distributed product they may require a versioned dependency graph and federated evidence. The control objective is constant; the assessment depth is risk-proportionate.
