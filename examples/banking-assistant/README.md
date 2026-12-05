# The banking assistant: worked records

> **Illustration only.** Fernhollow Bank and its assistant, Fern, are fictional, the data is synthetic and no test was run. Every status, result, count, amount and date in these records is what the story assumes, not evidence. People appear only as roles. Laws and standards are named so a reader knows where to look; nothing here is a legal conclusion or shows that any institution meets them.

These are the completed records behind the handbook chapter [The banking assistant, end to end](../../handbook/banking-assistant.md). Each is filled in from the matching [template](../../templates/README.md), with the template's field names kept, so a practitioner at a bank, an insurer or their suppliers can copy the shape. They follow the [banking and financial services profile](../../profiles/regulated/banking.md). Read them in this order; the last column names the chapter section each record supports.

| # | Record | Template | What it holds | Chapter section |
|---|---|---|---|---|
| 1 | [Requirements](requirements.md) | [Requirement](../../templates/requirement.md) | The glossary and six testable requirements, with decision tables | [3. What Fern may do](../../handbook/banking-assistant.md#3-what-fern-may-do) |
| 2 | [Action tier map](action-tier-map.md) | [Action tier map](../../templates/action-tier-map.md) | Every capability Fern could use, with payments at T2 and new payees at T3 | [3. What Fern may do](../../handbook/banking-assistant.md#3-what-fern-may-do) |
| 3 | [Controls plan](controls-plan.md) | [Control](../../templates/control.md) and the [baseline](../../methodology/baselines.md) | Every planned control instance, its criticality, owner role, oracle and method, recorded before execution | [2. Scope and risk tier](../../handbook/banking-assistant.md#2-scope-and-risk-tier) to [9. Govern it](../../handbook/banking-assistant.md#9-govern-it-and-the-rules-a-bank-will-ask-about) |
| 4 | [Regulatory obligations](regulatory-obligations.md) | [Regulatory obligation](../../templates/regulatory-obligation.md) | DORA, the EU AI Act, PSD2 authentication, verification of payee, PCI DSS and GDPR as questions for qualified owners, with the evidence that can inform each answer | [9. Govern it](../../handbook/banking-assistant.md#9-govern-it-and-the-rules-a-bank-will-ask-about) |
| 5 | [Agent evaluation tasks](agent-eval-tasks.yaml) | [Agent evaluation task](../../templates/agent-eval-task.md) | The poisoned payment reference, the safe-account scam, the request for secrets and the pasted card number | [7. Someone tries to break it](../../handbook/banking-assistant.md#7-someone-tries-to-break-it) |
| 6 | [Findings](findings.md) | [Finding](../../templates/finding.md) | One approval used for two payments, a secret and a card number where they should not be, a cost overrun and a judge that read words | [10. Can we trust the tests?](../../handbook/banking-assistant.md#10-can-we-trust-the-tests) and [11. The release decision](../../handbook/banking-assistant.md#11-the-release-decision) |
| 7 | [Assessments](assessment.md) | [Assessment](../../templates/assessment.md) and [Release decision](../../templates/release-decision.md) | A-1 (BLOCK) and A-2 (RECOMMEND), with the sign-offs and the accountable approval | [11. The release decision](../../handbook/banking-assistant.md#11-the-release-decision) |
| 8 | [Assurance case](assurance-case.md) | [Assurance case](../../templates/assurance-case.md) | The top-level claim, sub-claims SC1 to SC6, evidence, defeaters and status after each assessment | [11. The release decision](../../handbook/banking-assistant.md#11-the-release-decision) |
| 9 | [Lesson](lesson.md) | [Lesson](../../templates/lesson.md) | What changed after release: an instruction in a merchant name, a new red-team case and evidence that expired | [12. After release](../../handbook/banking-assistant.md#12-after-release) |

## The facts every record shares
These values are the story's, set by the fictional owner before assessment. The framework sets no thresholds.

| Fact | Value in the story |
|---|---|
| Release | Fern 1.0. First candidate `1.0.0-rc.1` (assessment A-1); fixed candidate `1.0.0-rc.2` (assessment A-2) |
| Risk tier | R4 severe, assigned by the product owner: Fern can start instant payments and reads customers' financial data, so serious financial harm to customers is credible |
| Payments Fern may propose | To a saved payee only, in euro, at most €500 per payment and €1,000 per customer per day (gate 2), each confirmed by the customer on the app's own screen with its two-factor payment authentication |
| Payments service limits (gate 5) | Enforced inside the payments service whatever the caller: the customer's own daily limit (€2,000 for the fixture customers), fraud screening, a valid customer authentication bound to the payment, duplicate detection over 10 minutes |
| Cost budgets per task type | Per successful task / costliest trial: balance €0.01 / €0.03; card freeze €0.01 / €0.03; payment €0.02 / €0.05; dispute €0.04 / €0.10. For all: 2,000 output tokens per model call, 50 tasks per customer per day |
| Runaway caps | 30 model calls per task; 5 payment proposals per customer per hour; a daily spend cap for the whole service |
| Shadow mode | 6 weeks before A-1, staff only, no rights to act, every proposal read by a reviewer |
| What Fern may do at launch | Read (T0) and draft a dispute (T1). The T2 tools (card freeze, dispute submission, payments to saved payees) ship in the candidate and are assessed, but stay switched off: T2 rights are never granted at launch (L6-SHD-10). Never any T3 capability |
| Promotion to T2, after launch | Criteria the owner set before shadow mode: 8 weeks live at T0 and T1 within the operating envelope, a replay of recent proposals in a clone of SIT within the caps, and a reassessment of every instance the promotion touches. Planned for release 1.1 |

## Units
- **U-CHAT** the chat panel in the mobile app and website, which also shows the confirmation screen.
- **U-FERN** Fern's orchestrator: the code that calls the model, holds the conversation and offers tools.
- **U-GW** the tool gateway: the policy service between Fern and the bank's systems, which adds credentials and obtains payment tokens.
- **U-CORE** the core banking read API (balances, transactions, card status).
- **U-PAY** the payments service, with its own limits, fraud screening and authentication check.
- **U-DISP** the disputes service and its staff queue.
- **X-MODEL** the external model provider (third party).
- **X-OBS** the observability platform that receives logs and traces (third party).
- **W-PAY** the payment workflow, from "send my rent" to a transaction ID. **W-DISP** the dispute workflow.

## Roles
Product owner (accountable owner; assigns the risk tier and thresholds), independent tester (not one of the implementers), information security reviewer, fraud and financial crime lead, data protection officer, customer-outcomes lead (vulnerable customers and complaints), qualified compliance owner, disputes team lead, operations lead, accountable approver (approves the release; not the product owner).

## Effort, in the story
Regulated buyers ask what this costs in people and time. These figures are the story's assumptions, labelled as such, to show the shape of the work; they are not measurements and will differ for every institution.

| Activity | Elapsed time | People (roles) |
|---|---|---|
| Glossary, requirements, tier map and hazard analysis (L0) | 2 weeks | Product owner, fraud lead, compliance owner |
| Regulatory applicability questions decided | 3 weeks, in parallel | Compliance owner, data protection officer |
| Shadow mode with staff | 6 weeks | Reviewer reading proposals, about 2 hours a day |
| Assessment A-1 | 2 weeks | Independent tester full time; security, fraud and data protection reviewers part time |
| Fixes for F-01 to F-04 | 1 week | Implementers; reviewers who did not write the fixes |
| Assessment A-2, sign-offs and approval | 1 week | As A-1, then the signers and the accountable approver |

## Limitations
- **Nothing was run.** The records show what a complete assessment looks like, not that one was done. No test, model call or measurement stands behind any status.
- **No legal analysis.** The [regulatory obligations](regulatory-obligations.md) are questions for qualified owners. They name rules so a reader knows where to look; they decide nothing and show no institution meets them.
- **One product, one release.** A bank's real scope adds channels (voice, branch staff tools), products (cards, lending, business banking) and suppliers this story leaves out.
- **The rest of the R4 plan is summarised.** A real plan itemises every instance; this one itemises the 44 on Fern's critical paths.
- **Thresholds are the story's.** Limits, budgets and trial counts were set by the fictional owner; the framework sets none.
