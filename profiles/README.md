# Project profiles

**In short:** a profile tailors the universal controls to one product or domain, without changing the core.

A profile maps framework controls to the product's actual scope, domain vocabulary, decision tables, risks, owners, thresholds, oracles, supported environments, budgets and triggers. Keep profile-specific policies separate from the universal core; version the mapping and justify non-applicability. Terms are in the [glossary](../GLOSSARY.md).

| Profile or file | What it is | Status |
|---|---|---|
| [Agentic tool-using systems](agentic-systems.md) | Applies the [agent controls](../controls/agent-controls.md) | Candidate, not yet adopted or executed |
| [AI-written code](ai-written-code.md) | A release gate at least as strict as Sonar's gate for AI code, checks for AI-built web apps, and stricter low tiers; [control pack](ai-written-code.pack.yaml) | Candidate, not yet adopted or executed |
| [Black-box assessment](black-box.md) | Assessing a product someone else built from what is given (code, the running product, shipped artifacts), never from suppliers' documents; blind spots named and owned; [control pack](black-box.pack.yaml) | Candidate, not yet adopted or executed |
| [CRA readiness](cra.pack.yaml) | The main EU Cyber Resilience Act obligations the framework's controls do not test directly, as a control pack mapped to the [Annex I crosswalk](../catalogue/crosswalks/eu-cra-annex-i.yaml); a readiness aid, not a conformity assessment | Candidate, not yet adopted or executed |
| [Regulated environments](regulated/README.md) | EU-first banking and healthcare profiles, obligations and independent approval | Draft |
| [Illustrative system manifest](system-manifest.example.yaml) | The smart-home oven as a graph of units | Illustrative, not schema-validated |
| [Illustrative agent evaluation task](agent-eval-task.example.yaml) | One oven task with trials and oracles | Illustrative, not schema-validated |
| [Illustrative YAML policy configuration](policy-configuration.example.yaml) | Policy ownership, enforcement and oracle mapping | Non-executable metadata scaffold |
