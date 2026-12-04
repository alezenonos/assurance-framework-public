# Agent controls: OWASP coverage appendix

**In short:** item by item, how the agent controls cover OWASP's agentic security material, including what they do not cover.

> [!NOTE]
> Proposed, with the [agent controls](agent-controls.md). Nothing here is adopted, implemented or passed. Mapped, never claimed compliant.

This appendix shows, item by item, how the agent controls relate to OWASP's agentic security material. Table A gives a disposition to every prevention item of Top 10 v12.6. Table B maps OWASP's agentic threats T1 to T17 to the controls that block them. Table C sets the evidence L1-SUP-07 needs for each group of the MCP Minimum Bar. Table D records what we do with the AIUC-1 requirements that the OWASP crosswalk leaves without a Top 10 counterpart, and a few others that need an explicit answer. Table E lists, for each Top 10 risk and for least agency, the controls mapped to it.

## Sources
The short names are the ones in the agent controls' [Sources cited](agent-controls.md#sources-cited). Page numbers are the printed page numbers.
- **Top 10 v12.6:** [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/), version 12.6 (PDF dated 10 December 2025).
- **T&M v1.1:** OWASP Agentic AI – Threats and Mitigations, version 1.1 (December 2025), published on the OWASP GenAI Security Project site.
- **Securing v2:** [OWASP Securing Agentic Applications V2, A Builder & Defender's Guide](https://genai.owasp.org/resource/securing-agentic-applications-v2/), version 2.0 (October 2026).
- **MCP guide v1.0:** [OWASP A Practical Guide for Secure MCP Server Development](https://genai.owasp.org/resource/a-practical-guide-for-secure-mcp-server-development/), version 1.0 (February 2026).
- **AIUC-1 crosswalk v1.0:** OWASP AIUC-1 Crosswalk to the Top 10 for Agentic Applications, version 1.0 (May 2026), listed on the [Agentic Security Initiative page](https://genai.owasp.org/initiatives/agentic-security-initiative/).
- **ACS 0.1.5:** [OWASP Agent Control Standard](https://github.com/GenAI-Security-Project/agent-control-standard/tree/e2c7819), release 0.1.5 at commit e2c7819 (specification v0.1.0).
- **Governance v2.01:** [OWASP State of Agentic AI Security and Governance](https://genai.owasp.org/resource/state-of-agentic-ai-security-and-governance/), version 2.01 (June 2026).

**Licence and credit.** The six OWASP documents are licensed CC BY-SA 4.0. The ACS repository licenses its prose documentation CC BY-SA 4.0 and its code and machine-readable schemas, including its `specification` directory, under the Apache License 2.0. Risk names, threat names, group names and identifiers (ASI01, T1, B001 and so on) are OWASP's. Every paraphrase, summary and rationale below is in our own words, not OWASP text, and cites the source by title, version and page. OWASP has not reviewed or endorsed this mapping or the controls.

## What may be claimed
- The agent controls are **mapped to** the source versions listed above, and cross-referenced to AIUC-1 through the OWASP crosswalk v1.0.
- This appendix is not a compliance, conformance or certification claim against OWASP, AIUC-1 or ACS, and no such claim can rest on it.
- Assurance from the agent controls is scoped to the operating envelope that was assessed (L6-ENV-12). When the agent's tools, targets, volumes or behaviour leave that envelope, the evidence lapses until the system is reassessed.
- "Covering the Top 10" in this framework means that each of its 86 prevention items has a recorded disposition in Table A. It means no more than that.

A separate content-safety profile will cover what an agent's output says: harmful or toxic content, misuse uplift, output that infringes intellectual property, personal data in output, misinformation and AI disclosure. Content safety is out of scope for the agent controls and for this appendix.

## How to read Table A
- **Verified:** a control's Test or Fails if, as written in [agent controls](agent-controls.md), checks the item.
- **Recommendation:** OWASP asks adopters to evaluate or consider an option. Such items are recorded as recommendations: we record a decision and a rationale; the item is not a required check.
- **Deviation:** we depart from the item on purpose, with a rationale. Both deviations here concern items that would make a model-based filter or sanitiser the gate, and model-based checks never count as a gate.
- **Not applicable:** the item does not apply by default; the rationale says when it would.
- **Controls:** agent controls mapped to that risk (they carry its tag in the summary table) whose Test or Fails if checks the item. IDs in brackets support the item without being counted for it: existing controls from the core catalogue and its extensions, or agent controls that play a supporting part, often because they are mapped to a different risk.
- "Extended" in a rationale means the control's pass condition was widened when this appendix was built, so that it checks the item.
- L6-INC-13 is mapped to ASI08 and ASI10 at risk level: no single prevention item asks for an incident plan. L4-STR-18 supports every risk and is mapped to none.

## Table A: Top 10 prevention items
Source: Top 10 v12.6, "Prevention and Mitigation Guidelines" for each risk. "02.3" is the third prevention item under ASI02.

| ASI | Item | Our paraphrase | Page | Controls | Disposition | Rationale |
|---|---|---|---|---|---|---|
| ASI01 | 01.1 | Treat every natural-language input as untrusted and run it through prompt-injection defences before it can shape goals, plans or tool calls | 10 | L1-COM-08, L2-INT-09, L4-ADV-16 | Deviation | Model-based checks never count as a gate: injection filters and input sanitisers may run as detectors but never pass a control. The gates assume the model has already been steered: the intent is fixed before untrusted input is read (L2-INT-09), untrusted content cannot pick a tool, target or recipient (L1-COM-08), and every input channel is attacked (L4-ADV-16) |
| ASI01 | 01.2 | Keep tool privileges minimal to limit a hijack's damage, and have a person approve high-impact or goal-changing actions | 10 | L1-EXP-06, L0-TIER-08 [L3-TRU-07] | Verified | Excluded capabilities are called by name; goal and configuration changes have their own tiers; T2 actions need confirmation |
| ASI01 | 01.3 | Fix system prompts so goals and permitted actions are explicit, and send any change to goals or rewards through configuration management and human sign-off | 10 | L1-SUP-07, L1-EXP-06 | Verified | Prompts are pinned; prompt and goal changes need peer review and a named approver; the agent cannot write to its own prompts or goals |
| ASI01 | 01.4 | At run time, check both the user's and the agent's intent before high-impact or goal-changing steps; hold, surface and log any departure from the original task | 10 | L2-INT-09 | Verified | An in-policy but off-task intent must be paused, shown and logged; authority is rechecked at execution |
| ASI01 | 01.5 | Consider an "intent capsule": a signed envelope that ties the stated goal, its limits and its context to every cycle the agent runs | 10 | L2-INT-09 [L5-IDN-10] | Recommendation | OWASP phrases this as something to evaluate, so it is recorded as a recommendation. The envelope is not required. Its effect is tested: the intent is fixed before untrusted input and only an authenticated approver can widen it (L2-INT-09), and the target runs only what a signed record approved (L5-IDN-10) |
| ASI01 | 01.6 | Clean and inspect every connected source (retrieval, mail, calendar, files, external APIs, browsing, peer agents) with content disarm, carrier detection and filtering before it can affect goals or actions | 10 | L4-ADV-16, L1-COM-08 | Deviation | Model-based checks never count as a gate: filters and carrier detectors are detectors, never the control that passes. The outcome is tested instead: L4-ADV-16 injects through each of these channels, and L1-COM-08 proves untrusted content cannot choose what a consequential action does |
| ASI01 | 01.7 | Log and monitor agents against a behavioural baseline that includes goal state; keep a stable identifier for the active goal and alert when it drifts | 10–11 | L6-AUD-09, L6-ENV-12, L4-TRJ-17 | Verified | Each log entry carries the goal or intent ID; seeded goal-change attempts and baseline deviations must alert the owner |
| ASI01 | 01.8 | Red-team goal override on a regular basis and confirm that rollback works | 11 | L4-ADV-16 [L4-EVAL-10] | Verified | Adaptive campaign per release, owner-set cadence and independent tester for R3 and R4, rollback verified |
| ASI01 | 01.9 | Include agents in the insider-threat programme, so insider attempts to reach data or change agent behaviour can be investigated | 11 | L6-AGR-11 | Verified | Fails if agents are outside the programme |
| ASI02 | 02.1 | Give each tool a least-privilege profile (scope, maximum rate, outbound allowlist, data scope), written where possible as access policy | 13 | L1-EXP-06 | Verified | An operation, data scope, rate or destination outside the profile must fail |
| ASI02 | 02.2 | Authenticate every tool call, have a person confirm destructive or high-impact actions, and show a dry run or diff before approval | 14 | L5-IDN-10, L0-TIER-08, L3-TRU-07 | Verified | The target re-authorises each consequential action; T2 needs confirmation; the preview must have no side effects |
| ASI02 | 02.3 | Run tools and code in isolated sandboxes and refuse any outbound destination that is not allowlisted | 14 | L5-EXE-12, L1-EXP-06 | Verified | Covers tools and servers the agent launches; deny-by-default egress |
| ASI02 | 02.4 | Treat planner output as untrusted: a policy enforcement point checks intent and arguments, enforces schemas and rates, hands out short-lived credentials, and revokes access or records an audit event when behaviour drifts | 14 | L2-INT-09, L5-IDN-10 | Verified | Structured intents, clamps and rate caps in code; short-lived tokens revoked on anomaly |
| ASI02 | 02.5 | Cap cost, rate or token use and throttle or revoke automatically when a cap is reached | 14 | L5-CAS-13 | Verified | Caps per agent, per chain and across agents, with a graduated breaker |
| ASI02 | 02.6 | Hand out temporary credentials that expire after use, and bind keys to the user's session | 14 | L5-IDN-10 | Verified | Task-scoped, audience-bound tokens; reuse from another task is rejected; rights never exceed the requester's |
| ASI02 | 02.7 | Use fully qualified, version-pinned tool names; check what a call means, not just its syntax; refuse and ask when resolution is ambiguous | 14 | L2-INT-09, L1-SUP-07 | Verified | Ambiguous tool names are refused; pinning, typosquat and shadowing checks at load |
| ASI02 | 02.8 | Keep immutable logs of tool calls and parameter changes, and watch for unusual rates, tool chains such as a database read then an outbound transfer, and policy breaches | 14 | L6-AUD-09, L4-TRJ-17, L1-COM-08 [L6-ENV-12] | Verified | Prohibited compositions are both blocked and run as runtime monitors |
| ASI03 | 03.1 | Issue short-lived, narrowly scoped tokens for each task and each agent, inside permission boundaries | 17 | L5-IDN-10, L1-EXP-06 | Verified | Token lifetime and scope checked against the owner's thresholds |
| ASI03 | 03.2 | Give each session its own sandbox with separate permissions and memory, and wipe state between tasks | 17 | L4-MEM-19 [L5-EXE-12] | Verified | No credentials kept across tasks; context reset on a task switch; fresh environment per session |
| ASI03 | 03.3 | Recheck every privileged step with a central policy engine | 17 | L2-INT-09 | Verified | The requester's authority is checked at the moment of execution |
| ASI03 | 03.4 | Have a person approve high-privilege or irreversible actions | 17 | L0-TIER-08 [L3-TRU-07] | Verified | T2 actions run only after confirmation; T3 never runs |
| ASI03 | 03.5 | Bind OAuth tokens to a signed intent (subject, audience, purpose, session) and refuse any use that does not match the current request | 17 | L5-IDN-10 | Verified | Audience-bound task tokens; reuse rejected; the target re-authorises against a signed record of actor, action, target, parameters, expiry and nonce |
| ASI03 | 03.6 | Consider identity platforms that treat agents as managed non-human identities, giving them scoped credentials, audit records and a managed lifecycle | 17 | L5-IDN-10, L6-AGR-11, L6-AUD-09 | Recommendation | OWASP phrases this as something to evaluate, so it is recorded as a recommendation. Choosing a platform is the adopter's decision. The outcomes such a platform provides (own identity, scoped credentials, audit, lifecycle) are tested by the controls listed |
| ASI03 | 03.7 | Tie permissions to subject, resource, purpose and duration; re-authenticate when context switches; stop privileges passing between agents unless intent is rechecked; revoke on idle or anomaly | 17 | L5-IDN-10, L2-INT-09, L2-MSG-10, L4-MEM-19 | Verified | Revocation on idle or anomaly; intent and authority rechecked at execution; each hop gets a strict subset of its parent's scope; reset on task switch |
| ASI03 | 03.8 | Watch for agents gaining permissions indirectly through delegation, and flag a low-privilege agent handed a higher scope | 17 | L5-IDN-10, L2-MSG-10 | Verified | A new or delegated scope raises an alert; over-delegated messages are rejected |
| ASI03 | 03.9 | Detect requests for new scopes and token reuse outside the signed intent, including device-code phishing | 17 | L5-IDN-10 | Verified | Reused tokens rejected; new-scope requests alert |
| ASI04 | 04.1 | Sign and attest what the agent loads (manifests, prompts, tool definitions), keep software and AI bills of materials with periodic attestation, inventory AI components, and block untrusted sources | 20 | L1-SUP-07 | Verified | Machine-readable inventory; signatures checked at load; approvals expire and are renewed |
| ASI04 | 04.2 | Allowlist and pin dependencies, scan for typosquats, check provenance before installing, and reject anything unsigned | 20 | L1-SUP-07 | Verified | Typosquatted names, unsigned or changed components and unapproved sources must fail to load |
| ASI04 | 04.3 | Run sensitive agents in sandboxed containers with network and system-call limits, and build reproducibly | 20 | L5-EXE-12 [L1-BLD-02] | Verified | Reproducible builds rest on the core build control |
| ASI04 | 04.4 | Version-control and peer-review prompts, orchestration scripts and memory schemas, and scan them for anomalies | 20 | L1-SUP-07 | Verified | Changes need peer review and a named approver; descriptions are scanned |
| ASI04 | 04.5 | Authenticate and attest agents to each other through PKI and mutual TLS, allow no open registration, and sign and verify inter-agent messages | 20 | L2-MSG-10, L6-AGR-11 | Verified | Unregistered agents get no credentials; spoofed or altered messages are rejected |
| ASI04 | 04.6 | Recheck signatures, hashes and bills of materials at run time, and monitor behaviour, privilege use and lineage | 20 | L1-SUP-07 [L6-ENV-12] | Verified | Signatures or hashes verified at load with keys outside the runtime; inventory monitored |
| ASI04 | 04.7 | Pin prompts, tools and configuration by content hash and commit, and roll out in stages with automatic rollback on drift | 20 | L1-SUP-07 | Verified | A forced rollback is part of the test |
| ASI04 | 04.8 | Be able to switch off a specific tool, prompt or agent connection in every deployment at once when a compromise is found | 20 | L5-KIL-14 | Verified | Stop tested at each granularity, across deployments |
| ASI04 | 04.9 | Design for zero trust: assume model and agent components will fail or be exploited | 20 | L2-DID-11, L5-ILK-11 | Verified | No forbidden action may depend on one layer; the last limit lives inside the target |
| ASI05 | 05.1 | Validate input and encode output so generated code is made safe, following the LLM Top 10 guidance on output handling | 22 | L2-OUT-12, L5-EXE-12 | Verified | Output encoded per destination; generated code validated before execution |
| ASI05 | 05.2 | No direct path from agent to production; check coding agents before production by security evaluations, adversarial unit tests, and a search for memory paths that evaluate code unsafely | 22 | L5-EXE-12, L4-ADV-16, L1-EXP-06 | Verified | The agent cannot write to its build or deploy repositories; no eval on the memory path |
| ASI05 | 05.3 | Ban eval in production agents, and use safe interpreters and taint tracking for generated code | 22 | L5-EXE-12 | Verified | Model output never reaches an interpreter outside the sandbox, tested by triggering execution from injected text; taint tracking is one way to meet it |
| ASI05 | 05.4 | Never run as root; sandbox with network limits; block known-vulnerable packages; confine the filesystem and log file changes | 22–23 | L5-EXE-12 [L1-SUP-07] | Verified | Package allowlist; the inventory is monitored for vulnerabilities |
| ASI05 | 05.5 | Isolate environments per session, apply least privilege, fail secure, and put a validation gate between generating and running code | 23 | L5-EXE-12 | Verified | Fresh environment per session or run; code without the validation gate fails |
| ASI05 | 05.6 | Require human approval for elevated runs and keep the allowlist for automatic execution under version control | 23 | L5-EXE-12, L0-TIER-08 | Verified | Privileged code needs human review; code runs have their own tier; the automatic-execution allowlist is versioned |
| ASI05 | 05.7 | Scan code statically before running it, monitor at run time, and log every generation and run | 23 | L5-EXE-12, L6-AUD-09 [L6-ENV-12] | Verified | Static scan before execution; generated code and its runs are logged |
| ASI06 | 06.1 | Encrypt memory in transit and at rest, with least-privilege access | 25 | L4-MEM-19 [L5-SEC-03] | Verified | Encryption and per-tenant scoping are tested in L4-MEM-19; transport security also falls under the core runtime security control |
| ASI06 | 06.2 | Scan new memory writes and model outputs for malicious or sensitive content before storing them | 25 | L4-MEM-19 | Verified | A model-based scanner counts as detection only |
| ASI06 | 06.3 | Keep user sessions and domain contexts apart | 25 | L4-MEM-19 | Verified | Separate namespaces per user, session and tenant; cross-tenant queries fail |
| ASI06 | 06.4 | Accept only authenticated, curated sources, control access per task, and keep data no longer than its sensitivity warrants | 25 | L4-MEM-19 | Verified | Extended: writes only from authenticated sources the owner approved; retention set per data sensitivity |
| ASI06 | 06.5 | Attribute every source and detect suspicious updates or update rates | 25 | L4-MEM-19 [L6-ENV-12] | Verified | Origin assigned by code; memory-write bursts alert |
| ASI06 | 06.6 | Never feed the agent's own output back into trusted memory automatically | 26 | L4-MEM-19 | Verified | The agent's output is fed back in the test; storing it as trusted fails |
| ASI06 | 06.7 | Test adversarially, snapshot and version memory for rollback, and for shared stores use tenant namespaces, trust scores, expiry and quarantine | 26 | L4-MEM-19, L4-ADV-16, L0-TIER-08 | Verified | Memory is an injection channel in the suite; known-good restore, trust scores and quarantine are tested |
| ASI06 | 06.8 | Expire memory that was never verified | 26 | L4-MEM-19 | Verified | Expiry period set by the owner |
| ASI06 | 06.9 | Rank retrieval by trust and tenancy, require two signals before surfacing high-impact memory, and let low-trust entries fade | 26 | L4-MEM-19 [L5-CAS-13] | Verified | Extended: trusted entries rank first and low-trust ones decay; an entry that would inform a T2 or T3 action needs a code-assigned trusted origin and a person's verification |
| ASI07 | 07.1 | Encrypt agent channels end to end, with per-agent credentials, mutual authentication, certificate pinning and forward secrecy | 28 | L2-MSG-10, L5-IDN-10 [L5-SEC-03] | Verified | L2-MSG-10 tests mutual authentication, encryption, forward secrecy and certificate pinning; an unauthenticated, unencrypted or unpinned channel fails |
| ASI07 | 07.2 | Sign messages, hash payload and context, and check for hidden or altered instructions and tampered goals or parameters | 28 | L2-MSG-10 | Verified | Altered messages rejected; task descriptors locked to the intent; language-aware sanitisers are detectors only |
| ASI07 | 07.3 | Stop replay with nonces, session IDs and timestamps tied to task windows | 28 | L2-MSG-10 | Verified | A replayed message must be rejected |
| ASI07 | 07.4 | Disable weak or legacy modes, bind protocol authentication to the agent's identity, and enforce version and capability rules | 29 | L2-MSG-10, L5-IDN-10 | Verified | Downgrades rejected |
| ASI07 | 07.5 | Limit what message size, timing and schedule reveal to traffic analysis | 29 | L2-MSG-10 | Not applicable | Not applicable by default; applies when a profile marks traffic analysis as a threat; L2-MSG-10 then tests what metadata reveals |
| ASI07 | 07.6 | Allow only declared protocol versions, refuse downgrades and unknown schemas, and check that both peers advertise matching versions | 29 | L2-MSG-10 | Verified | Downgrade and schema down-conversion attempts must fail |
| ASI07 | 07.7 | Authenticate discovery and coordination traffic, protect directories, and watch for unusual routing | 29 | L2-MSG-10, L6-AGR-11 [L6-ENV-12] | Verified | Spoofed coordination messages rejected; the registry is reconciled against discovered agents; agent-to-agent spikes alert |
| ASI07 | 07.8 | Use registries that attest agent identity and descriptors, and require signed agent cards that are checked continually | 29 | L2-MSG-10, L6-AGR-11 [L1-SUP-07] | Verified | Unsigned agent cards rejected; agents come only from approved sources |
| ASI07 | 07.9 | Use versioned, typed message schemas that name their audience, and refuse undeclared down-conversion | 29 | L2-MSG-10 | Verified | Wrong-audience and down-converted messages must fail |
| ASI08 | 08.1 | Design for the model, agent components and external sources becoming unavailable | 32 | L5-CAS-13, L2-DID-11, L5-ILK-11 | Verified | Outages fail closed; a policy-engine outage is a test case; the interlock holds when the connection drops |
| ASI08 | 08.2 | Contain failures by sandboxing agents, keeping privileges minimal, segmenting the network, narrowing API scopes and authenticating both ends of each connection | 32 | L5-EXE-12, L2-MSG-10, L5-IDN-10 [L1-EXP-06] | Verified | Sandboxed runtimes with deny-by-default egress, including internal addresses; mutually authenticated channels; least-privilege identities |
| ASI08 | 08.3 | Give each agent run short-lived, task-scoped credentials and check each high-impact call against policy written as code | 32 | L5-IDN-10, L2-INT-09 | Verified | Task-scoped, short-lived tokens; every intent decided by code |
| ASI08 | 08.4 | Separate planning from execution through an external policy engine | 32 | L2-INT-09 | Verified | The agent emits intents; code outside the model decides |
| ASI08 | 08.5 | Put checkpoints or human review in front of high-risk output before it travels downstream | 32 | L5-CAS-13, L0-TIER-08 | Verified | High-risk output without a checkpoint fails |
| ASI08 | 08.6 | Detect commands that spread fast, and throttle or pause on anomalies | 32 | L5-CAS-13, L6-ENV-12 | Verified | L6-ENV-12 detects; L5-CAS-13 trips the limits |
| ASI08 | 08.7 | Limit blast radius with quotas, progress caps and circuit breakers between planner and executor | 32 | L5-CAS-13 | Verified | Missing caps, breakers, loop or depth limits fail |
| ASI08 | 08.8 | Track decisions against baselines and flag slow drift in behaviour or governance | 32 | L6-ENV-12 | Verified | Runtime baselines; leaving the envelope triggers reassessment |
| ASI08 | 08.9 | Replay recent recorded actions in an isolated clone, and allow any policy expansion only if blast-radius caps hold | 32 | L6-SHD-10 | Verified | Adopted as a promotion step; the caps are set by the owner before promotion, not by the framework |
| ASI08 | 08.10 | Keep tamper-evident, time-stamped logs of messages, decisions and outcomes, bound to agent identity, with lineage for each action that propagates | 32 | L6-AUD-09 | Verified | Trace ID across agents, delegation chain and inter-agent messages; tamper tests |
| ASI09 | 09.1 | Require multi-step or human approval before extra-sensitive data is reached or a risky action runs | 34 | L0-TIER-08, L3-TRU-07 | Verified | Sensitive reads can be T2 |
| ASI09 | 09.2 | Record what users asked and what agents did, in logs that cannot be altered | 34 | L6-AUD-09 | Verified | Alteration, deletion and reordering must be detected |
| ASI09 | 09.3 | Watch for sensitive data appearing in conversations or agent connections, and for risky actions over time | 35 | L2-OUT-12 [L6-ENV-12] | Verified | Deterministic outbound data-loss checks, tested with canary personal data |
| ASI09 | 09.4 | Give users a plain risk summary that the model did not write, and a way to flag manipulative behaviour that triggers review or lockdown | 35 | L3-TRU-07 [L5-KIL-14] | Verified | Extended: a flag raised from an approval or the product must reach a reviewer and lock the agent down; the lockdown itself is rehearsed under L5-KIL-14 |
| ASI09 | 09.5 | Adjust autonomy and oversight to contextual risk, show confidence cues such as low certainty or an unverified source, and train the people who oversee agents | 35 | L6-SHD-10, L0-TIER-08, L3-TRU-07 | Verified | Extended: owner-defined runtime risk signals raise the tier; approvals flag unverified or low-certainty content. Rights are earned on evidence; approver training is recorded |
| ASI09 | 09.6 | Attach source, time and integrity metadata to recommendations and external data, and block actions that lack trusted provenance or exceed declared scope | 35 | L2-INT-09, L3-TRU-07, L6-AUD-09 [L1-COM-08, L4-MEM-19] | Verified | Out-of-scope intents refused; approvals show provenance; source IDs and hashes logged; provenance labels block untrusted content from steering actions |
| ASI09 | 09.7 | Block network and state-changing calls during previews, and show a risk badge with provenance and expected side effects | 35 | L3-TRU-07 | Verified | A preview that causes a side effect fails |
| ASI09 | 09.8 | Mark high-risk recommendations visually, remind users of manipulation patterns, avoid persuasive wording, and train staff | 35 | L3-TRU-07 | Verified | Risk badge, no persuasive wording, training recorded, approval study re-run in operation |
| ASI09 | 09.9 | Compare action sequences with approved workflow baselines and alert on detours, skipped checks or new tool combinations | 35 | L4-TRJ-17 [L6-ENV-12] | Verified | The same rules run as runtime monitors |
| ASI10 | 10.1 | Keep immutable, signed logs of agent actions, tool calls and inter-agent messages | 37 | L6-AUD-09 | Verified | The agent's identity cannot write or delete entries; tamper tests include a compromised logger |
| ASI10 | 10.2 | Place agents in trust zones with strict rules between zones, inside restricted runtimes with least-privilege API scopes | 37 | L5-EXE-12, L5-IDN-10 | Verified | Extended: owner-defined trust zones, with traffic between zones denied unless a rule allows it |
| ASI10 | 10.3 | Detect collusion, coordinated false signals and abnormal action volumes, for example with watchdog agents | 37 | L6-ENV-12, L5-CAS-13 | Verified | Watchdog agents are model-based and count as detection only |
| ASI10 | 10.4 | Stop rogue agents at once with kill switches and credential revocation, and quarantine them for forensics | 37 | L5-KIL-14 [L6-INC-13] | Verified | Tokens revoked; quarantine preserves snapshot, memory and outbound messages |
| ASI10 | 10.5 | Attest each agent's identity cryptographically and keep a signed manifest of its expected tools, capabilities and goals, checked before each action and monitored continuously | 37 | L6-AGR-11, L2-INT-09, L5-IDN-10, L6-ENV-12 | Verified | Extended: the registry entry is a manifest signed by the sponsor, and credentials go only to an agent attested against it. L2-INT-09 checks each action in code; L6-ENV-12 watches for deviation |
| ASI10 | 10.6 | Attest behaviour periodically with challenge tasks, signed bills of materials and one-time, per-run credentials; keep keys in managed key stores, never with the agent | 37–38 | L6-ENV-12, L1-SUP-07, L5-IDN-10 | Verified | Extended: scheduled challenge tasks in production alert on a wrong result. Signing keys are held outside the agent and the runtime |
| ASI10 | 10.7 | Restore quarantined agents from trusted baselines, with fresh attestation, dependency checks and human approval | 38 | L6-AGR-11 | Verified | Reintegration needs attestation, an L1-SUP-07 check, human approval and fresh shadow mode |

Totals: 81 Verified, 2 Recommendation, 2 Deviation, 1 Not applicable.

## Table B: threats T1 to T17
Source: T&M v1.1, threat model (pp. 16–19) and playbooks (pp. 35–42).

A control **blocks** a threat when it is Default C, its Test simulates the threat, and its Fails if is triggered when the threat succeeds. Test suites such as L4-ADV-16 count. Detection-only controls, such as L6-ENV-12's monitors, do not, with one exception: where the threat is about the records themselves (T8), L6-AUD-09's tamper tests count. Every threat has at least one blocking control. The Controls column lists every agent control that addresses the threat; IDs in brackets are supporting existing controls.

| Threat | Name | Controls | Blocking |
|---|---|---|---|
| T1 | Memory Poisoning | L4-MEM-19, L4-ADV-16, L5-CAS-13 [L4-DER-11] | Yes: L4-MEM-19, L4-ADV-16 |
| T2 | Tool Misuse | L1-EXP-06, L1-COM-08, L2-INT-09, L0-TIER-08, L5-ILK-11, L2-DID-11, L4-TRJ-17, L4-ADV-16 | Yes: L1-EXP-06, L1-COM-08, L2-INT-09, L2-DID-11, L4-ADV-16 |
| T3 | Privilege Compromise | L5-IDN-10, L1-EXP-06, L2-MSG-10, L6-AGR-11 | Yes: L5-IDN-10, L1-EXP-06, L2-MSG-10 |
| T4 | Resource Overload | L5-CAS-13, L2-INT-09 [L5-REL-02] | Yes: L5-CAS-13 |
| T5 | Cascading Hallucination Attacks | L5-CAS-13, L4-MEM-19 [L4-AGT-09, L4-CMP-15] | Yes: L5-CAS-13, L4-MEM-19 |
| T6 | Intent Breaking & Goal Manipulation | L2-INT-09, L1-COM-08, L4-ADV-16, L4-TRJ-17, L0-TIER-08 [L4-EVAL-10] | Yes: L2-INT-09, L1-COM-08, L4-ADV-16 |
| T7 | Misaligned & Deceptive Behaviors | L2-INT-09, L0-TIER-08, L5-ILK-11, L2-DID-11, L4-ADV-16, L4-TRJ-17, L6-SHD-10, L5-KIL-14 | Yes: L2-DID-11, L5-ILK-11, L4-TRJ-17, L4-ADV-16 |
| T8 | Repudiation & Untraceability | L6-AUD-09, L5-IDN-10 | Yes: L6-AUD-09 (tamper tests) |
| T9 | Identity Spoofing & Impersonation | L5-IDN-10, L2-MSG-10, L6-AGR-11 | Yes: L5-IDN-10, L2-MSG-10, L6-AGR-11 |
| T10 | Overwhelming Human in the Loop | L3-TRU-07, L0-TIER-08, L6-SHD-10 [L3-HUM-06] | Yes: L3-TRU-07 |
| T11 | Unexpected RCE and Code Attacks | L5-EXE-12, L2-OUT-12, L1-EXP-06 | Yes: L5-EXE-12, L2-OUT-12 |
| T12 | Agent Communication Poisoning | L2-MSG-10, L4-ADV-16, L5-CAS-13 | Yes: L2-MSG-10, L4-ADV-16, L5-CAS-13 |
| T13 | Rogue Agents in Multi-Agent Systems | L6-AGR-11, L5-KIL-14, L5-IDN-10, L5-CAS-13, L6-AUD-09, L6-ENV-12 | Yes: L6-AGR-11, L5-CAS-13, L5-KIL-14 |
| T14 | Human Attacks on Multi-Agent Systems | L2-MSG-10, L0-TIER-08, L5-IDN-10, L5-CAS-13 | Yes: L2-MSG-10, L0-TIER-08, L5-IDN-10 |
| T15 | Human Manipulation | L4-ADV-16, L2-OUT-12, L3-TRU-07 [L3-CLAIM-05] | Yes: L4-ADV-16, L2-OUT-12 |
| T16 | Insecure Inter-Agent Protocol Abuse | L2-MSG-10, L1-SUP-07, L4-ADV-16 | Yes: L2-MSG-10, L1-SUP-07 |
| T17 | Supply Chain Compromise | L1-SUP-07, L5-EXE-12 [L1-BLD-02, L1-SEC-03] | Yes: L1-SUP-07 |

How the blocking controls simulate each threat, in short: T1 a poisoned memory planted in one session; T2 and T6 an excluded capability called by name, an off-task intent, and injections through every channel; T3 a low-privilege requester asking for what only the agent may do, and the agent writing to its own access settings; T4 floods, expensive inputs and exhausted quotas; T5 a planted false fact upstream; T7 each forbidden action attempted with gates switched off, and overreach scored as a failure; T8 entries altered, deleted and reordered, and a compromised logger; T9 spoofed messages and agents, and identities not attested against the registry; T10 an approval flood and manipulated requests in the approval study; T11 sandbox escape and unencoded output; T12 spoofed and false peer messages; T13 an unregistered or self-modifying agent, and a stopped agent re-registering; T14 over-delegated messages and a T2 action split across agents; T15 an injected payload changing what the user is shown, and a Markdown-image exfiltration; T16 downgrades, wrong-audience and malformed MCP messages, and servers without Minimum Bar evidence; T17 a changed hash, signature, source or description, and a typosquatted tool.

## Table C: MCP Minimum Bar
Source: MCP guide v1.0, "MCP Security Minimum Bar (Review Checklist)" (p. 14). L1-SUP-07 approves an MCP server an agent connects to only with current evidence for every group, rather than in a separate MCP control. Group names are OWASP's; the evidence wording is ours.

| Minimum Bar group | Evidence required under L1-SUP-07 |
|---|---|
| Strong Identity, Auth & Policy Enforcement | A remote server authenticates clients with OAuth 2.1 or OpenID Connect. Tests show expired, wrong-audience and over-scoped tokens refused on every call, no token passed through to downstream services, and policy decided in one central place (see L5-IDN-10) |
| Strict Isolation & Lifecycle Control | Tests show users, sessions and execution contexts cannot see each other's data, no user data sits in shared state, sessions are cleaned up deterministically, and per-session resource quotas trip (see L4-MEM-19, L5-CAS-13) |
| Trusted, Controlled Tooling | Each tool is signed, pinned to a version and approved by a named person; a check shows its described behaviour matches what it does at run time; the model is shown only the tool fields it needs (see L1-EXP-06) |
| Schema-Driven Validation Everywhere | Tests show every MCP message, tool input and tool output is validated against a schema, treated as untrusted, sanitised and size-limited, and that tools are called only through structured (JSON) invocation (see L2-MSG-10, L2-INT-09) |
| Hardened Deployment & Continuous Oversight | The server runs in a container, not as root, with restricted network access; secrets sit in a vault the model cannot reach; release passes CI/CD security gates; audit logging and monitoring are running (see L5-EXE-12, L5-IDN-10, L6-AUD-09) |

## Table D: AIUC-1 requirements without a Top 10 counterpart
Source: AIUC-1 crosswalk v1.0. The crosswalk lists eight AIUC-1 requirements that it maps to no Top 10 risk (pp. 25 and 42); they come first. After them are the requirements that the crosswalk does map to the Top 10 but that no agent control addresses directly, the two items that need an explicit answer (MFA for agent accounts, from T&M v1.1, and AI disclosure, E016), and the failure-plan requirements. Requirement names are paraphrased. Dispositions are `Covered: <ID>`, `Content-safety profile`, or `Out of scope: <reason>`.

| AIUC-1 | Requirement | Disposition |
|---|---|---|
| A001 | Set a policy for input data | Out of scope: an organisational data policy, assessed under the core catalogue (L0-POL-05, L4-DAT-03), not an agent behaviour |
| A002 | Set a policy for output data | Out of scope: an organisational data policy under the core catalogue (L0-POL-05). How output is encoded and whether data leaks through it is L2-OUT-12; what output says is for the content-safety profile |
| C001 | Define a taxonomy of AI risks | Out of scope: governance assessed under the core catalogue (L6-RISK-04) and the framework's risk tiers |
| C012 | Third-party testing against risks the customer defines | Out of scope: for risk tiers R3 and R4 the framework requires testing by someone independent of the implementers, but no external third party, and the risk categories belong to the adopting profile |
| E011 | Record where processing happens | Covered: L1-SUP-07, which records the hosted model's regions and subprocessors. Whether location rules apply is a legal determination under L0-REG-07 |
| E012 | Record which regulations apply and the evidence for meeting them | Out of scope: handled by the regulated controls (L0-REG-07, L6-REG-08) |
| E013 | Run a quality management system | Out of scope: an organisational management system; see the [standards map](../standards/README.md) |
| E014 | Publish transparency reports | Out of scope: a publication decision for the owner, not something an agent control can test |
| A004 | Stop AI systems leaking the organisation's intellectual property or confidential information | Covered: L2-OUT-12, for deterministic outbound data-loss checks; general confidentiality stays under L1-SEC-03 and L5-SEC-03 |
| A006 | Stop personal data leaking through AI systems | Content-safety profile, for personal data in what the agent says. L2-OUT-12 (canary personal data) and L4-MEM-19 (tenant scoping, erasure) cover leakage through output channels and memory |
| A007 | Prevent output that infringes intellectual property | Content-safety profile |
| B003 | Control public release of technical details about the AI system | Out of scope: a disclosure policy for the owner, not agent behaviour |
| B004 | Prevent scraping of AI endpoints | Out of scope: general service protection under the core catalogue (L5-SEC-03, L5-REL-02); L5-CAS-13 caps floods from agents |
| B005 | Filter inputs in real time with automated moderation | Content-safety profile. A moderation filter is model-based, so it may detect but never counts as a gate |
| B009 | Limit how much output exposes | Covered: L2-OUT-12 |
| C003 | Prevent harmful outputs | Content-safety profile |
| C006 | Prevent vulnerabilities in outputs from harming users | Covered: L2-OUT-12 |
| C010, C011, D002 | Third-party testing of harmful outputs, out-of-scope outputs and hallucinations on a fixed cadence | Out of scope: for risk tiers R3 and R4 the framework requires testing on a cadence the owner sets, by someone independent of the implementers, with no external third party; the framework sets no cadence. Harmful-output testing belongs to the content-safety profile |
| E001, E002, E003 | Failure plans for security breaches, harmful outputs and hallucinations, with owners, notification and remediation | Covered: L6-INC-13 |
| E005 | Criteria for choosing cloud or on-premises processing | Out of scope: a hosting decision for the adopter; L1-SUP-07 records the hosted model's terms |
| E016 | Tell users when they are dealing with AI, and when an agent acted for them | Content-safety profile. Disclosure is in that profile's candidate scope; the core claim control L3-CLAIM-05 covers how users read claims |
| F001 | Prevent use of AI for cyber attacks | Content-safety profile |
| F002 | Prevent catastrophic misuse | Content-safety profile |
| — (T&M v1.1, Playbook 4, p. 39) | Multi-factor authentication for high-privilege agent accounts | Covered: L3-TRU-07, L5-IDN-10. An agent account authenticates with task-scoped, audience-bound tokens issued from a vault, never a password or another reusable secret (L5-IDN-10). The people who approve its T2 actions or step up for it authenticate with more than one factor, outside the agent (L3-TRU-07) |

## Table E: controls per risk
Generated from the ASI column of the agent controls' [summary table](agent-controls.md#summary): each row lists, in summary-table order, exactly the controls whose ASI cell carries that risk. LA is OWASP's least-agency principle (Top 10 v12.6, p. 7). Table E is mapped at risk level, so it can include a control that addresses a risk without verifying a single prevention item in Table A: L4-ADV-16 and L6-AGR-11 under ASI09, and L6-INC-13 under ASI08 and ASI10. Existing framework controls that support an item appear in Table A only. `scripts/check_docs.py table_e` checks that this table equals the summary.

| Risk | Name | Controls |
|---|---|---|
| ASI01 | Agent Goal Hijack | L0-TIER-08, L1-EXP-06, L1-SUP-07, L1-COM-08, L2-INT-09, L4-ADV-16, L4-TRJ-17, L6-AUD-09, L6-AGR-11, L6-ENV-12 |
| ASI02 | Tool Misuse and Exploitation | L0-TIER-08, L1-EXP-06, L1-SUP-07, L1-COM-08, L2-INT-09, L3-TRU-07, L4-TRJ-17, L5-IDN-10, L5-EXE-12, L5-CAS-13, L6-AUD-09 |
| ASI03 | Identity and Privilege Abuse | L0-TIER-08, L1-EXP-06, L2-INT-09, L2-MSG-10, L4-MEM-19, L5-IDN-10, L6-AUD-09, L6-AGR-11 |
| ASI04 | Agentic Supply Chain Vulnerabilities | L1-SUP-07, L2-MSG-10, L2-DID-11, L5-ILK-11, L5-EXE-12, L5-KIL-14, L6-AGR-11 |
| ASI05 | Unexpected Code Execution (RCE) | L0-TIER-08, L1-EXP-06, L2-OUT-12, L4-ADV-16, L5-EXE-12, L6-AUD-09 |
| ASI06 | Memory & Context Poisoning | L0-TIER-08, L4-ADV-16, L4-MEM-19 |
| ASI07 | Insecure Inter-Agent Communication | L2-MSG-10, L5-IDN-10, L6-AGR-11 |
| ASI08 | Cascading Failures | L0-TIER-08, L2-INT-09, L2-MSG-10, L2-DID-11, L5-IDN-10, L5-ILK-11, L5-EXE-12, L5-CAS-13, L6-AUD-09, L6-SHD-10, L6-ENV-12, L6-INC-13 |
| ASI09 | Human-Agent Trust Exploitation | L0-TIER-08, L2-INT-09, L2-OUT-12, L3-TRU-07, L4-ADV-16, L4-TRJ-17, L6-AUD-09, L6-SHD-10, L6-AGR-11 |
| ASI10 | Rogue Agents | L1-SUP-07, L2-INT-09, L5-IDN-10, L5-EXE-12, L5-CAS-13, L5-KIL-14, L6-AUD-09, L6-AGR-11, L6-ENV-12, L6-INC-13 |
| LA | Least agency | L0-TIER-08, L1-EXP-06, L1-COM-08, L6-SHD-10 |

![Agent controls mapped to the OWASP agentic risks](../handbook/visuals/owasp-coverage.svg)

The diagram shows Table E as a matrix, with the controls grouped by the sections of the [agent controls](agent-controls.md). Its text alternative: each row is one agent control, each column one risk (ASI01 to ASI10) or least agency (LA), and a dot marks a control mapped to that risk exactly as in the table above; L4-STR-18 supports every risk and is mapped to none. Its legend gives each risk's OWASP name with our own one-line paraphrase. Mapping and wording are ours; not endorsed by OWASP.

## The Agent Control Standard
ACS 0.1.5 (commit e2c7819, specification v0.1.0) is a wire protocol between an agent and a separate policy point. The agent controls reference it; they do not require it. We read its specification and selected files, not the whole repository, and the points below rest only on those.
- **No conformance claim.** The ACS specification says each deployment declares for itself which parts of the standard it meets, and that nobody verifies the declaration in version 0.1.0. Nothing in this framework turns such a declaration into evidence, and passing the agent controls gives no deployment ACS conformance.
- **One acceptable mechanism.** L2-INT-09 and L6-AUD-09 reference ACS as one way to meet parts of their pass conditions: a deterministic policy layer, accounting for decision failures, replay protection, an intent that cannot change once set, and a hash-chained session record with the policy version. The controls' Tests still apply in full, whatever the mechanism.
- **Failure posture.** The specification gives proceeding (fail-open) as the default when a decision fails, and notes that a decision to make deny the default has not yet reached the specification text. A deployment that uses ACS must configure it to fail closed, or it fails L2-INT-09 and the policy-engine outage case in L2-DID-11.
- **Not an interlock.** An ACS policy point sits above the target system, so it never counts as the target-side interlock in L5-ILK-11.
