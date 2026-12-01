# L1 — Engineering integrity

**Question:** Is the system engineered correctly? **References:** ISO/IEC 25010, NIST SSDF, OWASP ASVS, secure-by-design and architecture practices.

- Inspect purpose, critical execution paths, system boundaries, ownership, failure propagation, data flow, dependencies and architecture decisions.
- Review correctness, maintainability, complexity, coupling, duplicated logic, dead code, unused configuration, error handling, typing, concurrency and AI-generated overengineering.
- Verify reproducible builds, lockfiles, supported runtimes, dependency provenance, SBOM, secret scanning and vulnerability remediation.
- Threat-model trust boundaries; enforce least privilege, secure defaults, validation, privacy-by-design, least data retention and safe logging.
- Compare documentation with actual implementation; inspect tests for assertion quality, fixtures, hidden mocks and testability.
- Independent human or agent review must challenge assumptions, not merely summarise diffs. Trace affected legacy code as necessary.

## Gate
Mandatory build, static and security checks pass; no unresolved blocking risk; critical paths and ADRs reviewed independently; approved exceptions documented. Evidence: revision, review notes, scan output, build manifest. Coverage of inspected paths must be explicit, not inferred from a clean CI badge.
