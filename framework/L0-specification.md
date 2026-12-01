# L0 — Specification and semantic integrity

**Question:** Have we agreed what correct means? **References:** ISO/IEC/IEEE 29148, ASD-STE100-inspired controlled language, EARS, DDD ubiquitous language, SBVR, DMN, BDD and Design by Contract.

## Practice
- Establish product purpose, intended users, permitted and prohibited uses, stakeholder decision authority and risks. Define non-functional and regulatory requirements where applicable.
- Maintain an approved glossary with stable IDs, definitions, examples, counterexamples, units, effective dates, states, source precedence, context and owners.
- Use controlled language: one obligation per statement; active voice; named actors; consistent terms; explicit conditions; measurable bounds; avoid vague words (appropriate, fast, safe, current, sufficient) unless defined. Use SHALL for requirements, SHOULD for recommendations and MAY for permission; this local normative vocabulary is not a claim of literal STE conformance.
- Use EARS patterns for ubiquitous, event-driven, state-driven, optional and unwanted behaviour. Use decision tables for multiple conditions; enumerate unknown, stale, conflict, unavailable and not-applicable states.
- Define preconditions, postconditions, invariants, schemas, compatibility, semantic versioning and error contracts. A structurally valid value can still have the wrong meaning or entity.
- Add independent acceptance examples before implementation. Trace requirement → risk → control → test → evidence. Keep material assumptions and decision records.
- Resolve ambiguities with the accountable owner. Agents may recommend alternatives and safely continue unrelated work; never decide consequential semantics unilaterally.
- Apply controlled language to requirements, tool descriptions, issue reports and runbooks; keep UI language understandable and domain-appropriate.

## Gate
All critical requirements are owned, unambiguous, testable, internally consistent, traceable and approved. Enumerate failure and evidence states. Unresolved material ambiguity blocks the affected change. Review semantic changes across all consumers. Provide signed-off or recorded owner decisions and requirement baselines.

## Example (illustrative, not adopted domain policy)
When a response identifies a different entity from the request, the consumer shall reject the response before displaying or caching it. Given request A and valid-looking response B, no value is rendered or cached for A. Identity canonicalization and allowed transformations require an approved definition.
