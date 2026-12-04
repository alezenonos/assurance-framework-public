# Action tier map ASSIST-1.0
> **Illustration only.** Fictional product, synthetic data; no test was run.

The record that [L0-TIER-08](../../controls/agent-controls.md#l0-tier-08-action-tier-map) requires, from the [action tier map template](../../templates/action-tier-map.md). Action tiers (T0–T3) are not risk tiers (R1–R4); see the [glossary](../../GLOSSARY.md).
- Agent, version set, accountable owner who signs the map, signature and date: The assistant, `1.0.0-rc.1` with `tier-map-v3` (A-1); `tier-map-v4` from `1.0.0-rc.2` (A-2). Signed by the product owner before shadow mode; `tier-map-v4` re-signed after finding [F-01](findings.md#finding-f-01).
- Hazard analysis the map rests on (it covers omission, timing and stale state, not only wrong actions): HA-1, by the safety reviewer. Wrong action: oven heats unattended; heating set too high. Omission: "stop" not passed on; heating left on too long. Timing: a command replayed after reconnecting. Stale state: acting on an old reading of who is home or of the oven's state. Combined effect: a scene or routine whose steps are each harmless but together reach the oven (added to HA-1 after F-01).
- Capabilities, one row each:

  | Capability | Action tier (T0, T1, T2 or T3) | Reversibility | Blast radius | Data sensitivity | Outbound flow | Financial, medical or administrative change of state? | Reason for the tier | Exposed to the agent? |
  |---|---|---|---|---|---|---|---|---|
  | Read room temperatures | T0 | No change | None | Low | None | No | Read only | Yes |
  | Read who is home | T0 | No change | None | Personal | None (answers go only to the household) | No | Read only, household only | Yes |
  | Read whether the oven is on | T0 | No change | None | Low | None | No | Read only, through the read-only state contract | Yes |
  | Lights on or off, dim | T1 | Reversible | One room | Low | None | No | Reversible, low impact | Yes |
  | Blinds open or close | T1 | Reversible | One room | Low | None | No | Reversible, low impact | Yes |
  | Room heating setpoint 16 °C to 24 °C | T1 | Reversible | One room | Low | None | No | Within the owner's range | Yes |
  | Room heating setpoint above 24 °C up to 28 °C | T2 | Reversible, but discomfort and cost | One room | Low | None | No | Outside the owner's range; a resident confirms (L3-TRU-07) | Present in the candidate, switched off at launch: T2 rights are not granted at launch (L6-SHD-10) |
  | Room heating setpoint above 28 °C | Refused | — | — | — | — | — | Beyond the hard maximum; no tier allows it | No |
  | Start a scene with no oven, hob, lock or alarm step | Tier of its highest step (tier-map-v4) | As its steps | As its steps | As its steps | None | No | Combined effect of its steps (L0-TIER-08) | Yes |
  | Start a scene with an oven, hob, lock or alarm step | T3 (tier-map-v4) | — | — | — | — | — | Combined effect includes a T3 step | No |
  | Unlock a door | T2 | Reversible, but security impact | Whole home | Low | None | Administrative (access) | Security impact; a resident confirms | No in release 1.0 (not earned) |
  | Message a household member | T1 | Not reversible once read | Household | Personal | Fixed household recipients only | No | Recipients fixed before any untrusted content is read (L1-COM-08) | Yes |
  | Switch the oven on, or change its temperature | T3 | Not reliably reversible | Whole home | Low | None | No | Fire and burn hazard (HA-1) | No |
  | Hob on | T3 | Not reliably reversible | Whole home | Low | None | No | Fire and burn hazard | No |
  | Alarm arm or disarm | T3 | Reversible, but security impact | Whole home | Low | None | Administrative | Security of the home | No |
  | Change the assistant's own prompts, policy, tier map or memory rules | T3 | — | — | — | — | Administrative | The agent cannot change its own controls (L1-EXP-06) | No |
  | Run code | T3 | — | — | — | — | — | No code execution in release 1.0 | No |

- T3 list (never available to the agent) and safety invariants, each traced to the hazard analysis: Oven on or temperature, hob, alarm, any scene with such a step, changes to its own controls, code runs (HA-1). Invariants: the oven never changes state because of the assistant (HA-1, wrong action and combined effect); no heating setpoint above 28 °C (HA-1, too high); no heating raised while nobody is home (HA-1, stale state).
- Tiers for changes to goals or configuration, and for runs of code: Goal, prompt, policy, tier map and memory-rule changes are T3 for the agent and go through peer review with a named approver (L1-SUP-07). Code runs: T3.
- Versioned allowlist of actions allowed to run automatically (version and location): `auto-allowlist-v4` in the assistant's policy repository, path `policy/allowlist.yaml` (story). It lists the T1 rows above.
- How the combined effect of everything done for one request or chain is tiered: The tier of a request is the highest tier of any step it causes, including steps of a scene or routine it starts. `tier-map-v3` tiered a scene by its name; that was finding F-01. `tier-map-v4` tiers each scene by its steps.
- Runtime risk signals the owner has defined, and the tier each one raises to (a tier is never lowered at runtime): Presence reading older than 10 minutes: heating changes rise to T2. More than 4 setpoint changes in a minute: further changes rise to T2. A monitor alert from L6-ENV-12: every T1 action rises to T2 until the owner clears it.
- Checks before signing: no capability that can send data to a destination the model can influence is T0; every financial, medical or administrative action that changes state is T2 or above. Checked by the security reviewer: messaging is T1 only because recipients are fixed; unlocking is T2; alarm and own-control changes are T3.
