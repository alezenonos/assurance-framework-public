# Blast radius controls

How far a fault can spread decides how much harm it does. That holds both ways: a bad change can break everything that depends on it, and a stolen credential can reach everything it is allowed to touch. These controls limit both, and make the limit something an assessor can check. The Default column (C presumed critical, D decide per instance) is defined in the [decision policy](../methodology/decision-policy.md#2-risk-tiers-proposed-tailoring-not-legal-classification).

| ID | Control | Minimum verification / acceptance | Default |
|---|---|---|---|
| L1-PRIV-10 | Least privilege and credential scope | Every identity the product and its delivery pipeline use (service accounts, CI tokens and workflow permissions, cloud roles, database roles, API and deploy keys) is listed with its owner, the rights it holds, the environments it reaches and its expiry. Each holds only the rights its recorded uses need: no wildcard action or resource without a recorded reason, no long-lived secret where the provider supports a short-lived or federated one, no identity shared across environments or between a person and a service, and none with secrets or write access reachable from untrusted input (such as a pull request from a fork). Every secret has a rotation procedure that has been run at least once. An executed check confirms that each identity on a critical path is denied an action outside its scope. For each identity, its owner has accepted a written statement of what an attacker holding it could reach. | C |
| L5-ROL-15 | Staged release and automatic rollback | A consequential release reaches users in stages (canary, percentage rollout, rings or a feature flag). Each stage has a written limit on how many users or how much traffic it exposes and a minimum time it runs. Promotion to the next stage waits for health signals whose limits were agreed before the release. When a signal crosses its limit, the release rolls back or switches off by itself, without waiting for a person. The rollback was rehearsed in the deployed environment, or a copy of it, after the last change to the release mechanism and within the last quarter, and this release used that same mechanism. Data and interface changes stay compatible across the versions running at the same time (expand, then contract); a change that cannot be undone has its owner's recorded approval and a recovery plan tested under L5-REC-04. | D |

**Consequential release.** A release that changes code, configuration or data that users, payments, personal data or a safety function depend on. The owner records each release treated as not consequential, with the reason. L5-ROL-15 is NOT_APPLICABLE to a product its owner does not deploy (a library, or a package others install), recorded with that reason; software shipped to devices with an update channel is in scope, staged by update rings.

## Two kinds of blast radius

**Change.** A change can break what depends on it. [L6-COMP-07](composition-controls.md) marks the evidence of everything that depends on a change as EXPIRED, or triggers a conservative broader review, and [L0-SCP-06](composition-controls.md) maps the dependencies and critical paths it relies on. L5-ROL-15 limits the damage of what review and tests still miss: few users see a bad release, for a short time, and it goes away without a person having to notice.

**Compromise.** A stolen credential or a hijacked component can do whatever its identity is allowed to do. L1-PRIV-10 keeps that small for the product and its pipeline. For systems in which an AI model chooses tools or actions, the [agent controls](agent-controls.md) go further: each capability has an action tier set partly by its blast radius, and caps and circuit breakers contain a cascade ([L5-CAS-13](agent-controls.md#l5-cas-13-cascade-containment)). [L5-ACT-09](practice-controls.md) does the same for deterministic automation.

## How these relate to other controls

| Topic | Control | This control | Which applies |
|---|---|---|---|
| Least privilege | [L1-SEC-03](README.md) | L1-PRIV-10 | L1-SEC-03 names least privilege as one part of secure design; L1-PRIV-10 assesses it in detail, and its result is the evidence for that part of L1-SEC-03. |
| An agent's own identity | [L5-IDN-10](agent-controls.md#l5-idn-10-agent-identity-and-in-system-guard) | L1-PRIV-10 | An agent's identity is assessed under L5-IDN-10. L1-PRIV-10 covers every other identity, including the pipeline that deploys the agent. |
| Rollback | [L5-REC-04](README.md) | L5-ROL-15 | L5-REC-04 proves that rollback and recovery work and that versions stay compatible; L5-ROL-15 proves that a release rolls back by itself, in stages, before most users see it. |

## Least privilege and credential scope (L1-PRIV-10)

The delivery pipeline is one of the easiest ways in: a CI token with write access to every repository, or a deploy role that can delete the production database, turns one leaked secret into a full compromise. L1-PRIV-10 makes least privilege checkable on its own.

**How to check it.** This is guidance; the table and the list below decide the result.

- Take the list of identities from the running systems (cloud IAM, the CI provider's settings, the database's roles, the secrets store), not from documents.
- Judge "the rights its recorded uses need" by comparing the rights granted with the uses recorded for the identity, or with the provider's access logs over at least 30 days. A right with neither a recorded use nor a logged one is excess.
- CI: each workflow declares its token's permissions; a workflow that a fork's pull request can trigger runs without secrets and with a read-only token; deploy credentials are federated (OIDC) and limited to one environment and branch.
- Cloud and database: production roles cannot be assumed from development; the application's database role cannot change the schema or read tables it does not use.

**Fails when** an identity is missing from the list, or listed without its owner, rights, environments or expiry; it holds a right no recorded use needs; a wildcard has no recorded reason; it serves several environments, or both a person and a service; it is a long-lived secret where the provider supports a short-lived or federated one; untrusted input can reach its secrets or write access; a secret's rotation procedure was never run; the denial check was not run for an identity on a critical path, or the out-of-scope action succeeded; or its owner has not accepted what a compromise of it would reach.

## Staged release and automatic rollback (L5-ROL-15)

L5-REC-04 asks that rollback works. L5-ROL-15 asks that a release does not need a person to use it: exposure grows in steps, and a release that harms the users it reaches goes away by itself. It is REQUIRED at R3 and R4, where a bad release reaching every user at once does material harm. Below R3 it is OPTIONAL, and its Default is D, so the owner decides per release whether an instance is critical.

**How to check it.** This is guidance; the table and the list below decide the result.

- Read the release plan: its stages, the exposure and minimum duration of each, and the health signals (errors, latency, business outcomes, safety events) with their limits, dated before the release.
- Confirm in the deployment system's configuration and history that promotion and rollback are automated, and that this release went through them.
- Read the record of the last rollback rehearsal: when it ran, against which version of the release mechanism, and how long the return to the previous version took. Rehearse with a version built to breach a limit, in a copy of production or behind a stage that exposes no real users.
- A feature flag used as a stage should have an owner, a safe default and a date by which it is removed.

**Fails when** a consequential release reaches all users in one step; a stage has no exposure limit or minimum duration; promotion went ahead without waiting for the signals, or a signal's limit was set after the release started; rollback needs a person to act; the rollback was not rehearsed after the last change to the release mechanism or within the last quarter, or this release used a different mechanism; a rollback would leave data or a consumer in an undefined state; or a change that cannot be undone has no recorded approval and tested recovery plan.
