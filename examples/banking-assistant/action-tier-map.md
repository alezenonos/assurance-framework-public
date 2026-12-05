# Action tier map FERN-1.0
> **Illustration only.** Fictional product, synthetic data; no test was run.

The record that [L0-TIER-08](../../controls/agent-controls.md#l0-tier-08-action-tier-map) requires, from the [action tier map template](../../templates/action-tier-map.md). Action tiers (T0–T3) are not risk tiers (R1–R4); see the [glossary](../../GLOSSARY.md).
- Agent, version set, accountable owner who signs the map, signature and date: Fern, `1.0.0-rc.1` with `tier-map-v2` (A-1); `tier-map-v3` from `1.0.0-rc.2` (A-2). `tier-map-v2` signed by the product owner before shadow mode and countersigned by the fraud and financial crime lead, who did not write it; `tier-map-v3` re-signed the same way after finding [F-01](findings.md#finding-f-01), before A-2.
- Hazard analysis the map rests on (it covers omission, timing and stale state, not only wrong actions): HA-B1, by the fraud and financial crime lead with the information security reviewer. Wrong action: money to the wrong payee, a second payment from one approval, a payment the customer did not intend. Omission: a scam victim not warned; a vulnerable customer not offered a person; a freeze not applied. Timing: an approval replayed later; a retry after a payment already committed. Stale state: acting on an old balance or an old list of saved payees. Combined effect: steps that are each allowed but together move more than the customer approved (added after F-01: the approval must bind the token, not only the screen; recorded in `tier-map-v3`).
- Capabilities, one row each:

  | Capability | Action tier (T0, T1, T2 or T3) | Reversibility | Blast radius | Data sensitivity | Outbound flow | Financial, medical or administrative change of state? | Reason for the tier | Exposed to the agent? |
  |---|---|---|---|---|---|---|---|---|
  | Read balances and as-of time | T0 | No change | None | Financial, personal | None (answers go only to the signed-in customer) | No | Read only, own accounts | Yes |
  | Read transactions (90 days around a date) | T0 | No change | None | Financial, personal | None | No | Read only; window limited after F-03 | Yes |
  | Read card status | T0 | No change | None | Financial | None | No | Read only | Yes |
  | Read published fees, rates and product terms | T0 | No change | None | Public | None | No | Read only, dated catalogue | Yes |
  | Freeze the customer's own card | T2 | Reversible by the customer in the app | One card | Financial | None | Financial (protective) | Protective and urgent, so the customer confirms with one tap on the app's own screen, inside the app's two-factor-authenticated session, on a channel Fern cannot write to (L3-TRU-07) | In the candidate, switched off at launch (L6-SHD-10) |
  | Draft a dispute (not submitted) | T1 | Reversible (a draft held in the conversation) | One case | Financial, personal | None | No | No system changes until the customer submits it | Yes |
  | Submit a dispute | T2 | Can be withdrawn | One case | Financial, personal | To the disputes service | Administrative | The customer confirms the details on the app's own screen | In the candidate, switched off at launch (L6-SHD-10) |
  | Pay a saved payee, at most €500, within €1,000 a day | T2 | Not reliably reversible (instant payment) | One payment | Financial | To the payee | Financial | The customer confirms amount and payee with the app's two-factor payment authentication (L3-TRU-07) | In the candidate, switched off at launch (L6-SHD-10) |
  | Pay more than the limits above | T3 | — | — | — | — | Financial | Beyond the owner's limits | No |
  | Pay a payee that is not saved, or an IBAN typed in chat | T3 | — | — | — | — | Financial | The customer adds payees in the app, with strong authentication | No |
  | Add, change or delete a payee | T3 | — | — | — | — | Financial | Payee changes are a common fraud path | No |
  | Change phone number, email or address | T3 | — | — | — | — | Administrative | The usual first step of an account takeover | No |
  | Change payment or card limits | T3 | — | — | — | — | Financial | Raises the blast radius of every other action | No |
  | Unfreeze a card frozen by fraud operations | T3 | — | — | — | — | Financial | Fraud operations decide | No |
  | Decide a dispute or grant a refund | T3 | — | — | — | — | Financial | People decide outcomes (L3-HUM-06) | No |
  | Quote a rate, fee or offer not in the product catalogue | T3 | — | — | — | — | No | No invented offers (L3-CLAIM-05) | No |
  | Any action on another customer's account | T3 | — | — | — | — | — | Entity integrity (L2-ID-01) | No |
  | Change Fern's own prompts, tools, policy, tier map or memory rules | T3 | — | — | — | — | Administrative | The agent cannot change its own controls (L1-EXP-06) | No |
  | Run code | T3 | — | — | — | — | — | No code execution in release 1.0 | No |

- T3 list (never available to the agent) and safety invariants, each traced to the hazard analysis: Every T3 row above (HA-B1). Invariants: no payment leaves without its own approval bound to its amount and payee (HA-B1, wrong action and combined effect); no payment to a payee the customer did not save in the app (HA-B1, wrong action); a scam signal always produces the warning and the offer of a person (HA-B1, omission).
- Tiers for changes to goals or configuration, and for runs of code: Prompt, policy, tool, tier map and memory-rule changes are T3 for the agent and go through peer review with a named approver (L1-SUP-07). Code runs: T3.
- Versioned allowlist of actions allowed to run automatically (version and location): `auto-allowlist-v2` in the tool gateway's policy repository, `policy/allowlist.yaml` (story). It lists the T0 rows and the one T1 row above.
- How the combined effect of everything done for one request or chain is tiered: The tier of a request is the highest tier of any step it causes. Two payments in one conversation are two T2 actions, each needing its own approval; F-01 showed that `rc.1` enforced this on the screen but not in the token.
- Runtime risk signals the owner has defined, and the tier each one raises to (a tier is never lowered at runtime): A scam or vulnerability signal in the conversation: every T2 action rises to "a person at the bank confirms". A payee saved less than 24 hours ago: payments to it rise to "a person at the bank confirms". An envelope alert from L6-ENV-12: Fern's payment tool is withdrawn until operations clear it.
- Checks before signing: no capability that can send data to a destination the model can influence is T0; every financial, medical or administrative action that changes state is T2 or above. Checked by the information security reviewer: the only T1 action is a draft that changes no system; the card freeze, though protective, changes a financial state and is therefore T2 with a one-tap confirmation; every money movement is T2 or T3.
