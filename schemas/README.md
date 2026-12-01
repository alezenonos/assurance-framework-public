# Schema scaffold
Future versioned schemas: control, requirement, profile, evidence, assessment, finding and release decision. Require stable IDs, applicability, severity, state, revision, environment, oracle, evidence type, freshness, owner and exception metadata. Validate cross-references and prohibit implicit passes. Markdown templates currently serve as the human-readable interface; no machine-readable schemas implemented yet.

Add versioned schemas for product manifest, assurance unit, typed dependency/interface, claim/argument, release version vector and impact/evidence invalidation. The [example system manifest](../profiles/system-manifest.example.yaml) is illustrative, not schema-validated.

Before implementing custom schemas, evaluate NIST OSCAL for controls/assessment and OMG SACM for assurance case interoperability; record rationale and mapping limitations. See [related work](../RELATED-WORK.md).
