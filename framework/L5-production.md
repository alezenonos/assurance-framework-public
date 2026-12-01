# L5 — Production assurance

**Question:** Does operation remain secure, resilient and sustainable? **References:** Google SRE, OWASP ASVS, NIST SSDF, ISO/IEC 27001 and continuity practices.

- Define service-level indicators/objectives, error budgets, customer latency (including cold starts), expected demand and cost limits. Measure p50/p95/p99, errors, availability, resources and cost per transaction.
- Test load, spikes, endurance, concurrency and saturation in approved environments. Avoid live stress tests or paid calls without authorization.
- Inject dependency failures, partial data, DNS/network issues, timeout, slow response, rate limits, restart, scale-to-zero and interrupted refresh. Verify bounded retries, backoff, timeout propagation, circuit breakers, durable safety state, correct cache invalidation and safe degradation.
- Test authentication, authorization, privacy, data leakage, injection, dependency and infrastructure controls. Use approved scoped penetration tests.
- Verify deployment health/readiness, canary, rollback, artifact compatibility, restoration drills, recovery time/point objectives and observability.
- Operational readiness includes runbooks, alerts, ownership, incident response, data quality and model drift instrumentation, source change signals and resource/cost budgets.

## Gate
Defined SLOs and recovery/capacity thresholds verified against appropriate traffic and environment. Critical security/data risks unresolved = block. Safety controls survive restart. Restore and rollback evidence required for material infrastructure/data changes. Example targets (not universal): 99.5% core monthly availability, cached p95 <500 ms, uncached p95 <5 s; establish baseline before adopting. No production availability claim from local tests.
