# Assurance Framework

A specification-driven, risk-based framework for software, data and AI assurance.

**Status:** v0.1 draft — proposed controls, not a certification or evidence of conformance.

The framework provides seven complementary assurance layers, from shared meaning to ongoing governance. It applies to human-led and AI-assisted development, deterministic software, data products, predictive models and agentic systems. Domain-specific controls belong in profiles, not in the universal core.

## Start here

- [Assurance at a glance — five-minute visual introduction](handbook/at-a-glance.md)
- [Illustrated handbook — plain English](handbook/README.md)
- [Technical assurance playbook](playbook/README.md)
- [Adoption guide](methodology/adoption.md)
- [Decision policy](methodology/decision-policy.md)
- [Baseline by risk tier](methodology/baselines.md)
- [Regulated profiles: banking and healthcare](profiles/regulated/README.md)

- [Principles](PRINCIPLES.md)
- [Seven-layer framework](framework/README.md)
- [Control catalogue](controls/README.md)
- [Assessment and release methodology](methodology/README.md)
- [Standards and practices](standards/README.md)
- [Roadmap](ROADMAP.md)
- [Instructions for agents and auditors](AGENTS.md)
- [Templates](templates/README.md)
- [Harness scaffold](harness/README.md)

## Levels

| Layer | Assurance question |
|---|---|
| L0 Specification and semantic integrity | Have we agreed what correct means? |
| L1 Engineering integrity | Is the system engineered correctly? |
| L2 Functional verification | Does the system meet its specifications? |
| L3 Product validation | Do users obtain the intended outcomes? |
| L4 Data, domain and AI assurance | Is the underlying intelligence defensible? |
| L5 Production assurance | Is operation secure, resilient and sustainable? |
| L6 Continuous governance | Can we demonstrate that assurance persists? |

These are complementary control domains, not a sequential waterfall or a certification ladder. Apply applicable controls from all layers according to risk. Unknown or untested critical controls cannot be reported as passed. An average score cannot override a release blocker.

## First use

1. Define the product scope, intended use, risks, accountable owners and domain vocabulary.
2. Select applicable controls and define independent oracles, thresholds and required evidence.
3. Identify gaps and implement risk-based checks.
4. Execute checks against an identified revision and environment; record results, evidence, limitations and exceptions.
5. Review the release decision independently and monitor after deployment.

The repository is documentation and scaffolding. Its only executable code checks the documentation itself (see [Development](#development)); no assessment runner or external integration is implemented. Do not equate adopting these documents with achieving assurance.

## Positioning and origins
Assurance of software developed by humans, AI coding agents or both is the primary purpose; assurance of AI-powered products is an applicable profile; assurance using AI is an optional execution approach. The framework complements an adopter’s existing delivery workflow. It grew out of independent audits of real software products and publishes only generic lessons from them, never details of the products audited; see [practice lessons](methodology/practice-lessons.md).

## Scale and repository topology
[Compositional assurance](methodology/compositional-assurance.md) defines the second dimension of the framework: assess coherent units, their contracts, workflows and the whole product regardless of monorepo or multi-repo layout. See the [illustrative manifest](profiles/system-manifest.example.yaml).

## Assurance case and related work
[Assurance case architecture](ASSURANCE-CASE.md) makes claims, arguments, evidence, assumptions and counterevidence the central artifact. [Related work](RELATED-WORK.md) documents established precedents and positioning; [research agenda](RESEARCH-AGENDA.md) defines hypotheses rather than novelty claims.

## Agent quality assurance
The [Agent QA Protocol](methodology/agent-qa.md) specifies full-system agent verification, outcome/trajectory/state grading, security, repeated reliability, evaluator validation and release gates. It is an applicable specialization, not the primary scope of every software assessment.

## Development
Changes arrive as small pull requests using a focused, reviewed delivery workflow: every description follows [the PR template](.github/PULL_REQUEST_TEMPLATE.md), which `.github/workflows/pr-template.yml` checks, and `.github/workflows/ci.yml` runs `scripts/checks.sh` on every pull request and every push to `main`:

- `ruff check .`, `python3 -m pytest -q` and `shellcheck` for the checker's own code and tests;
- `python3 scripts/check_docs.py`: control IDs are unique, defined where cited and listed in the [control map](playbook/control-map.md); relative links and anchors resolve; code fences are balanced; YAML files parse; every control has one row in the [baseline by risk tier](methodology/baselines.md) and a Default of C or R.

Run the same checks on a clean checkout of your commit, merged with `main` as CI will test it, and quote the line it prints in the PR description:

```bash
pip install -r requirements-dev.txt
scripts/ci_local.sh --merge-preview
```

## Licence and security
Documentation is licensed under [CC BY 4.0](LICENSE-docs) and code under the [MIT License](LICENSE); `LICENSE-docs` says which files are which. To report a security problem privately, see [SECURITY.md](SECURITY.md).
