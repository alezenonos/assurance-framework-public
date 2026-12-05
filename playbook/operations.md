# Operational QA
**Purpose:** ensure the actual delivered product operates safely and sustainably. Primary layers: L5 and L6; cover installed and hosted systems.
**Controls covered:** L5-RES-01, L5-REL-02, L5-REC-04, L5-OBS-05, L5-ART-06, L5-DIA-07, L5-CAS-13, L5-KIL-14, L5-ROL-15 (see the [control map](control-map.md)).
**Inputs:** deployment and version set, service inventory, service level objectives (SLOs), traffic/workload, dependency SLA, recovery targets, incident owners, privacy and budgets. Agree environment and authorized actions first.

| Family | Test procedure / oracle | Acceptance |
|---|---|---|
| Delivery | Exact image/package/installer, clean target install, dependency compatibility, upgrade/migration, approved post-release smoke that includes edge cases from the [claim inventory](../templates/claim-inventory.md) and [discovery patterns](discovery.md) | Real artifact and integrated version verified; clean build not sufficient alone |
| Capacity | Representative load, spike, stress/endurance in authorized environment; latency, saturation, quotas, memory, cost | Agreed workload/latency/cost envelope; bounded failure at limits |
| Faults | Simulate dependency outage, slow/partial response, timeout, rate limit, restart, duplicate event, cache loss, network split | Explicit safe degradation; retry/backoff/cancellation bounded; durable safety state |
| Health/readiness | Distinguish liveness, readiness, feature availability, data freshness and actual task completion | No green readiness on missing critical dependency; synthetic workflow |
| Observability | Verify logs/metrics/traces, redaction, meaningful SLI and missing-telemetry alerts, alert delivery to owner | Observed event triggers expected alert and runbook; optional diagnostics isolated |
| Recovery | Restore tested backup, recovery time and point objectives (RTO, RPO), rollback exact compatible artifact/data, failover, and rehearsal of each consequential feature's off switch (and, for agents, the kill switch) | Timed recovery, reconciliation, no unapproved data loss |
| Change | Dry run, where the owner requires it, for features that write data or act outside the product: intended effects recorded, not applied, and compared with an independent expected result. Staged release to a limited group the owner chooses (for example one region or one customer cohort), with widen and roll-back criteria recorded before the stage starts; compare with the previous release; version and config provenance | Fresh independent release decision, no silent fallback; a stage widens only when its recorded criteria are met |
| Incident learning | Triage, severity/escalation, record and root cause, corrective/preventive actions and regression | Ownership, evidence, closure verified; regulatory reporting route where applicable |

**Metrics:** availability/error budget, p50/p95/p99 end-to-end including cold start, throughput, saturation, cost per successful task, recovery time/point, alert detection, change failure. Define SLOs and denominator before testing; no production claim from local runs. **Gate:** actual candidate supported, critical failure/recovery/security controls evidenced, agreed SLOs and budgets met, incident/rollback owners ready. References [Google SRE](https://sre.google/books/), ISO 22301, ISO/IEC 27001, and the EU Digital Operational Resilience Act (DORA) where applicable.
