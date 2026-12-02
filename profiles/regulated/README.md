# Regulated product assurance (EU-first, jurisdiction-adaptable)
Draft, 30 November 2026. This is an engineering assurance overlay, NOT a certification, legal opinion, or substitute for regulated quality management, supervisory approval, clinical evaluation or notified-body assessment. Banking and healthcare share the core controls but need different harm models, independent review and mandatory evidence. Other jurisdictions require a separate obligations register.

## Applicability gate before implementation
1. Identify legal entity, jurisdiction, intended use, affected people, product classification and provider/deployer/manufacturer roles. Identify data, decision and action rights, third parties and outsourcing.
2. Qualified legal and compliance, privacy, security, risk and domain owners determine binding law, supervisory guidance, standards, contracts, effective dates, exemptions, local transposition and required approval. Record citation, exact version, date, scope, rationale and owner; periodically refresh. Do not equate any AI use with high-risk classification.
3. Translate each applicable obligation into requirements, controls, independent evidence, approval and monitoring. Keep obligation-specific requirements separate from voluntary practices. Record applicability as UNRESOLVED until qualified owners decide; UNRESOLVED applicability blocks release of the affected critical claim.
4. Maintain traceability obligation -> risk/hazard -> requirement -> control -> test/oracle -> versioned evidence -> independent decision -> post-release surveillance. Any material change triggers reclassification/impact assessment and required review.
5. Apply segregated duties, independent validation, accountable risk acceptance, protected immutable evidence, access/retention policy, auditability, escalation and incident reporting. A failed legal obligation is not waivable by a product owner.

## Baseline changes
In a regulated profile, L0-REG-07 is REQUIRED at every risk tier. The controls named for an obligation that applies become REQUIRED for that product, whatever the [baseline](../../methodology/baselines.md) says for its tier; a profile may tighten the baseline in this way, never loosen it.

## Cross-sector EU instruments to check
- [Cyber Resilience Act, Regulation (EU) 2024/2847](https://eur-lex.europa.eu/eli/reg/2024/2847/oj): security requirements for products with digital elements placed on the EU market, including software: secure design, vulnerability handling, security updates, a software bill of materials, and reporting of actively exploited vulnerabilities and of severe incidents affecting the product's security. Reporting obligations have applied since 11 September 2026, including to products already on the market; most others apply from 11 December 2027. Controls: L0-REG-07 (applicability, class, role), L1-SEC-03 (bill of materials and dependencies), L6-DRIFT-02 and L6-ISS-03 (vulnerability handling and updates), L6-RISK-04 (reporting ownership). Products regulated as medical devices under MDR or IVDR are outside its scope. Determine applicability, the product's class and the manufacturer's role with qualified owners.
- [European Accessibility Act, Directive (EU) 2019/882](https://eur-lex.europa.eu/eli/dir/2019/882/oj): accessibility requirements for listed products and services, applying since 28 June 2025. Determine applicability with qualified owners. EN 301 549 is the usual technical reference; qualified owners confirm whether an edition gives a presumption of conformity under the Act and check the national transposing law. Controls: L0-REG-07, L3-UX-04, L3-JRN-01.

## Profiles
- [Banking and financial services](banking.md)
- [Healthcare and clinical software](healthcare.md)
- [Obligations register template](../../templates/regulatory-obligation.md)

## Risk scaling
Use product-specific severity, likelihood/exposure, detectability, reversibility, affected population and uncertainty. Distinguish an internal FAQ from a credit decision or payment; a staff scheduling tool from treatment recommendations. Safety/security and applicable privacy obligations persist even on low-risk products. For material regulated decisions require appropriate independent domain expertise, human oversight where required, controlled change, evidence retention and monitoring. High-risk classification under law is a legal determination, not our risk tier. No universal thresholds or retention periods.
Apply [regulated controls](../../controls/regulated-controls.md) and the [decision policy](../../methodology/decision-policy.md); legal classification remains separate from internal risk tier.
