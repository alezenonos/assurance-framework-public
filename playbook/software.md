# Software engineering QA
**Purpose:** establish correctness, architecture, maintainability and reproducible delivery of human or AI-written software. Primary layers: L0 to L2, L5 and L6. Do not infer AI authorship from style.
**Controls covered:** L1-ARC-01, L1-BLD-02, L1-MNT-04, L1-CFG-05, L2-ID-01, L2-CON-02, L2-NUM-03, L2-STATE-04, L2-NEG-05, L2-REG-06, L2-PRO-07, L2-COV-08 (see the [control map](control-map.md)).
**Inputs:** requirements, architecture decision records (ADRs), source graph, agent instructions, issues (open and closed), policy/config, lockfiles, supported platforms, build/release manifests, critical paths. Pin exact head/base and integrated candidate.

| Test family | Procedure and oracle | Evidence / acceptance |
|---|---|---|
| Architecture | Trace actual entrypoints, data/control paths, ownership, imports, trust and failure boundaries against approved intent; find missing graph edges | No unexplained critical path or contradictory contract |
| Code quality | Review cohesion, coupling, duplicated rules, dead paths, speculative abstractions, swallowed errors, invented dependencies/APIs and stale comments; confirm real impact | Reproducible defect or justified exception, not an arbitrary score of lines of code (LOC) or complexity |
| Functional | Equivalence, boundary, negative, property/metamorphic and model/state tests against independent examples/reference implementation | Critical invariants hold, including ID, units, rounding, overflow, missing values and dates |
| Concurrency | Force stale responses, interleavings, duplicate retry, cancellation, timeout, cache invalidation and restart | Correct final state and ownership, bounded resources, no duplicate side effects |
| Interfaces | Actual producer/consumer pairs; enum/schema/semantic changes, wrong entity/date/unit, sparse and malformed payloads | Incompatible pairs rejected, all critical consumers verified |
| Config and packaging | Check missing/unknown keys, precedence, runtime consumer for every rule, deployment files and supported versions | No orphan policy, hidden override or missing artifact dependency |
| Build | Clean exact merged candidate, lockfiles, supported oldest/newest runtime and OS; clean install and actual artifact | Reproducible build and pinned evidence, no local hidden files |
| Test validity | Red-first or targeted mutation, assertions on fixture derivation, include unimported code/scripts, detect focused/skipped tests | Known faulty variant fails for right reason, fixed passes; blocked not green |
| Documentation | Compare claims, APIs, README, migration, ADRs and runbooks to actual implementation | Critical docs and handoff accurate |

**Execution:** graph and risk triage, cohesive review slices including callers/callees, local static/deterministic checks, reproduce counterexamples, actual integration, independent challenge. Tools: linters, type checkers, Semgrep/CodeQL, pytest/Vitest, Hypothesis/fast-check, Pact and mutation testing as appropriate.
**Metrics:** requirement/risk coverage, critical invariant results, meaningful mutation/branch coverage, defect escape, change failure and remediation; disclose denominators and missing paths. Line coverage alone proves little.
**Gate:** applicable critical requirements, negative tests, cross-unit contracts and exact candidate evidence pass; no unresolved blocking risk. Independent reviewer checks fixes. References: ISO/IEC 25010, ISO/IEC/IEEE 29119 family, [NIST SSDF](https://csrc.nist.gov/Projects/ssdf).
