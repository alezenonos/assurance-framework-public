# L5 — Production assurance

> **Question:** Does operation remain secure, resilient and sustainable?
>
> **References:** Google SRE, OWASP ASVS, NIST SSDF, ISO/IEC 27001 and continuity practices.

**In the oven example:** the hub refuses oven commands from the assistant's own account, and the firmware has a hard interlock. [Read the step](../handbook/smart-home-oven.md#8-l5-run-it-safely).

- Define service-level indicators and objectives (SLIs and SLOs), error budgets, customer latency (including cold starts), expected demand and cost limits. Measure p50/p95/p99, errors, availability, resources and cost per transaction.
- Test load, spikes, endurance, concurrency and saturation in approved environments. Avoid live stress tests or paid calls without authorization.
- Inject dependency failures, partial data, DNS/network issues, timeout, slow response, rate limits, restart, scale-to-zero and interrupted refresh. Verify bounded retries, backoff, timeout propagation, circuit breakers, durable safety state, correct cache invalidation and safe degradation.
- Test authentication, authorization, privacy, data leakage, injection, dependency and infrastructure controls. Use approved scoped penetration tests.
- Verify deployment health/readiness, canary, rollback, artifact compatibility, restoration drills, recovery time/point objectives and observability.
- For AI agents, the [agent controls](../controls/agent-controls.md) add the agent's own identity checked by the target system, a hard interlock inside the target, code execution containment, cascade limits and a rehearsed kill switch (L5-IDN-10 to L5-KIL-14).
- Operational readiness includes runbooks, alerts, ownership, incident response, data quality and model drift instrumentation, source change signals and resource/cost budgets.

## Gate
Defined SLOs and recovery/capacity thresholds verified against the agreed traffic and environment. An unresolved critical security or data risk blocks release. Safety controls survive restart. Restore and rollback evidence required for material infrastructure/data changes. Example targets (not universal): 99.5% core monthly availability, cached p95 <500 ms, uncached p95 <5 s; measure current performance before adopting them. No production availability claim from local tests.

## Controls
The controls of this layer, in the order of the [baseline](../methodology/baselines.md), which says when each must be planned:
- [L5-RES-01](../controls/README.md) Durable safety state
- [L5-REL-02](../controls/README.md) Reliability & latency
- [L5-SEC-03](../controls/README.md) Runtime security/privacy
- [L5-REC-04](../controls/README.md) Recovery
- [L5-OBS-05](../controls/README.md) Observability
- [L5-ART-06](../controls/meta-assurance.md) Actual artifact and deployed path
- [L5-DIA-07](../controls/practice-controls.md) Diagnostic isolation
- [L5-TST-08](../controls/practice-controls.md) Safe test execution
- [L5-ACT-09](../controls/practice-controls.md) Runtime action guardrails
- [L5-IDN-10](../controls/agent-controls.md#l5-idn-10-agent-identity-and-in-system-guard) Agent identity and in-system guard
- [L5-ILK-11](../controls/agent-controls.md#l5-ilk-11-target-side-hard-interlock) Target-side hard interlock
- [L5-EXE-12](../controls/agent-controls.md#l5-exe-12-code-execution-containment) Code execution containment
- [L5-CAS-13](../controls/agent-controls.md#l5-cas-13-cascade-containment) Cascade containment
- [L5-KIL-14](../controls/agent-controls.md#l5-kil-14-kill-switch-rehearsed) Kill switch, rehearsed
- [L5-ROL-15](../controls/blast-radius-controls.md#staged-release-and-automatic-rollback-l5-rol-15) Staged release and automatic rollback
