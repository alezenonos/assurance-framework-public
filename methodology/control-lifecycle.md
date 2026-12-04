# Control lifecycle and research intake

How controls change as research and standards move, without breaking what adopters already rely on. Terms are in the [glossary](../GLOSSARY.md); the rules for adding a control are in [CONTRIBUTING](../CONTRIBUTING.md#adding-or-changing-a-control).

## Why it matters
A control is a promise: an independent assessor can check its pass condition and reach the same result. If the meaning of a pass condition changes silently, an old result, a baseline or a sign-off appears to prove something it never tested. Every change therefore has a version, a status and a recorded reason.

## The machine-readable catalogue
The Markdown documents are what a person edits. `scripts/export_catalogue.py` turns them into [`catalogue/controls.json`](../catalogue/controls.json), validated against [`schemas/catalogue.schema.json`](../schemas/catalogue.schema.json). Tools load the export instead of parsing tables. The documentation checks fail when the export is stale, so the two cannot drift.

What the tables do not carry lives in [`catalogue/lifecycle.yaml`](../catalogue/lifecycle.yaml): each control's version, status, dates, sources and extra mappings.

## Versions
**Catalogue version.** The export carries the framework's release version from the [changelog](../CHANGELOG.md), with `+unreleased` while changes are pending (entries under Unreleased, or fragments in `changelog.d/`). While the framework is 0.x, a minor release may change controls. From 1.0:

| Change | Release |
|---|---|
| A control is deprecated or retired, a pass condition is tightened so earlier evidence may no longer satisfy it, or a control becomes REQUIRED at a tier where it was OPTIONAL | MAJOR |
| A new control, a new OPTIONAL applicability, a new mapping or source | MINOR |
| Wording that does not change what passes | PATCH |

**Control version.** An integer, starting at 1. Raise it in `catalogue/lifecycle.yaml`, and set `changed_in`, whenever the meaning of the pass condition changes. Tools record results, baselines and sign-offs against `ID@version`; evidence or a sign-off for an earlier version does not satisfy a later one and is reported as needing review. A wording fix keeps the version.

**Release dates.** While a change is pending, write `introduced_in: unreleased` or `changed_in: unreleased`. The release that moves the changelog's Unreleased section under a version number replaces each of those with that version; the export refuses a released catalogue that still says `unreleased`, and any date that is not a release in the changelog.

## Status
| Status | Meaning | Planned by tools |
|---|---|---|
| proposed | Published for comment; not yet part of any baseline decision | Only when an adopter selects it |
| active | In force as the baseline says | Yes |
| deprecated | Being replaced; `superseded_by` names the replacement | Yes, with a warning, until it is retired |
| retired | Listed in the glossary's Retired IDs table; never reused | No |

A control stays deprecated for at least one minor release before it is retired, so adopters can move.

## Evidence grades
Each source a control cites has a grade. The grade limits what the source alone can justify.

| Grade | Examples | Alone it can justify |
|---|---|---|
| standard | A published edition of an OWASP, NIST, ISO or MITRE document; a regulation's official text | Any change, including a REQUIRED baseline |
| peer-reviewed | A paper in a reviewed venue | A new or tightened control; REQUIRED only with a second independent source |
| preprint | A preprint not yet reviewed | A proposed or OPTIONAL control, or a research question in the [research agenda](../RESEARCH-AGENDA.md) |
| practitioner | A vendor report, an incident write-up, a respected blog | A proposed control or a better example; never a REQUIRED baseline |

Cite a source by title and edition, and never copy its text. Mapping a control to an external item is our interpretation, not an endorsement or a conformance claim.

## From research to a released control
1. **Notice.** A new edition, paper or incident appears, often through the [watchlist](../standards/watchlist.yaml).
2. **Propose.** Write a [research change proposal](../templates/research-change-proposal.md): what is new, its grade, which controls it affects, the exact proposed change and its effect on existing results.
3. **Review.** A maintainer who did not write the proposal checks the source, the grade and the effect. Disagreement is recorded, not hidden.
4. **Decide and merge.** The pull request changes the Markdown and `catalogue/lifecycle.yaml`, adds a changelog fragment, and regenerates the export.
5. **Release.** The next tagged release carries the change in its catalogue version.

A person approves every step. Automation may notice and draft, never decide or merge.

## Horizon scan
A scheduled scan reads the [watchlist](../standards/watchlist.yaml) each month, compares each source with the edition we pinned, looks for relevant new research, and opens one draft pull request with research change proposals for review. It changes no control by itself, and an empty month produces no pull request.
