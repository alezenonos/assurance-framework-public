# What is shown, and what is only planned

**In short:** each thing this repository or [our website](https://codeassurance.dev) says the framework does is listed here. For each one, the table says whether you can check it yourself, whether it is only written down, whether it is planned, or whether we do not offer it, and it links to the evidence. Nothing here has been independently reviewed yet.

This page describes the release you are reading. The catalogue's version is in [`catalogue/controls.json`](catalogue/controls.json) (`catalogue_version`), and changes between releases are in the [changelog](CHANGELOG.md). The framework is a draft (0.x): a minor version may change controls and pass conditions, and control IDs are never reused.

## How to read the status

| Status | Meaning |
|---|---|
| **Checkable** | It runs here. The command in the Evidence column recomputes it on your machine, and this repository's CI runs it on every change. |
| **Written** | A document defines it. You can read and use it, but no one outside the makers has reviewed it, and nothing here proves it works on a real product. |
| **Offered, not shown here** | We deliver it, but its evidence belongs to the people we deliver it for and is not published. Ask for a pilot to see it. |
| **Planned** | Not built yet. Listed in the [roadmap](ROADMAP.md), with no date. |
| **Not offered** | Outside the framework's scope, and never claimed. |

## The method

| Claim | Status | Evidence |
|---|---|---|
| Seven layers, from "what does correct mean?" to "does it hold up in production?" | Written | [Seven-layer framework](framework/README.md) |
| A release decision that shows its evidence and the risk that remains | Written | [Decision policy](methodology/decision-policy.md) · [Assurance case](ASSURANCE-CASE.md) |
| A blocker cannot be averaged away, and missing evidence is never a pass | Written | [Principles](PRINCIPLES.md) · [Decision policy](methodology/decision-policy.md) |
| How much evidence each risk tier needs | Written | [Baselines by risk tier](methodology/baselines.md) · [Evidence sufficiency](methodology/evidence-sufficiency.md) |
| Testing AI agents: action tiers, runtime gates, go-live evidence and containment | Written | [Agent controls](controls/agent-controls.md) · [Agent QA Protocol](methodology/agent-qa.md) |
| Profiles for regulated sectors, AI-written code and products someone else built | Written | [Profiles](profiles/README.md) · [Regulated profiles](profiles/regulated/README.md) |
| Worked examples, end to end | Written, illustrative | [Smart-home oven](examples/smart-home-oven/README.md) · [Banking assistant](examples/banking-assistant/README.md) |

## The controls

| Claim | Status | Evidence |
|---|---|---|
| A catalogue of controls, each with a testable pass condition | Written | [Control catalogue](controls/README.md) |
| The catalogue as versioned, machine-readable data, valid against a published schema | Checkable: `python scripts/export_catalogue.py --check` | [catalogue/controls.json](catalogue/controls.json) · [JSON Schema](schemas/catalogue.schema.json) |
| Every control ID cited anywhere exists, each control has a baseline row per tier, and every link between documents resolves | Checkable: `python scripts/check_docs.py` | [scripts/check_docs.py](scripts/check_docs.py) |
| Mappings to OWASP, NIST, ISO/IEC, CSA, the EU AI Act and other sources | Written, as mappings. They are not conformance | [Frameworks we mapped](standards/coverage.md) · [Controls by layer](controls/by-layer.md) · [Crosswalks](catalogue/crosswalks/README.md) |

## The benchmark

| Claim | Status | Evidence |
|---|---|---|
| A scored benchmark of what the static checks catch and what they flag wrongly, with its corpus, labels and scorer | Checkable: `cd benchmarks/static-checks && python score.py check` | [Method and limits](benchmarks/static-checks/README.md) · [Results](benchmarks/static-checks/results/RESULTS.md) |
| Its numbers come from an independent corpus | Not yet: the makers wrote the corpus. A blind holdout is planned | [Limits](benchmarks/static-checks/README.md#limits) |
| The checker that produced the benchmark's findings is public | No: its saved findings, tool versions and the scorer are public, so the score can be recomputed, but the checker is in early access | [Benchmark README](benchmarks/static-checks/README.md) |

## Tooling and services

| Claim | Status | Evidence |
|---|---|---|
| Assessments delivered by us, scoped to your risk | Offered, not shown here | [Request an assessment](https://codeassurance.dev/#contact) |
| A platform that runs the method in your pipeline: a release gate that cannot pass invalid, unknown or expired critical evidence, adapters for the test tools you already use, and re-assessment when anything changes | Early access, not published here. The gate output on the website is illustrative | [Join early access](https://codeassurance.dev/#platform) · [Roadmap](ROADMAP.md) |
| A harness interface for running assessments | Written: an interface, with no runner published here | [Harness scaffold](harness/README.md) |
| A private way to report a security problem | Written | [SECURITY.md](SECURITY.md) |

## Planned

| Claim | Status | Evidence |
|---|---|---|
| Independent review of the method and the decision policy | Planned | [Roadmap](ROADMAP.md#next-documentation-work) |
| A content-safety profile: what an AI's output says | Planned | [Roadmap](ROADMAP.md#next-documentation-work) |
| A benchmark on real open-source projects, with findings triaged by a person | Planned | [Benchmark limits](benchmarks/static-checks/README.md#limits) |

## Not offered

| Claim | Status | Evidence |
|---|---|---|
| Certification, or conformance with any standard or regulation | Not offered | [What this framework is not](README.md#what-this-framework-is-not) |
| Benchmarks, leaderboards or capability scores for AI agents or models | Not offered | [What this framework is not](README.md#what-this-framework-is-not) |
| Making the release decision for you | Not offered: the accountable owner decides | [Decision policy](methodology/decision-policy.md) |

## Adopting it

You can adopt the documents freely under their [licences](README.md#licence-and-security). Adopting them is not the same as achieving assurance: the evidence still has to be produced and judged. [Adoption](methodology/adoption.md) shows how to start. A claim moves up this page only when its evidence is published, and the change is recorded in the [changelog](CHANGELOG.md).
