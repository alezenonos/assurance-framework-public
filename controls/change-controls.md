# Change controls

**In short:** one control for how changes reach the release branch. L6-CHG-16 shows, from the code host's own records, that every change since the last release went through a pull request, passed its required checks and was reviewed by someone other than its author. It reads the history the code host keeps; a written change procedure is not evidence. The Default column (C presumed critical, D decide per instance) is defined in the [decision policy](../methodology/decision-policy.md#2-risk-tiers-proposed-tailoring-not-legal-classification).

| ID | Control | Minimum verification / acceptance | Default |
|---|---|---|---|
| L6-CHG-16 | Change integrity | Passes when none of these holds, for every change that reached the release branch since the last release: it arrived other than through a merged pull request (a direct push, a force push that rewrote history, or a merge that bypassed the branch's rules); a check the branch requires had failed, or had not finished, on the commit that was merged; or nobody other than the change's author approved it. At R2 a completed review by an automated reviewer counts as that approval; from R3 the approval comes from a person other than the author, and a review that did not complete (an error, a usage limit, no result) counts as none. The evidence is the code host's record of pull requests, reviews, check results and branch events, read for the window the assessment covers; changes before the first assessed release are reported as history, not as failures. | C |

## Change integrity (L6-CHG-16)

A release is only as trustworthy as the way its changes got in. One unreviewed merge, or one merged while a check was red, can carry anything past every other control. L6-CHG-16 asks the code host what actually happened, change by change, instead of asking for a description of the process.

How it relates to the controls next to it:

| Concern | Control | What it checks |
|---|---|---|
| Who may write to the repository and the pipeline | [L1-PRIV-10](blast-radius-controls.md) | The permissions that make a bypass possible. |
| How each change got in | L6-CHG-16 | That no change used those permissions to skip review or checks. |
| What reviewers found | [L6-ISS-03](README.md) | That each review finding was answered before the merge. |
| Changes to prompts, orchestration and agent goals | [L1-SUP-07](agent-controls.md) | That those changes in particular had peer review or named approval. |
| Whether the release may ship | [L6-GATE-01](README.md) | The release decision, which counts a failed L6-CHG-16 like any other failed critical control. |

The review requirement follows binding sources: PCI DSS v4.0.1 requires custom code to be reviewed before release, by someone other than its author where reviewed manually (6.2.3 and 6.2.3.1), and changes to go through change control (6.5.1); DORA requires ICT change management with independent approval (Regulation (EU) 2022/2554 Article 9(4)(e), detailed in Delegated Regulation (EU) 2024/1774 Article 17); ISO/IEC 27001:2022 control A.8.32 requires changes to be subject to change management. A solo developer at R1, where the control is optional, can still run it to see their own history.
