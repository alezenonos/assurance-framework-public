# Data QA
**Purpose:** establish suitability, meaning and lawful use through the lifecycle. Primary layers: L4A (data quality) and L4B (domain assurance); also L0, L2, L5 and L6. Schema validity does not prove truth.
**Controls covered:** L4-DAT-01, L4-DAT-02, L4-DAT-03, L4-COV-04, L4-DER-11 (see the [control map](control-map.md)).
**Inputs:** source inventory, owners, authority, permitted use/retention, population, ID/unit/time definitions, source precedence, transformations, lineage, quality targets and consumer contracts. Use approved synthetic or sanitized fixtures.

| Dimension | Test procedure / oracle | Acceptance evidence |
|---|---|---|
| Identity and referential integrity | Wrong/missing/duplicate entity, joins, tenant and composite keys; independent source matching | Correct association or explicit reject/quarantine |
| Accuracy and consistency | Reconcile against independently authorized reference, totals, units, duplicate/conflicting records; compare cross-channel | Critical facts within preapproved tolerances; conflicting facts explicit |
| Completeness and coverage | Missing rows/columns, missing-not-at-random, spatial support, time windows, denominator population; known positive/negative fixtures | Adequate matching support; insufficient coverage unknown, not zero |
| Freshness and time | Effective vs observation vs retrieval date, timezone, deleted datasets, unchanged field names with changed meaning | Explicit vintage checks at consumer; stale/missing required data not current |
| Schema and semantics | Type/range/enum, semantic migrations, invalid units, version compatibility and contracts at boundaries | Incompatible records quarantined or degraded safely |
| Production data shape | Before designing a feature that reads or changes existing data, profile the production data it will meet: volumes, nulls, legacy values, duplicates and states the fixtures lack. Read-only, approved access, aggregates or a privacy-preserving sample; personal data stays where it is | Fixtures cover the observed shapes, or the gap is recorded as a limitation |
| Transformations | Recompute sample using independent logic, property tests, roundtrip, dedup and idempotent restart | No unintended loss or duplication; lineage reproducible |
| Derived artifacts | Mutate source, transform code, config, dependency or model independently; verify actual index/cache/features hash and rebuild | Artifact bound to full derivation, not merely source IDs |
| Bias and representativeness | Compare source/served populations, selection mechanisms, strata, missingness and distribution shift | Limitations and unsupported cohorts disclosed, critical thresholds met |
| Privacy and rights | Approved source/consent or lawful basis where relevant, minimization, access, retention/deletion, transfers, audit | Evidence from data owner/privacy specialist, not assumed from encryption |
| Operations | Partial refresh, network failure, rollback, schema drift and reconciliation; test alerts and recovery | Fail-safe availability and explicit missing state; provenance preserved |
| Claim definitions and sources | For each claim built on the data, list every definition of its concept found in code, data and docs; apply the source-precedence rule the owner recorded in advance; show vintage at the consumer ([claim inventory](../templates/claim-inventory.md)) | One owner-approved definition per claim; conflicts resolved by the recorded rule or shown as unknown |

**Metrics:** completeness, validity, duplicate/foreign-key rate, independently checked accuracy, source delay, served coverage, drift and quality by subgroup. Define denominator, target and severity; no universal quality score. **Gate:** approved source/use, critical semantic compatibility and quality, reproducible transformations and lineage, no concealed missing/conflicting data. References ISO 19157-1 and ISO 19115 where geographic data is used, data contracts, GDPR where applicable. Keep actual sensitive records outside shared benchmarks.
