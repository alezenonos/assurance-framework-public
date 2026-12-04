# Candidate profile — AI-written code

Proposed, not adopted or executed. For repositories where much of the code was written by AI coding assistants or app builders (sometimes called vibe-coded), whether or not a person reviewed each change. The core controls still apply; this profile takes the best-known static gate for such code as its floor (and says where it is not yet met), adds the checks that scans of AI-built apps keep failing, and makes the controls those apps most often miss stricter at low risk tiers.

Machine-readable version: [ai-written-code.pack.yaml](ai-written-code.pack.yaml), a control pack in the reference tooling's format (not yet a schema in this repository). Loading the pack applies its overlays; `profile: ai-written-code/gate` also selects the profile's controls. The tooling refuses a pack that would lower a tier or unmark a critical control.

## Why a separate profile
AI assistants write plausible code fast, and the person accepting it often reads less of it. Three patterns follow and are documented: code that looks finished but has no tests behind it, repeated blocks instead of shared functions, and web apps shipped with defaults that leave them open. A scan of 100 apps built with AI app builders found issues in 65 and a critical one in 58; missing CSRF protection, unauthenticated endpoints and missing security headers were the most common ([VibeWrench, 2026](https://dev.to/vibewrench/i-scanned-100-vibe-coded-apps-for-security-i-found-318-vulnerabilities-4dp7), a vendor's own study). [VibeGuard](https://arxiv.org/html/2604.01052) blocks publishing when source maps carry the original source. These are inputs to the checklist below, not evidence of a rate.

## Static gate floor
SonarQube's built-in gate for projects marked as containing AI code, "Sonar way for AI Code", has seven conditions ([Sonar documentation, 2026.3](https://docs.sonarsource.com/sonarqube-server/2026.3/quality-standards-administration/ai-code-assurance/quality-gates-for-ai-code), read 4 December 2026). This profile treats each as a floor and states how the framework expresses it. Under the [decision policy](../methodology/decision-policy.md), only a critical instance blocks a release and a finding's severity does not decide blocking, so each condition is carried by a control this profile makes critical. "Automated" says whether the reference tooling checks it automatically today.

| Sonar condition | Here | Controls | Automated |
|---|---|---|---|
| No new issues (new code) | The pull-request baseline gate: no finding that is not in the accepted baseline | L6-GATE-01 | Yes: a baseline gate on each pull request |
| All new security hotspots reviewed | Every unconfirmed security finding is triaged (confirmed or dismissed with a reason) before release; unconfirmed findings keep the control PARTIAL | L1-SEC-03 | Partly: untriaged findings are counted; whether the triage was sound needs a person |
| New-code coverage at least 80% | Line and branch coverage of changed code at least 80% (Sonar's coverage counts both) | L2-COV-08 | Not yet: overall line coverage only, which is looser |
| Duplication in new code at most 3% | Duplicated lines in changed code at most 3%, recorded as an agreed duplication threshold | L1-FIT-09, L1-MNT-04 | Not yet: duplicated blocks are listed, not measured as a share |
| Security rating A (overall) | No confirmed security finding of any severity | L1-SEC-03 | Yes: a confirmed finding makes the control FAIL |
| All security hotspots reviewed (overall) | As above, for the whole repository, not only changed code | L1-SEC-03 | Yes: the scans cover the whole tree |
| Reliability rating C (overall) | No confirmed reliability defect that Sonar would rate high or blocker (critical or blocker in its standard mode) | The control each finding names | Partly: a confirmed finding makes its control FAIL, which blocks only if that control is critical; a defect under a control this profile leaves non-critical does not block, so this row is looser than Sonar |

Sonar advises adding an overall coverage condition because AI-written code may predate the new-code window; it gives no number. This profile requires one: the project records an overall coverage threshold (`test.coverage_threshold`) and its rationale, and under this profile a project that records none has not met L2-COV-08.

## Checks for AI-built web apps
A finding is confirmed only where the repository proves the hole; a pattern match is a hypothesis for a person to triage.

| Check | Control | Confirmed when | Hypothesis when |
|---|---|---|---|
| Production source maps | L1-SEC-03 | A production setting emits browser-readable maps, or build output holds maps with the app's own source | — |
| CSRF on cookie sessions | L1-SEC-03 | The web framework's CSRF middleware is switched off | A cookie session authenticates state-changing routes with no CSRF defence and no SameSite setting |
| Unauthenticated writes | L1-SEC-03 | Firebase security rules let anyone write | An API route changes data with no session, token or signature check; a serverless function skips its JWT check |
| Security headers | L1-SEC-03 | — (a host or CDN can add them) | Nothing in code or hosting config sets a Content-Security-Policy or framing protection |
| Supabase (Postgres) row-level security | L1-SEC-03 | A table in a schema Supabase exposes is created and row-level security is never enabled | The same, but some migration switches row-level security on in dynamic SQL, which may cover the table |
| Package integrity | L1-SEC-03, L1-SUP-07 | A dependency does not exist on its registry | A name looks like a popular package's |
| Client secrets | L1-SEC-03 | A secret sits behind a browser-public prefix | — |
| Text aimed at AI reviewers | L6-AIN-14 | — | Text in the code or documents addresses an assessor |

The checks read the repository. Under this profile, L5-SEC-03's tests on the deployed app include the same exposures: response headers, source-map URLs and anonymous calls to the data API.

## Stricter at low tiers
AI-built apps often go public at what the owner calls a low risk tier. The pack's overlays make these REQUIRED at every tier and lock the ones marked critical, so a manifest cannot relabel them:

| Control | Baseline | Here | Why |
|---|---|---|---|
| L1-SEC-03 Secure design | REQUIRED, Default C | Critical | The holes above are this control's |
| L2-COV-08 Meaningful coverage | OPTIONAL at R1, Default D | REQUIRED, critical | Untested generated code is the main failure |
| L1-FIT-09 Architecture fitness | OPTIONAL at R1, Default D | REQUIRED, critical | Carries the duplication threshold |
| L1-MNT-04 Maintainability | OPTIONAL at R1 and R2, Default D | REQUIRED | Duplication and over-engineering accumulate fastest |
| L5-SEC-03 Runtime security | OPTIONAL at R1, Default C | REQUIRED, critical | A public app is exposed whatever its tier |
| L6-AIN-14 Assessor integrity | OPTIONAL at R1, Default C | REQUIRED | Generated text can address the reviewer |
| L6-EVID-05 Evidence binding | OPTIONAL at R1, Default C | REQUIRED | Results must trace to the commit released |
| L6-GATE-01 Release gate | REQUIRED, Default C | Critical | The floor above is applied through it |

## What this adds beyond a static gate
A static gate answers whether the code meets thresholds. This profile also asks, through the core controls, whether the running product works for its users (L3-JRN-01), whether the deployed app is exposed (L5-SEC-03), whether the assessment itself was steered by the code it read (L6-AIN-14), and records every result as evidence bound to the commit that a release decision can be traced to (L6-EVID-05, which the pack requires at every tier). Unknown never passes: a check that could not run is BLOCKED, not green.

## Limits
- The Sonar comparison is with its published conditions, not a measured equivalence of the two tools' findings.
- New-code coverage and duplication share are stated here and not yet measured automatically; until they are, they need a person's sign-off or the project's own check.
- Reliability is looser than Sonar's condition: a confirmed defect blocks only under a critical control.
- Thresholds are floors. The owner may raise them; this profile never lowers a baseline.
