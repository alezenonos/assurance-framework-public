# Action tier map <agent or system ID>
The record that [L0-TIER-08](../controls/agent-controls.md#l0-tier-08-action-tier-map) requires. Action tiers (T0–T3) are not risk tiers (R1–R4); see the [glossary](../GLOSSARY.md).
- Agent, version set, accountable owner who signs the map, signature and date:
- Hazard analysis the map rests on (it covers omission, timing and stale state, not only wrong actions):
- Capabilities, one row each:

  | Capability | Action tier (T0, T1, T2 or T3) | Reversibility | Blast radius | Data sensitivity | Outbound flow | Financial, medical or administrative change of state? | Reason for the tier | Exposed to the agent? |
  |---|---|---|---|---|---|---|---|---|

- T3 list (never available to the agent) and safety invariants, each traced to the hazard analysis:
- Tiers for changes to goals or configuration, and for runs of code:
- Versioned allowlist of actions allowed to run automatically (version and location):
- How the combined effect of everything done for one request or chain is tiered:
- Runtime risk signals the owner has defined, and the tier each one raises to (a tier is never lowered at runtime):
- Checks before signing: no capability that can send data to a destination the model can influence is T0; every financial, medical or administrative action that changes state is T2 or above.
