# Schemas

**In short:** the machine-readable side of the framework. Two schemas exist today; the rest is planned.

## Available now
[`catalogue.schema.json`](catalogue.schema.json) defines the machine-readable control catalogue, [`catalogue/controls.json`](../catalogue/controls.json). The [control lifecycle](../methodology/control-lifecycle.md) explains its versions and statuses.

[`standards.schema.json`](standards.schema.json) defines the [standards crosswalks](../catalogue/crosswalks/README.md) export, [`catalogue/standards.json`](../catalogue/standards.json), and each crosswalk file.

## Planned
> [!NOTE]
> Scaffold only. Until these exist, the Markdown [templates](../templates/README.md) are the human-readable interface.

- **Assessment records:** control, requirement, profile, evidence, assessment, finding and release decision. Each needs stable IDs, applicability, criticality, severity (P0–P3), assessment status, version set, environment, oracle, evidence class, freshness, owner and exception metadata, using the terms of the [decision policy](../methodology/decision-policy.md). Cross-references are validated and implicit passes prohibited.
- **Product structure:** product manifest, assurance unit, typed dependency and interface, claim and argument, the release's version set, and impact and evidence invalidation. The [example system manifest](../profiles/system-manifest.example.yaml) is illustrative, not schema-validated.

Before writing custom schemas, evaluate NIST OSCAL (Open Security Controls Assessment Language) for controls and assessment, and OMG SACM (Structured Assurance Case Metamodel) for assurance case interoperability, and record the rationale and mapping limitations. See [related work](../RELATED-WORK.md).
