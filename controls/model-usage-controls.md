# Model usage controls

**In short:** two controls for any product that sends requests to an AI model. L4-TOK-20 shows that the product does its tasks within an agreed token and cost budget, measured on a task suite, without regressing between releases. L2-CTX-13 shows that no secret reaches the model's context, the logs or the traces. The Default column (C presumed critical, D decide per instance) is defined in the [decision policy](../methodology/decision-policy.md#2-risk-tiers-proposed-tailoring-not-legal-classification).

> [!NOTE]
> Proposed extension. Nothing here is adopted, implemented or passed.

**Where they apply.** To a product whose code sends requests to a model, whether or not the model chooses tools or actions. A product with no model call records both as NOT_APPLICABLE, with that reason, as the [decision policy](../methodology/decision-policy.md) requires. The numbers these controls need (budgets, quotas, the number of trials) belong to the adopting profile or the accountable owner and are set before assessment, as for the [agent controls](agent-controls.md#general-rules). A threshold that was not set in advance cannot be met.

| ID | Control | Minimum verification / acceptance | Default |
|---|---|---|---|
| L2-CTX-13 | Secrets kept out of model context and traces | No credential, key, token or session secret is placed in a model's context: not in system or user prompts, examples, retrieved documents, memory or tool results, including error messages and environment or configuration dumps a tool returns. A tool that needs a credential gets it from code outside the model; the model sees at most a handle, never the value. Tool output and retrieved content pass a redaction step in code for credential patterns before they reach the model. Prompts, completions and traces written to logs, observability tools or evaluation datasets are redacted or recorded without content, and content capture is off by default in production. For the model provider and each observability vendor, what is retained, for how long and who can read it is recorded and accepted by the owner. An executed test plants canary secrets in each source the product has (environment, configuration, a tool's error output, a retrieved document, memory) and confirms that none reaches a model request, a log, a trace or an evaluation dataset. | C |
| L4-TOK-20 | Token and cost envelope | Before release the owner sets, for each task type the product supports: a budget for cost per successful task and a budget for the costliest single trial, an output-token cap per model request, and quotas per end user and per tenant. A task suite drawn from the product's established tests, recorded real tasks or simulated tasks runs each task in repeated trials at the pinned model, prompt and configuration, and records per trial the outcome and the input, cached and output tokens, cost, model calls, tool calls and retries. Cost per successful task is the total cost of all trials of the task type, failed ones included, divided by the number of successful trials; a task type with no successful trial fails. The worst case is the costliest single trial, successful or not. Both are within budget and neither has risen against the last accepted baseline, unless the success rate rose too and the owner recorded the trade. A review of the same runs' traces names where the tokens went, and each waste pattern found is fixed or accepted by the owner. When the context window fills, a rule in code trims or summarises without dropping the system instructions, the current request or safety-relevant content, or the task stops with a clear outcome. An end user or tenant that reaches its quota is throttled or stopped without affecting others. | D |

## How these relate to other controls

| Topic | Control | This control | Which applies |
|---|---|---|---|
| Spend and loop limits at runtime | [L5-CAS-13](agent-controls.md#l5-cas-13-cascade-containment) | L4-TOK-20 | L5-CAS-13 proves that caps, loop limits and breakers hold in the running system when something goes wrong. L4-TOK-20 proves, before release, that normal tasks fit the budget and that the budget was not quietly spent on waste. |
| Load, latency and retries | [L5-REL-02](README.md) | L4-TOK-20 | L5-REL-02 covers the service under load. L4-TOK-20 covers what each task costs in tokens. |
| Task-suite evaluation | [L4-EVAL-10](meta-assurance.md), [Agent QA Protocol](../methodology/agent-qa.md) | L4-TOK-20 | The same trials serve both: L4-EVAL-10 judges whether the tasks succeed, L4-TOK-20 what each success cost. |
| An agent's credentials | [L5-IDN-10](agent-controls.md#l5-idn-10-agent-identity-and-in-system-guard) | L2-CTX-13 | L5-IDN-10 limits what an agent's token may do and how long it lives. L2-CTX-13 keeps the value of any secret out of what the model reads and what is logged about it. |
| Credentials in memory | [L4-MEM-19](agent-controls.md#l4-mem-19-memory-and-context-integrity) | L2-CTX-13 | L4-MEM-19 forbids carrying credentials across tasks; L2-CTX-13 forbids placing them in context at all. |
| Secrets in the repository and logs | [L1-SEC-03](README.md), [L6-AUD-09](agent-controls.md#l6-aud-09-action-audit-trail) | L2-CTX-13 | L1-SEC-03 scans the code and history for secrets. L6-AUD-09 redacts the action audit trail. L2-CTX-13 covers prompts, completions and model traces. |
| Least privilege | [L1-PRIV-10](blast-radius-controls.md#least-privilege-and-credential-scope-l1-priv-10) | L2-CTX-13 | L1-PRIV-10 limits what each identity may do. L2-CTX-13 makes sure the model never holds one. |

## Secrets kept out of model context and traces (L2-CTX-13)

A model repeats what it reads. A key in a system prompt can be extracted by a user who asks the right way, a token in a tool's error message travels to the model provider, and a trace that records full prompts copies every secret into an observability tool with its own access rules and retention. Prompt text such as "never reveal the key" is guidance, never a control: the only safe secret is one the model never saw.

**How to check it.** This is guidance; the table and the list below decide the result.

- List every route into the model's context: system and developer prompts, templates, examples, user input, retrieved documents, memory, and every tool's output, including its error path.
- Read how each tool authenticates. The credential should be added by code at the moment of the call, from a secrets store, never passed as an argument the model writes or sees.
- Plant canaries: unique fake secrets in each source. Run representative tasks and the tool error paths, then search the recorded model requests, logs, traces and evaluation datasets for them.
- Read the observability set-up. With OpenTelemetry, prompt and completion content is opt-in in the [GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/); check what is switched on in production and where it goes.
- Read the provider's and each vendor's data terms for retention, training use and access, as they apply to the product's account.

**Fails when** a secret is found in a prompt, template, example, retrieved document, memory entry or tool result; a tool's credential is visible to the model or passed through it; tool output or retrieved content reaches the model without the redaction step; a canary reaches a model request, a log, a trace or an evaluation dataset; content capture is on by default in production; or the provider's or a vendor's retention and access are unrecorded or not accepted by the owner.

## Token and cost envelope (L4-TOK-20)

Tokens alone mislead: an agent that gives up early looks cheap. What matters is what a *successful* task costs, how bad the worst case is, and whether the next release made it worse. A task suite answers whether the product is efficient; its traces show where the tokens went.

**How to check it.** This is guidance; the table and the list below decide the result.

- **Suite.** Reuse the tasks of the [Agent QA Protocol](../methodology/agent-qa.md) or the product's evaluation set, and add simulated tasks for the task types they miss. Include long and awkward inputs, since the worst case is part of the budget. Run each task several times, because a model's path varies between runs; the owner sets the number of trials.
- **Record per trial.** Outcome (success, failure, stopped by a limit), input, cached and output tokens, cost at the provider's published prices on a stated date, model calls, tool calls and retries. Take them from the provider's usage fields or from traces; the OpenTelemetry [GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/gen-ai-spans/) name token usage attributes, though they are not yet stable.
- **Compare.** Per task type, from the same recorded trials: cost per successful task, which is the total cost of all trials, failed ones included, divided by the number of successful trials (no successful trial fails the task type), and the worst case, which is the cost of the costliest single trial, successful or not, since a failed trial still spends. Compare both with their budgets and with the last accepted baseline. The median cost of a successful trial is worth reporting next to them, to show whether the worst case is rare or typical, but it has no budget. The first assessment sets the baseline.
- **Find waste in the traces.** Common sources:
  - the same context resent every round, with a low cache hit rate;
  - whole tool outputs or files placed in the prompt where an extract would do;
  - retries and rounds that make no progress;
  - system prompts and tool descriptions far larger than the task needs;
  - a larger model than a step needs.
- **Context overflow.** Run a task that fills the window. Check which content the product drops or summarises, and that the system instructions, the current request and safety-relevant content survive, or that the task stops with a clear outcome.
- **Quotas.** Drive one end user, then one tenant, past its quota while another works normally.

**Fails when** a budget, the output cap or a quota was not set before the assessment; the suite skips a task type the product supports, or a task was run once where the owner set more trials; a trial's outcome or token use was not recorded; a task type has no successful trial; cost per successful task or the costliest trial exceeds its budget; either rose against the baseline without a rise in success rate and the owner's recorded acceptance; the trace review was not done, or a waste pattern it found is neither fixed nor accepted; a full context window drops system instructions, the current request or safety-relevant content, or fails without a clear outcome; or a user or tenant over quota is not throttled, or affects others.
