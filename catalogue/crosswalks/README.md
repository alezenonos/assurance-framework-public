# Standards crosswalks

**In short:** one file per external standard, listing its items and the framework controls that produce evidence for each. `scripts/export_catalogue.py` adds each control's items to its `mappings` in `catalogue/controls.json` and writes the crosswalks to `catalogue/standards.json` ([schema](../../schemas/standards.schema.json)), so tools can report coverage by standard. For people, `scripts/render_maps.py` turns the same data into [frameworks we mapped](../../standards/coverage.md) and [controls by layer](../../controls/by-layer.md); the plain words for each framework are in [standards/plain-words.yaml](../../standards/plain-words.yaml), and every new crosswalk needs an entry there, with each of its items in plain words. The same script writes the website page [frameworks-map.html](../../site/frameworks-map.html).

> [!NOTE]
> The mappings are ours and are not endorsed by the standards' authors. A mapped control produces evidence relevant to an item; it does not mean the item is met, and no file here is a compliance or conformance claim. An item with no controls is a known gap, listed on purpose.

Fields of each file:

| Field | Meaning |
|---|---|
| `id` | Stable key, also the taxonomy name in each control's `mappings` |
| `title`, `edition`, `status`, `url`, `licence`, `grade` | The source as pinned: `status` is `final` or `draft`; `grade` as in the [standards watchlist](../../standards/watchlist.yaml) |
| `granularity` | What one item is: a chapter, practice, requirement, risk, characteristic or pillar |
| `groups` | Optional headings that items belong to, such as SAMM's business functions or the CRA's Annex I parts |
| `items` | Each item's `id`, a short `title`, optional `group`, the `controls` mapped to it and an optional `note` |

Mappings stated in the control documents themselves, such as the agent controls' OWASP risk tags, are merged in, so a crosswalk lists every item even where its controls come from elsewhere. The export fails when a file does not match the schema's `standard` definition (quote numeric IDs and editions: YAML reads `1.10` as a number), names an unknown control, repeats an item, group or control, or when a control document tags an item its crosswalk does not list.

## Cloud well-architected frameworks

The [AWS](aws-well-architected.yaml), [Azure](azure-well-architected.yaml) and [Google Cloud](google-cloud-well-architected.yaml) well-architected frameworks are design guidance, not testable standards, so they are mapped at pillar level only: operational excellence, security, reliability, performance, cost and (AWS and Google Cloud) sustainability. Each file also maps the provider's AI guidance by the same pillars: the AWS Machine Learning and Generative AI lenses, Azure's guidance for AI workloads and Google Cloud's AI and ML perspective. Use them to cite framework evidence in a well-architected review you already run. A mapped control is evidence a reviewer can use for the pillar; it does not answer the provider's review questions, and it is no rating or score in the provider's tools. The AI cost pillars map to L4-TOK-20 Token and cost envelope, which budgets model usage per task. Otherwise cost and sustainability are known gaps: the framework does not measure cloud spend or energy use.

## Cloud Security Alliance

The [Cloud Controls Matrix](csa-ccm-4.1.yaml) (CCM 4.1) and the [AI Controls Matrix](csa-aicm-1.1.yaml) (AICM 1.1) are mapped at domain level, and the [MAESTRO](csa-maestro-2025.yaml) agentic threat modelling framework at layer level. CSA's terms allow non-commercial use of the matrices and forbid redistributing them, so the files hold only domain codes and names: read the matrices from CSA for the controls. AICM keeps the CCM domains, adds AI controls inside them and adds Model Security. CCM is written for cloud providers and their customers, so facilities, staff, staff devices, key management and portability are known gaps. MAESTRO is a method for finding threats, not a list of requirements: a mapped control is evidence that threats found at a layer are tested, never that the analysis was done. Cite AICM control IDs with their version, because CSA renumbered some of them between 1.0.3 and 1.1.

## CIS Critical Security Controls

The [CIS Controls](cis-controls-8.1.yaml) v8.1 are mapped at control level, not Safeguard level. They are licensed CC BY-NC-ND 4.0, so the file holds only the 18 control numbers and names: read the Safeguards from CIS. The CIS Controls cover a whole enterprise, so devices, networks, e-mail and browsers, malware defences and staff training are known gaps. Application Software Security is the control closest to the framework's purpose. CIS Benchmarks, which harden specific products, are not mapped.

## ISO/IEC 42001

The [ISO/IEC 42001](iso-iec-42001-2023.yaml) AI management system standard is mapped to its 38 Annex A reference controls. ISO text is copyrighted, so the file holds only control numbers and short titles: read the controls and the Annex B guidance from the standard. Most of 42001 is about the organisation's management system (AI policy, roles, competence, reporting channels, societal impact), which is outside what the framework assesses, so those controls are known gaps. The mapped controls give product-level evidence an organisation can cite in its Statement of Applicability; a mapping is not certification and does not mean the Annex A control is implemented.

## Accessibility

[WCAG 2.2](wcag-2.2.yaml) is mapped at guideline level and [EN 301 549](etsi-en-301-549-3.2.1.yaml) V3.2.1, the harmonised standard of the European Accessibility Act, at clause level. Both map mainly to L3-ACC-08 Accessibility conformance, which checks every Level A and AA success criterion on every screen of the critical journeys, and never passes on automated scanning alone. EN 301 549 V3.2.1 restates the WCAG 2.1 success criteria for web and software, and a WCAG 2.2 pass covers those shared criteria only (4.1.1 Parsing is obsolete in 2.2); its further software requirements are tested where L3-ACC-08 names them and listed as gaps otherwise. V4.1.1 moves to WCAG 2.2 and replaces this file once the EU cites it in the Official Journal. Voice, video player, hardware, generated documents, support services and relay services are known gaps. ETSI text is copyrighted, so the file holds clause numbers and names only.

## EU AI Act

The [AI Act](eu-ai-act-2024-1689.yaml) is mapped at article level, and Article 50's transparency duties paragraph by paragraph, for the obligations a product's code or behaviour can evidence. Article 50 maps to L3-AID-09 AI disclosure and content marking. Which articles apply depends on the product's role (provider or deployer) and classification, recorded under L0-REG-07; a mapping says a control produces relevant evidence, not that the article applies or is met. AI literacy, general-purpose model obligations and notifying authorities are known gaps.

## PCI DSS

[PCI DSS](pci-dss-4.0.1.yaml) 4.0.1 is mapped at the level of its twelve principal requirements, plus requirements 6.4.3 and 11.6.1, which L3-CSP-14 Script integrity on payment pages tests directly. The PCI Security Standards Council's licence restricts reproducing the standard, so the file holds requirement numbers and our own short titles only. Network controls, malware protection, physical access and the security programme are known gaps. Which requirements an entity must meet depends on its validation route, such as the self-assessment questionnaire it uses, recorded under L0-REG-07.

Item titles are short names for finding the item in the source. Read the source for the requirement itself. Change a mapping through the [control lifecycle](../../methodology/control-lifecycle.md): a mapping change is a catalogue change and goes in the changelog.
