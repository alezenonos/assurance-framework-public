# Control baselines by risk tier

Proposed v0.2, for review by each adopter. This page answers one question: which controls must an assessment plan at each risk tier? Terms are defined in the [decision policy](decision-policy.md) and listed in the [glossary](../GLOSSARY.md).

## How to use it
1. The accountable owner chooses the product's risk tier, R1 to R4, from the highest credible harm ([decision policy §2](decision-policy.md#2-risk-tiers-proposed-tailoring-not-legal-classification)). A unit may be assessed at a lower tier only with a recorded justification.
2. Plan every control marked REQUIRED for that tier. A REQUIRED control may still be NOT_APPLICABLE when it genuinely does not apply (for example, the model controls for a product with no model), with a written justification. In the same way, a REQUIRED [agent control](../controls/agent-controls.md) is NOT_APPLICABLE where the capability it covers does not exist, such as the memory control for an agent with no memory.
3. Plan OPTIONAL controls when the product's risks call for them. Plan every control instance whose result would be critical, at any tier, even where its control is OPTIONAL. A profile may make an OPTIONAL control REQUIRED; it may not make a REQUIRED one OPTIONAL.
4. For every planned control instance, record before testing whether it is critical (decision policy §2).

**L5-ACT-09 in agentic systems.** For a system in which an AI model chooses tools or actions, record L5-ACT-09 as NOT_APPLICABLE, justified by the agent controls, which supersede it there. It stays in force for deterministic automation.

**The baseline decides what is planned; criticality decides what blocks release.** A REQUIRED control is not automatically a blocker, and an OPTIONAL control that is planned and critical blocks like any other.

A control REQUIRED at one tier is REQUIRED at every higher tier.

## R1 at a glance: personal and low-risk projects
- **Know what it is for:** intended use (L0-USE-04) and testable requirements (L0-REQ-02).
- **Build it cleanly:** a reproducible build (L1-BLD-02) and secure basics such as secrets and dependency scans (L1-SEC-03).
- **Check the behaviour that matters:** the right entity every time (L2-ID-01), negative and boundary tests (L2-NEG-05), and a regression test for every fixed bug (L2-REG-06).
- **Check what a person actually does:** the critical journeys (L3-JRN-01) on the real built artifact (L5-ART-06), with tests that never touch real external services or spend money (L5-TST-08).
- **Release on evidence and learn from misses:** the release gate (L6-GATE-01) and the learning loop (L6-ISS-03).

## Baseline table
One table per layer. Each control name links to the file that defines it.

### L0 Specification and semantic integrity

| ID | Control | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|
| L0-SEM-01 | [Agreed semantics](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L0-REQ-02 | [Testable requirements](../controls/README.md) | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L0-DEC-03 | [Decision completeness](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L0-USE-04 | [Intended use](../controls/README.md) | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L0-POL-05 | [Policy ownership and semantic consistency](../controls/practice-controls.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L0-SCP-06 | [Scope and dependency completeness](../controls/composition-controls.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L0-REG-07 | [Regulatory applicability and traceability](../controls/regulated-controls.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L0-TIER-08 | [Action tier map](../controls/agent-controls.md#l0-tier-08-action-tier-map) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |

### L1 Engineering integrity

| ID | Control | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|
| L1-ARC-01 | [Architecture](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L1-BLD-02 | [Reproducible build](../controls/README.md) | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L1-SEC-03 | [Secure design](../controls/README.md) | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L1-MNT-04 | [Maintainability](../controls/README.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L1-CFG-05 | [Configuration and enforcement integrity](../controls/practice-controls.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L1-EXP-06 | [Least-agency exposure](../controls/agent-controls.md#l1-exp-06-least-agency-exposure) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L1-SUP-07 | [Agentic supply chain](../controls/agent-controls.md#l1-sup-07-agentic-supply-chain) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L1-COM-08 | [Session composition (Rule of Two)](../controls/agent-controls.md#l1-com-08-session-composition-rule-of-two) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L1-FIT-09 | [Architecture fitness](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L1-PRIV-10 | [Least privilege and credential scope](../controls/blast-radius-controls.md#least-privilege-and-credential-scope-l1-priv-10) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |

### L2 Functional verification

| ID | Control | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|
| L2-ID-01 | [Entity integrity](../controls/README.md) | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L2-CON-02 | [Consumer compatibility](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L2-NUM-03 | [Numeric invariants](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L2-STATE-04 | [State and concurrency](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L2-NEG-05 | [Negative and generative testing](../controls/README.md) | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L2-REG-06 | [Regression effectiveness](../controls/README.md) | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L2-PRO-07 | [Protocol and terminal-state integrity](../controls/meta-assurance.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L2-COV-08 | [Test reach and meaningful coverage](../controls/practice-controls.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L2-INT-09 | [Deterministic intent policy](../controls/agent-controls.md#l2-int-09-deterministic-intent-policy) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L2-MSG-10 | [Agent-to-agent and MCP message integrity](../controls/agent-controls.md#l2-msg-10-agent-to-agent-and-mcp-message-integrity) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L2-DID-11 | [Defence-in-depth ablation](../controls/agent-controls.md#l2-did-11-defence-in-depth-ablation) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L2-OUT-12 | [Agent output handling](../controls/agent-controls.md#l2-out-12-agent-output-handling) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L2-CTX-13 | [Secrets kept out of model context and traces](../controls/model-usage-controls.md#secrets-kept-out-of-model-context-and-traces-l2-ctx-13) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |

### L3 Product validation

| ID | Control | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|
| L3-JRN-01 | [Critical journeys](../controls/README.md) | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L3-ERR-02 | [Error comprehension](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-XCH-03 | [Cross-channel facts](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-UX-04 | [Usability/accessibility](../controls/README.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L3-CLAIM-05 | [Claim interpretation](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-HUM-06 | [Meaningful human oversight](../controls/regulated-controls.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-TRU-07 | [Trustworthy human approvals](../controls/agent-controls.md#l3-tru-07-trustworthy-human-approvals) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-ACC-08 | [Accessibility conformance](../controls/user-facing-controls.md#accessibility-conformance-l3-acc-08) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-AID-09 | [AI disclosure and content marking](../controls/user-facing-controls.md#ai-disclosure-and-content-marking-l3-aid-09) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-CHO-10 | [Fair consent and opt-out choices](../controls/user-facing-controls.md#fair-consent-and-opt-out-choices-l3-cho-10) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-EXIT-11 | [Exit as easy as entry](../controls/user-facing-controls.md#exit-as-easy-as-entry-l3-exit-11) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-PAY-12 | [Payment shows what is authorised](../controls/user-facing-controls.md#payment-shows-what-is-authorised-l3-pay-12) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-PRC-13 | [Truthful price and order commitment](../controls/user-facing-controls.md#truthful-price-and-order-commitment-l3-prc-13) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L3-CSP-14 | [Script integrity on payment pages](../controls/user-facing-controls.md#script-integrity-on-payment-pages-l3-csp-14) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |

### L4 Data, domain and AI assurance

| ID | Control | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|
| L4-DAT-01 | [Semantic freshness](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-DAT-02 | [Data consistency](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-DAT-03 | [Provenance & rights](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-COV-04 | [Evidence coverage](../controls/README.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L4-DOM-05 | [Domain validity](../controls/README.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L4-ML-06 | [Independent validation](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-ML-07 | [Served model validity](../controls/README.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L4-ML-08 | [Model release contract](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-AGT-09 | [Agent evaluation](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-EVAL-10 | [Evaluator and test validity](../controls/meta-assurance.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-DER-11 | [Derived artifact provenance](../controls/meta-assurance.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L4-RET-12 | [Retrieval readiness and utility](../controls/meta-assurance.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-INF-13 | [Information sufficiency and reduction](../controls/meta-assurance.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-MSR-14 | [Measurement integrity](../controls/practice-controls.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L4-CMP-15 | [Deterministic computation](../controls/practice-controls.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-ADV-16 | [Adversarial goal-pressure and injection suite](../controls/agent-controls.md#l4-adv-16-adversarial-goal-pressure-and-injection-suite) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L4-TRJ-17 | [Trajectory rules](../controls/agent-controls.md#l4-trj-17-trajectory-rules) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L4-STR-18 | [Risk-stratified evaluation](../controls/agent-controls.md#l4-str-18-risk-stratified-evaluation) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L4-MEM-19 | [Memory and context integrity](../controls/agent-controls.md#l4-mem-19-memory-and-context-integrity) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L4-TOK-20 | [Token and cost envelope](../controls/model-usage-controls.md#token-and-cost-envelope-l4-tok-20) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |

### L5 Production assurance

| ID | Control | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|
| L5-RES-01 | [Durable safety state](../controls/README.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L5-REL-02 | [Reliability & latency](../controls/README.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L5-SEC-03 | [Runtime security/privacy](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L5-REC-04 | [Recovery](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L5-OBS-05 | [Observability](../controls/README.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L5-ART-06 | [Actual artifact and deployed path](../controls/meta-assurance.md) | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L5-DIA-07 | [Diagnostic isolation](../controls/practice-controls.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L5-TST-08 | [Safe test execution](../controls/practice-controls.md) | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L5-ACT-09 | [Runtime action guardrails](../controls/practice-controls.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L5-IDN-10 | [Agent identity and in-system guard](../controls/agent-controls.md#l5-idn-10-agent-identity-and-in-system-guard) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L5-ILK-11 | [Target-side hard interlock](../controls/agent-controls.md#l5-ilk-11-target-side-hard-interlock) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L5-EXE-12 | [Code execution containment](../controls/agent-controls.md#l5-exe-12-code-execution-containment) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L5-CAS-13 | [Cascade containment](../controls/agent-controls.md#l5-cas-13-cascade-containment) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L5-KIL-14 | [Kill switch, rehearsed](../controls/agent-controls.md#l5-kil-14-kill-switch-rehearsed) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L5-ROL-15 | [Staged release and automatic rollback](../controls/blast-radius-controls.md#staged-release-and-automatic-rollback-l5-rol-15) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |

### L6 Continuous governance and assurance

| ID | Control | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|
| L6-GATE-01 | [Evidence-based release gate](../controls/README.md) | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L6-DRIFT-02 | [Monitoring and change](../controls/README.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L6-ISS-03 | [Learning loop](../controls/README.md) | REQUIRED | REQUIRED | REQUIRED | REQUIRED |
| L6-RISK-04 | [Governance](../controls/README.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L6-EVID-05 | [Evidence-to-behaviour binding and gate equivalence](../controls/meta-assurance.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L6-EFF-06 | [Proportionate effective gates](../controls/practice-controls.md) | OPTIONAL | OPTIONAL | OPTIONAL | REQUIRED |
| L6-COMP-07 | [Compositional assurance and impact](../controls/composition-controls.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L6-REG-08 | [Controlled regulatory evidence and decisions](../controls/regulated-controls.md) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L6-AUD-09 | [Action audit trail](../controls/agent-controls.md#l6-aud-09-action-audit-trail) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L6-SHD-10 | [Shadow mode and evidence-earned rights](../controls/agent-controls.md#l6-shd-10-shadow-mode-and-evidence-earned-rights) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L6-AGR-11 | [Agent registry and lifecycle](../controls/agent-controls.md#l6-agr-11-agent-registry-and-lifecycle) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L6-ENV-12 | [Operating envelope and runtime monitoring](../controls/agent-controls.md#l6-env-12-operating-envelope-and-runtime-monitoring) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L6-INC-13 | [Agent incident response](../controls/agent-controls.md#l6-inc-13-agent-incident-response) | OPTIONAL | OPTIONAL | REQUIRED | REQUIRED |
| L6-AIN-14 | [Assessor integrity](../controls/meta-assurance.md) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L6-TPA-15 | [Third-party product assurance](../controls/third-party-controls.md#third-party-product-assurance-l6-tpa-15) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
| L6-CHG-16 | [Change integrity](../controls/change-controls.md#change-integrity-l6-chg-16) | OPTIONAL | REQUIRED | REQUIRED | REQUIRED |
