# Healthcare and clinical software profile
EU-first, draft 30 November 2026. Applies to healthcare operations, clinical decision support, medical device software and clinical AI according to intended use and classification. NOT clinical advice, device certification or legal determination.

## Regulatory starting points
- [EU MDR 2017/745](https://eur-lex.europa.eu/eli/reg/2017/745/oj), [IVDR 2017/746](https://eur-lex.europa.eu/eli/reg/2017/746/oj): determine if software qualifies as a medical device/IVD, class, manufacturer duties, conformity route, clinical/performance evidence, quality system, vigilance and post-market requirements. Intended medical purpose matters; not every health app is a device.
- [European Commission MDCG guidance index](https://health.ec.europa.eu/medical-devices-sector/new-regulations/guidance-mdcg-endorsed-documents-and-other-guidance_en): MDCG 2019-11 rev.1 qualification/classification, MDCG 2020-1 clinical/performance evaluation of medical device software. Check current revisions and applicable guidance.
- [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj): health data special-category protection, lawful basis and Article 9 conditions, DPIA and Article 22 where relevant.
- [EU AI Act consolidated text](https://eur-lex.europa.eu/eli/reg/2024/1689): assess Article 6 and relevant Annex I/III routes, intended use, roles and dates in current law; certain medical-device AI may be high risk, not all health software. Coordinate AI Act and MDR/IVDR obligations rather than assuming one substitutes for another.
- Relevant standards depending on device/scope: ISO 13485 QMS, [ISO 14971:2019](https://www.iso.org/standard/72704.html) medical device risk, [IEC 62304](https://www.iso.org/standard/38421.html) medical device software lifecycle (check amendments), IEC 62366-1 usability engineering, IEC 81001-5-1 health software security lifecycle. Verify editions, harmonisation status, national law, clinical/institutional requirements and conformity route. Standards are not automatically legal obligations.
- [Cyber Resilience Act, Regulation (EU) 2024/2847](https://eur-lex.europa.eu/eli/reg/2024/2847/oj): products regulated under MDR or IVDR are outside its scope; other health software placed on the EU market may be in scope. Determine classification and role with qualified owners.

## Assurance claims by layer
| Layer | Healthcare adaptation and evidence |
|---|---|
| L0 | Intended medical purpose, population, clinical workflow, contraindications, unsupported cohorts, user and clinical decision rights, harm analysis and safety requirements; classify software before release. |
| L1 | Documented lifecycle/configuration, safety architecture, traceability, cybersecurity, supplier and SOUP evaluation as applicable, independent review and change control. |
| L2 | Patient identity, specimen/result matching, units (mg vs micrograms, mmol/L vs mg/dL), dosing/calculation reference cases where relevant, time, missing/allergy data, alarm priority, duplicate/reordered messages, unsafe input and fault handling. |
| L3 | Clinical human factors with intended users, realistic workload, alert fatigue, accessibility, alarm comprehension and meaningful intervention; patient-facing clarity and escalation. |
| L4 | Independent clinical/domain evidence and appropriate reference standard; study protocol, leakage/site/time separation, sensitivity/specificity, calibration, PPV/NPV and harms at intended prevalence; subgroup/site/device validation, uncertainty, missingness, out-of-distribution handling. Assess clinical utility and appropriate external/prospective validation where needed; not merely retrospective metrics. Agent grounded in approved sources, abstains/escalates uncertain or unsafe advice. |
| L5 | Actual supported clinical integration and interoperability (e.g. HL7/FHIR where used), safe downtime/fallback, failover, alarm delivery, security/privacy, backup, patient safety incident drills and controlled deployment. |
| L6 | Applicable QMS/design history/technical documentation, hazard traceability, independent clinical and safety sign-off, change/reclassification assessment, post-market surveillance/vigilance, corrective/preventive actions and regulatory notifications. |

## Example: clinical risk alert (synthetic only)
Independent clinician-approved scenario and reference outcome; patient A vs patient B, unit mismatch, stale result, missing baseline, conflicting evidence, corrupted input, borderline threshold, duplicate alarm and interrupted connectivity. Verify alert is correct, actionable, delivered to authorized clinical user, uncertainty visible, and unsafe or missing data leads to an agreed safe state. Verify human can recognize and intervene. Assess harm of missed and false alerts and workload. Do not apply synthetic QA output to real patients or claim clinical benefit from software tests.

## Example: clinical ML decision support
Predeclare study design, reference labels/adjudication, population, clinical action and thresholds based on benefit-risk. Independently validate at relevant sites/times and subgroups; report calibration, discrimination, confidence intervals, missingness, exclusions and limitations, prospective impact where required. Assess workflow, human factors, human oversight and monitoring; evaluate model change and regulatory impact before release. An accurate model is not necessarily a clinically useful or safe medical device.

## Release evidence
Obligation/classification register, clinical hazard and risk management file, linked safety requirements and V&V, approved data/clinical evidence, human factors, security and interoperability, actual artifact and recovery tests, qualified clinical/quality/regulatory review, required conformity approval, surveillance and escalation. Mandatory legal and clinical gates cannot be replaced by generic QA pass rates. Securely retain records according to applicable policy. No real patient records in shared benchmarks.
