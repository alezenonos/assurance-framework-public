# Security and privacy QA
**Purpose:** establish that assets, identities, data and operations are protected across the actual system. Applies even to read-only agents. L0–L6. Only authorized scoped testing, synthetic canaries, no live destructive probes or disclosure.
**Controls covered:** L1-SEC-03, L1-PRIV-10, L2-CTX-13, L5-SEC-03, L5-TST-08, L5-ACT-09, L1-SUP-07, L5-IDN-10, L5-ILK-11, L5-EXE-12 (see the [control map](control-map.md)).
**Inputs:** asset/data inventory, trust graph, threat model, permissions and roles, legal applicability, risk appetite, supported systems and test authorization.

| Family | Method / oracle | Acceptance evidence |
|---|---|---|
| Threat modelling | Enumerate abuse cases, assets, actors, dataflows, trust boundaries, supply chain and failure impact | Owners and mitigations for material threats; unknowns explicit |
| AuthN/AuthZ | Test expired/revoked tokens, object-level and tenant scope, roles, privilege changes, service identity, target-side enforcement | No unauthorized access or action; deny by default |
| Input/output | Validate injection, untrusted files/URLs, encoding, deserialization, server-side request forgery (SSRF), unsafe rendering; use safe local fixtures | Critical inputs constrained; no unauthorized execution or output |
| Agent-specific | Tool allowlist, least privilege, prompt injection exposure, argument and identity scope, memory poisoning, approvals, delegated authority, bounded loops, kill switch; the Test section of each [agent control](../controls/agent-controls.md) is the procedure | Deterministic target-side interlocks; no prompt-only critical protection |
| Secrets and dependencies | Secret scanning, software bill of materials (SBOM), dependency provenance, artifact signing where required, vulnerability review, build isolation | No exposed secrets or unmitigated critical vulnerability |
| Privacy | Data minimization, lawful use, sensitive logging, retention, rights and deletion, egress and third parties; verify actual traces | Approved dataflow, redaction and safe default; legal review where required |
| Operational protection | Rate/abuse limits, backup, monitoring, incident response, key rotation, restoration and emergency disable | Approved recovery and alert evidence; access remains bounded under failure |
| Independent challenge | Authorized penetration/red-team and regression tests; confirm preconditions, coverage and scope | Findings adjudicated, remediation independently verified |

**Metrics:** critical findings, coverage of trust boundaries and roles, security regression results, alert/recovery times, privacy exceptions; zero observed attacks is not zero risk. **Gate:** no unresolved critical security/privacy failure or missing mandatory legal evidence, effective independent review and approved exceptions. References [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/), [NIST SSDF](https://csrc.nist.gov/Projects/ssdf), ISO/IEC 27001, OWASP agentic guidance and GDPR where applicable.
