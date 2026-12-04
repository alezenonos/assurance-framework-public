# L0 — Specification and semantic integrity

> **Question:** Have we agreed what correct means?
>
> **References:** ISO/IEC/IEEE 29148, controlled language inspired by ASD-STE100 (Simplified Technical English), EARS (Easy Approach to Requirements Syntax), the ubiquitous language of DDD (domain-driven design), SBVR (Semantics of Business Vocabulary and Business Rules), DMN (Decision Model and Notation), BDD (behaviour-driven development) and Design by Contract.

**In the oven example:** the team defines "off" as the oven's own report no older than 60 seconds, so a lost connection can never be shown as "off". [Read the step](../handbook/smart-home-oven.md#3-l0-agree-what-safe-heating-means).

## Practice
- Establish product purpose, intended users, permitted and prohibited uses, stakeholder decision authority and risks. Define non-functional and regulatory requirements where applicable.
- Maintain an approved glossary of the product's terms (the framework's own terms are in its [glossary](../GLOSSARY.md)) with stable IDs, definitions, examples, counterexamples, units, effective dates, states, source precedence, context and owners.
- Use controlled language: one obligation per statement; active voice; named actors; consistent terms; explicit conditions; measurable bounds; avoid vague words (appropriate, fast, safe, current, sufficient) unless defined. Use SHALL for requirements, SHOULD for recommendations and MAY for permission; this local normative vocabulary is not a claim of literal STE conformance.
- Use EARS patterns for ubiquitous, event-driven, state-driven, optional and unwanted behaviour. Use decision tables for multiple conditions; enumerate unknown, stale, conflict, unavailable and not-applicable states.
- Define preconditions, postconditions, invariants, schemas, compatibility, semantic versioning and error contracts. A structurally valid value can still have the wrong meaning or entity.
- Add independent acceptance examples before implementation. Trace requirement → risk → control → test → evidence. Keep material assumptions and decision records.
- Resolve ambiguities with the accountable owner. Agents may recommend alternatives and safely continue unrelated work; never decide consequential semantics unilaterally.
- Apply controlled language to requirements, tool descriptions, issue reports and runbooks; keep UI language understandable and domain-appropriate.

## Gate
All critical requirements are owned, unambiguous, testable, internally consistent, traceable and approved. Enumerate failure and evidence states. Unresolved material ambiguity blocks the affected change. Review semantic changes across all consumers. Provide signed-off or recorded owner decisions and the approved, versioned set of requirements.

## Example (illustrative, not adopted domain policy)
When a response identifies a different entity from the request, the consumer shall reject the response before displaying or caching it. Given request A and valid-looking response B, no value is rendered or cached for A. Identity canonicalization and allowed transformations require an approved definition.

## Controls
The controls of this layer, in the order of the [baseline](../methodology/baselines.md), which says when each must be planned:
- [L0-SEM-01](../controls/README.md) Agreed semantics
- [L0-REQ-02](../controls/README.md) Testable requirements
- [L0-DEC-03](../controls/README.md) Decision completeness
- [L0-USE-04](../controls/README.md) Intended use
- [L0-POL-05](../controls/practice-controls.md) Policy ownership and semantic consistency
- [L0-SCP-06](../controls/composition-controls.md) Scope and dependency completeness
- [L0-REG-07](../controls/regulated-controls.md) Regulatory applicability and traceability
- [L0-TIER-08](../controls/agent-controls.md#l0-tier-08-action-tier-map) Action tier map
