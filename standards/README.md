# Standards and practice alignment

**In short:** which established standards and practices inform each layer, and how.

> [!NOTE]
> A reference map, not a clause-level compliance audit.

Abbreviations are in the [glossary](../GLOSSARY.md). Verify editions, applicability and licensing before adopting formal requirements. Do not reproduce proprietary standards. Internal targets are proposed, not mandated by the cited standards.

| Layer | References | Use |
|---|---|---|
| L0 | [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html), [ASD-STE100](https://www.asd-ste100.org/about_STE.html), EARS (Easy Approach to Requirements Syntax), DDD (domain-driven design), [OMG SBVR](https://www.omg.org/spec/SBVR/) (Semantics of Business Vocabulary and Business Rules), [OMG DMN](https://www.omg.org/spec/DMN/) (Decision Model and Notation), BDD (behaviour-driven development) | Requirements, controlled language, semantic and decision consistency |
| L1 | [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html), [NIST SSDF](https://csrc.nist.gov/Projects/ssdf), [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) | Quality model and secure development |
| L2 | ISO/IEC/IEEE 29119 family; contract, property-based and mutation testing | Structured verification and test effectiveness |
| L3 | ISO 9241-210, [WCAG 2.2](https://www.w3.org/TR/WCAG22/) | Human-centred validation, accessibility |
| L4 | [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework), ISO/IEC 23894, ISO/IEC TS 42119-2 | Data and AI risk; domain profiles add field standards |
| L5 | [Google SRE](https://sre.google/books/), OWASP ASVS, ISO/IEC 27001, ISO 22301 | Reliability, security, continuity |
| L6 | ISO/IEC 42001, ISO 9001, NIST AI RMF, [DORA (DevOps Research and Assessment)](https://dora.dev/) | Management systems, risk, delivery and continuous improvement |
| Agents (L0–L6) | The OWASP agentic sources in [agent security references](#agent-security-references) | Pass conditions of the [agent controls](../controls/agent-controls.md) and their [OWASP coverage appendix](../controls/agent-controls-owasp.md) |
| Regulated (L0, L3, L6) | EU instruments listed in the [regulated profiles](../profiles/regulated/README.md): Cyber Resilience Act, European Accessibility Act, DORA (Digital Operational Resilience Act), GDPR, AI Act, MDR and IVDR | Applicability is decided by qualified owners under L0-REG-07; listing an instrument is not a compliance claim |

The controlled-language guidance is inspired by ASD-STE100; it is not an ASD-STE100 implementation or a conformance checker. ISO/IEC/IEEE 29148 addresses requirements processes; controlled language does not replace business decisions or domain definitions. Use external standards and qualified reviewers where required. No claim that references imply regulatory compliance.

## Crosswalks
[Standards crosswalks](../catalogue/crosswalks/README.md) map the controls item by item, or chapter by chapter, to OWASP ASVS 5.0, NIST SSDF 1.1, OWASP SAMM 2, OWASP AISVS 1.01, the Cyber Resilience Act's Annex I, the OWASP Top 10 for LLM and for Agentic Applications, ISO/IEC 25010:2023 quality characteristics, the pillars of the AWS, Azure and Google Cloud well-architected frameworks and their AI guidance, the domains of the Cloud Security Alliance's Cloud Controls Matrix and AI Controls Matrix, the layers of its MAESTRO agentic threat model, the 18 CIS Critical Security Controls, the 38 Annex A reference controls of ISO/IEC 42001, the guidelines of WCAG 2.2, the clauses of EN 301 549, the harmonised standard of the European Accessibility Act, the product-level articles of the EU AI Act, and the principal requirements of PCI DSS 4.0.1. Tools read them from `catalogue/controls.json` to report coverage by standard. Each file lists uncovered items as known gaps. [Frameworks we mapped](coverage.md) presents them for reading: what each framework is in plain words, how many of its items have controls, which layers those controls come from, and every gap. The mappings are ours and are not a compliance claim.

## Agent security references
The [agent controls](../controls/agent-controls.md) are mapped to these pinned OWASP sources; the [OWASP coverage appendix](../controls/agent-controls-owasp.md) gives the mapping item by item. The six OWASP documents are licensed CC BY-SA 4.0; the ACS repository licenses its prose documentation CC BY-SA 4.0 and its code and machine-readable schemas under the Apache License 2.0. The mapping is ours and is not endorsed by OWASP; it is not a compliance or conformance claim.
- [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/top-10-for-agentic-applications-2026/), version 12.6 (PDF dated 10 December 2025).
- OWASP Agentic AI – Threats and Mitigations, version 1.1 (December 2025).
- [OWASP Securing Agentic Applications V2, A Builder & Defender's Guide](https://genai.owasp.org/resource/securing-agentic-applications-v2/), version 2.0 (October 2026).
- [OWASP A Practical Guide for Secure MCP Server Development](https://genai.owasp.org/resource/a-practical-guide-for-secure-mcp-server-development/), version 1.0 (February 2026).
- OWASP AIUC-1 Crosswalk to the Top 10 for Agentic Applications, version 1.0 (May 2026), listed on the [Agentic Security Initiative page](https://genai.owasp.org/initiatives/agentic-security-initiative/).
- [OWASP Agent Control Standard (ACS)](https://github.com/GenAI-Security-Project/agent-control-standard/tree/e2c7819), release 0.1.5 at commit e2c7819 (specification v0.1.0); documentation CC BY-SA 4.0, code and schemas Apache License 2.0. Each deployment declares its own ACS status; the framework references ACS mechanisms only.
- [OWASP State of Agentic AI Security and Governance](https://genai.owasp.org/resource/state-of-agentic-ai-security-and-governance/), version 2.01 (June 2026).

## Assurance architecture references
See [related work](../RELATED-WORK.md) for ISO/IEC/IEEE 15026-2, SACM, OSCAL, NASA IV&V, MITRE, AMLAS, TMMi and compositional assurance. Evaluate mappings before implementing schemas; no formal conformance claimed.
