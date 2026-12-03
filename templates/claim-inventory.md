# Claim inventory <product, version set>
One table per claim (copy the table for each one). A claim is every statement the product makes to a person or another system that someone may act on (a number, a state, a classification, a recommendation, an "available" or "not found"). Use with the [claim-centric traceability protocol](../ASSURANCE-CASE.md#claim-centric-traceability-and-semantic-reconciliation). Blank fields are not a pass.

| Field | Record |
|---|---|
| Claim ID and wording, exactly as shown or sent | |
| Intended interpretation: what a reader is meant to conclude | |
| Canonical concept and its owner (L0-SEM-01, L0-POL-05) | |
| Competing definitions found, and where each is used (code, data, docs, channels) | |
| Entity it is about, and how the entity is identified | |
| Units, precision and rounding | |
| Sources, and the owner's recorded rule for when they disagree or none can be trusted (L0-DEC-03, L4-DAT-02) | |
| Coverage: population, period and area the evidence covers (L4-COV-04) | |
| Vintage: the as-of time of the underlying data, and how it is shown (L4-DAT-01) | |
| Known conflicts and unknowns, and how each is shown to the reader, including the no-observation state (L5-RES-01) | |
| Decisions the claim supports | |
| Prohibited inferences: what a reader must not conclude from it | |
| Trace: requirement, implementation, every channel that shows it, test oracle, deployed artifact | |
| Independent oracle, and the minimum evidence class the claim needs | |
| Comprehension evidence, where the claim is critical under the decision policy's six-item test (L3-CLAIM-05) | |
| Status (decision policy) and open counterevidence | |
