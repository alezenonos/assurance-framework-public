# Review and QA checks by defect family

**In short:** the defects that code review keeps finding fall into a small number of families. For each family, this page lists the question a reviewer asks and the check that catches it at each test level, so the next occurrence is found by a machine before a reviewer has to find it.

The families come from classifying review findings on real pull requests (the learning loop of [L6-ISS-03](../controls/README.md)). A family needs a control, a check or a regression test once it has a high-severity finding or appears twice. Use this page in three places:

- **Code review:** ask each family's question of the diff. A "no" is a finding.
- **Test design:** when a change touches a family's area, add the check at the lowest level that can catch it.
- **Release QA:** the release gate runs the checks marked for release, and fails on an unanswered review finding.

The levels are: **unit** (one function, no I/O), **integration** (real files, processes or a real service in a sandbox), **end-to-end** (the delivered artefact used the way its user uses it) and **release** (the gate run on the exact release commit).

## The families

### RF-01 Fail-open verdict
A later error, a cap, a retry or weaker evidence turns a failure or a gap into a pass.

- **Review:** On every error, timeout, cap, retry and empty input, does the result get worse or stay the same, never better? Is "could not check" reported as its own status? Does the decision to check at all depend on data the checked party can edit (a tier, a flag, a field in the evidence itself)? If so, let the person relying on the result require the check independently.
- **Unit:** a decision table: for each blocker, a case where it alone is present and the verdict is BLOCK. A property test: adding a failed, blocked or errored check never improves the verdict.
- **Integration:** run the tool with each dependency missing or failing (scanner absent, network refused, malformed output, empty output) and assert a non-passing status.
- **End-to-end:** a known-bad project must never pass.
- **Release:** the gate decision is recomputed from raw results, not read from a cached summary.

### RF-02 Incomplete scope in a plan or example
A plan or worked example leaves out what its tier requires, then recommends release.

- **Review:** Does every plan and example cover every control its tier requires, or say why not?
- **Unit:** each example plan is checked against the tier baseline.
- **Release:** examples are validated like code; an example that recommends release on partial scope fails the build.

### RF-03 Integrity or containment bypass
Symbolic links, the working tree or an over-broad exemption let unreviewed content past a check.

- **Review:** Does the check read committed inputs only? Does it follow links? Is each exemption exactly as wide as the test that compensates for it?
- **Unit:** a case just outside each exemption is still checked. For a trust decision on parsed input, feed the parser's less common features too (in YAML: anchors, aliases, merge keys, duplicate keys) and accept only the entry type expected (a regular file, not a link or a directory).
- **Integration:** an added, removed or retargeted link is reported; an uncommitted edit is ignored.

### RF-04 Secret exposure
A credential reaches a model, a log, a report or stored evidence.

- **Review:** Where does each secret flow? Is every excerpt of a user file redacted before it is stored or shown?
- **Unit:** redaction on each output path.
- **Integration and end-to-end:** a canary credential is planted and searched for in model input, logs, reports and evidence after a full run.

### RF-05 Unguarded destructive operation
A command deletes or overwrites data it did not create.

- **Review:** Does every delete or replace refuse a non-empty target it did not create, before doing any work?
- **Unit:** a static rule flags recursive deletes on a caller-supplied path without a guard.
- **Integration:** the command is pointed at a non-empty folder and must refuse.

### RF-06 Parser or matcher edge case
A hand-written parser or pattern diverges from the format's specification or matches too much.

- **Review:** Which inputs does the specification allow that the code does not (relative paths, document markers, nested delimiters, duplicates, empty files)?
- **Unit:** cases from the specification, including the edges; duplicate identifiers are rejected; a false-positive corpus for each pattern. Where a snapshot or diff uses sentinel values, a state-transition table (added, changed, deleted, restored, never listed) shows each state is told apart.
- **Integration:** real files from the ecosystems the tool claims to support.

### RF-07 CI and runner semantics
Concurrency, expression scope, credentials, clean-runner dependencies or the working directory behave differently from the author's shell.

- **Review:** Does the pipeline run from a clean checkout with only its declared dependencies? Is every fetch authenticated? Can an event cancel a running check it should not?
- **Integration:** a workflow lint for each rule learned; the declared commands are smoke-tested on a clean runner. A step that compares with another ref is run from a shallow checkout: it fetches the ref or fails in CI, never skips.

### RF-08 Contradiction between rules
Two documents, two rules, or a schema and its code disagree, so no evidence can satisfy both.

- **Review:** Is each rule stated in one place? Does every setting the code reads appear in the schema, and every schema key have a reader?
- **Unit:** a parity test between the schema and the code that reads it; a link and cross-reference check between documents.

### RF-09 Stale or lossy derived artefact
A regenerated output keeps an old copy, or an update replaces data it should add to.

- **Review:** When the source changes, is every derived file regenerated or removed?
- **Unit and integration:** sealing refuses an output older than its source; adding to a collection never replaces it.

### RF-10 Environment or version assumption
An older install, another package manager or a non-standard tool location is not handled.

- **Review:** Does each instruction and detection cover every ecosystem and version the tool claims to support? Does each suggested command actually produce the result it promises?
- **Integration:** the detection runs against each supported ecosystem's fixture; each suggested command is run once in a sandbox. Each fixture also runs as a folder inside a larger repository, not only at the repository root.

### RF-11 UI state or progressive enhancement
A control shows the wrong state, content disappears without scripts, or navigation hides its target.

- **Review:** What does the page show without JavaScript, at each toggle state, and after following an in-page link?
- **End-to-end:** a browser check per state, with scripts disabled, and for anchor targets under fixed headers; menus and panels at a short landscape phone size (for example 568x320) keep every item reachable.

### RF-12 Test oracle that cannot fail
A known-bad case is built so it cannot show the defect it is meant to catch.

- **Review:** Would this test fail if the defect were present? Has it been seen failing?
- **Unit:** each new regression test is run once against the unfixed code (red first) and the failure is recorded.

### RF-13 Private name in published content
A private project, product, command or link reaches a file that is published.

- **Review:** Does the diff introduce a name, command or link that must stay private?
- **Integration:** the publishing leak check runs on every pull request, not only at release; a new private name is added to its patterns in the same change.

### RF-14 Second path drops what the first carries
A merge, a reconstruction, a second output format or a multi-target setup loses data, a warning or a blocker that the primary path keeps.

- **Review:** List every path that produces or rebuilds this result (fresh run, merge, re-render, other formats, other targets). Does each carry every field, warning and blocker the first one does?
- **Unit:** a parity test: the same result rendered or rebuilt by each path carries the same versions, warnings and blockers.
- **Integration:** round-trip: write, reconstruct, compare. Include every lifecycle step the artefact can go through (merge, reseal, sign, re-sign, verify), not only the first write.
- **Release:** the gate decision after a merge equals the decision recomputed from scratch.

### RF-15 Trusted input read after untrusted code ran
The assessing tool reads its own baseline, catalogue or configuration after the assessed project's commands have run, so the project can change what it is judged against.

- **Review:** Which inputs does the tool trust? Are all of them captured before any project command runs, and used from that capture afterwards?
- **Integration:** a hostile project whose build step edits the baseline, catalogue or configuration; the verdict must not change.
- **Release:** release runs use the snapshot taken before execution and record its hash.

### RF-16 More code than the change needs
The change works, but it carries more than its purpose needs: code nothing calls, an abstraction with one use, a new dependency for a small job, configuration nobody sets, or one change doing several jobs. Each adds code to read, test and maintain later, so it is technical debt from the day it merges.

- **Review:** Could the same behaviour ship with less? Is every new function, class, option and dependency used by this change, not by a future one? Does each new abstraction have more than one real use? Does each new dependency do something the code could not do in a few lines, and is it maintained? Is this one change, or several that could be reviewed apart?
- **Signals a tool can report** (L1-MNT-04): a new definition that nothing else references; a dependency the change adds; a change whose new source lines exceed an agreed size (400 lines is a reasonable start); duplicated blocks; complexity rising against the accepted baseline. These are pointers for the reviewer, not verdicts: a large change can be right, and a dependency can be the smaller choice.
- **How hard to enforce:** at R1 and R2, report each signal as a low-severity finding and let the reviewer decide. At R3 and R4, each signal needs a recorded disposition before merge (removed, or kept with the reason), like any other review finding, and a new runtime dependency needs its owner's agreement because it widens the supply chain ([L1-SEC-03](../controls/README.md)). A signal never blocks a release on its own; an unanswered one does, through the rule that every review finding has a disposition.
- **Calibrate before trusting a signal.** Run each signal over your own merged changes and read what it flags. On 111 merged pull requests in this framework's own repositories, "a new class with one use" flagged four classes and only one was unneeded, so it stays a review question; a new definition that nothing references flagged one function, which was dead code; size and new dependencies flagged eight changes, all worth a sentence of justification.

## When no reviewer ran
A review that did not run finds nothing, and a change with no findings looks exactly like a change nobody reviewed. An automated reviewer can stop without saying so loudly: a usage limit, an outage, an expired installation or a configuration change. So "no reviewer ran" is a gap of its own, never a clean review.

- **Record who reviewed.** For each change, keep evidence that a reviewer completed a review of it: a success status from the reviewer, or its review or findings on the change, with the commit it reviewed. A failed, still-running or skipped status is not a review, and neither is a notice that the reviewer hit a usage limit, rate limit or error.
- **Treat it as missing evidence.** A change nobody reviewed has no findings because nobody looked, so it should never count towards a PASS. A release candidate that includes an unreviewed change should report L6-ISS-03 as PARTIAL, or NOT_ASSESSED if no change in it was reviewed. If that instance is critical, the [release rules](decision-policy.md#3-release-rules) then block the release until the change is reviewed, with no waiver, at R3 and R4 and under the strict rule; at R1 and R2 it is a named sign-off condition the accountable owner signs off or accepts. Otherwise the gap can go ahead only as a RECOMMEND WITH CONDITIONS condition, with everything those rules ask for. A release gate should list every change merged since the last release with no completed review. This is guidance until L6-ISS-03 itself says so.
- **Fall back to an independent review.** When the usual reviewer does not complete, run another one before the change is called ready: a reviewer that did not write the change and starts from the diff, the requirement and these family questions, not from the author's reasoning (for example a coding agent started fresh, with only the diff and this page). It posts its findings on the change like any other reviewer, and they get the same dispositions as any other.
- **Say which reviewer it was.** The fallback names itself and the commit it reviewed in its comment. A tool that reads that should report the account that posted the comment alongside the reviewer name it claims. A fallback of the same kind as the author (a model reviewing a model's change) is weaker evidence than a person or a different kind of reviewer, and even a different model is not automatically independent ([decision policy §5](decision-policy.md#5-authority-and-evidence)). State that limit in the review comment and in the change's review notes, and prefer a person for changes that touch a trust boundary.

## Keeping this page honest
Each family's checks are evidence for [L6-ISS-03](../controls/README.md) only where they run. A check listed here and not wired into the build is a plan, not a control. When a review finds a defect that fits no family, add a family rather than stretching the nearest one.
