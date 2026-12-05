# L1 — Engineering integrity

> **Question:** Is the system engineered correctly?
>
> **References:** ISO/IEC 25010, NIST SSDF, OWASP ASVS, secure-by-design and architecture practices.

**In the oven example:** the oven's controls are never on the assistant's tool list, so it cannot choose them. [Read the step](../handbook/smart-home-oven.md#4-l1-engineer-it).

- Inspect purpose, critical execution paths, system boundaries, ownership, failure propagation, data flow, dependencies and architecture decision records (ADRs).
- Review correctness, maintainability, complexity, coupling, duplicated logic, dead code, unused configuration, error handling, typing, concurrency and AI-generated overengineering.
- Make the architecture testable, not only documented: write its structural rules (allowed dependencies between modules and layers, no cycles, unit boundaries) as checks that fail the build, set thresholds for coupling, complexity and duplication, and give each claimed quality (scalability, modifiability, availability) a scenario with evidence. Code generated quickly, by people or AI, tends to erode structure first; these checks catch it on every change rather than at the next review.
- Verify reproducible builds, lockfiles, supported runtimes, dependency provenance, a software bill of materials (SBOM), secret scanning and vulnerability remediation.
- Threat-model trust boundaries; enforce least privilege, secure defaults, validation, privacy-by-design, least data retention and safe logging.
- Compare documentation with actual implementation; inspect tests for assertion quality, fixtures, hidden mocks and testability.
- Independent human or agent review must challenge assumptions, not merely summarise diffs. Trace affected legacy code as necessary.
- For AI agents, the [agent controls](../controls/agent-controls.md) add least-agency exposure, session composition and the agent's supply chain (L1-EXP-06, L1-COM-08, L1-SUP-07).

## Gate
The build, static and security checks the project requires pass; no unresolved blocking risk; critical paths and ADRs reviewed independently; approved exceptions documented. Evidence: revision, review notes, scan output, build manifest. Coverage of inspected paths must be explicit, not inferred from a clean CI badge.

## Controls
The controls of this layer, in the order of the [baseline](../methodology/baselines.md), which says when each must be planned:
- [L1-ARC-01](../controls/README.md) Architecture
- [L1-BLD-02](../controls/README.md) Reproducible build
- [L1-SEC-03](../controls/README.md) Secure design
- [L1-MNT-04](../controls/README.md) Maintainability
- [L1-CFG-05](../controls/practice-controls.md) Configuration and enforcement integrity
- [L1-EXP-06](../controls/agent-controls.md#l1-exp-06-least-agency-exposure) Least-agency exposure
- [L1-SUP-07](../controls/agent-controls.md#l1-sup-07-agentic-supply-chain) Agentic supply chain
- [L1-COM-08](../controls/agent-controls.md#l1-com-08-session-composition-rule-of-two) Session composition (Rule of Two)
- [L1-FIT-09](../controls/README.md) Architecture fitness
- [L1-PRIV-10](../controls/blast-radius-controls.md#least-privilege-and-credential-scope-l1-priv-10) Least privilege and credential scope
