# Schema scaffold
Future versioned schemas: control, requirement, profile, evidence, assessment, finding and release decision. Require stable IDs, applicability, criticality, severity (P0–P3), assessment status, version set, environment, oracle, evidence class, freshness, owner and exception metadata, using the terms of the [decision policy](../methodology/decision-policy.md). Validate cross-references and prohibit implicit passes. Markdown templates currently serve as the human-readable interface; no machine-readable schemas implemented yet.

Add versioned schemas for product manifest, assurance unit, typed dependency/interface, claim and argument, the release's version set, and impact and evidence invalidation. The [example system manifest](../profiles/system-manifest.example.yaml) is illustrative, not schema-validated.

Before implementing custom schemas, evaluate NIST OSCAL (Open Security Controls Assessment Language) for controls and assessment, and OMG SACM (Structured Assurance Case Metamodel) for assurance case interoperability; record rationale and mapping limitations. See [related work](../RELATED-WORK.md).
