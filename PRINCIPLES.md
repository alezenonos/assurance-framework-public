# Principles

1. **Intent before implementation.** Agree on intended use, scope, meaning, constraints, measurable outcomes and failure behaviour. Material ambiguity requires accountable resolution, not silent agent inference.
2. **Evidence before assertion.** A control passes only with sufficient, relevant, reproducible evidence linked to the exact revision, data/model versions and environment. Record each result's evidence class: STATIC, ISOLATED, INTEGRATED, DEPLOYED or EXTERNAL ([decision policy](methodology/decision-policy.md)).
3. **Independent challenge.** Tests must not merely encode the implementation's assumptions. Use independent requirements, reference calculations, external truth, withheld data and qualified reviewers. Different AI models alone do not ensure independence.
4. **Risk-based, non-compensatory assurance.** Critical correctness, security, privacy, safety and data integrity failures block the affected release. Do not average them away. Proportional effort for low-risk changes.
5. **Explicit uncertainty.** Distinguish unknown, unavailable, stale, not applicable, contradictory and negative observations. Do not convert absent evidence to evidence of absence.
6. **End-to-end identity and provenance.** Bind results to the intended entity, input versions, effective dates, source and model release across every boundary and output.
7. **Verification and validation differ.** Verify requirements and validate real customer outcomes. A deterministic correct calculation can produce a misleading conclusion.
8. **Contracts are executable.** Define semantic and structural contracts, consumer expectations, versioning, failure states and compatibility. Test real producers and consumers together.
9. **Quality is lifecycle-wide.** Security, privacy, accessibility and data governance start at L0. The seven layers are lenses, not a waterfall.
10. **Regression is institutional memory.** Every material defect should add a generalized control or regression case, not just a patch. Reassess coverage against escaped defects and held-out examples.
11. **Economical by design.** Prefer deterministic cheap tests and local execution; use targeted browser, scientific and operational tests when risk warrants. Do not trigger paid tests or destructive operations without approval.
12. **No false certification.** Internal conformance is not legal compliance, formal ISO certification or professional accreditation. Track applicable obligations separately.
