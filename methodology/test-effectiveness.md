# Test effectiveness and requirement fidelity
> [!NOTE]
> Draft, proposed.

**In short:** passing tests prove little if they would also pass on wrong code, or if they check what the developer understood instead of what was asked. This page says what each risk tier must show for six controls so that a subtle bug, a misread requirement or a weak reading of a need is caught before release.

Two kinds of defect get past a green test suite:

- **Subtle bugs.** The code does not do what the requirement says, and no test notices: an assertion that checks too little, a boundary nobody tried, new code that runs in a test but is never checked.
- **Misread or weak requirements.** The code does exactly what its author understood, and that reading was wrong. Tests written from the same reading agree with the code, so they pass too.

The first needs evidence that the tests would fail on wrong code. The second needs evidence that the tests, and the product, were checked against the requirement as its owner meant it, by someone or something other than the author.

## What counts as evidence
A requirement is the yardstick, never the evidence. The evidence is what ran: an acceptance test that passed on the assessed revision, a measured mutation score, a fuzzing run with its seed, a reproduced divergence on the running product. A requirements document, a trace matrix or a test plan shows only what was intended.

A finding raised by reading alone, by a person or a model, is a hypothesis until a test reproduces it. It counts as PARTIAL, never FAIL or PASS on its own. It becomes FAIL when a test reproduces the divergence and the requirement's owner confirms how the requirement is meant. Published studies show models reject correct code against a written specification more often than they should, so this rule is not optional for model findings.

## What each tier must show
Thresholds are defaults. A profile or the accountable owner may raise them before any result is seen; lowering one needs a recorded owner decision with a reason. "Critical paths" are the code paths of planned critical instances ([decision policy](decision-policy.md)). "Changed lines" are the lines the change under assessment adds or modifies.

| Control | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| [L0-SEM-01](../controls/README.md) Agreed semantics | Optional | Every term a critical requirement uses is defined; each place the code reads a term differently is fixed or answered by the owner | As R2 | As R2 |
| [L0-REQ-02](../controls/README.md) Testable requirements: quality | Critical requirements have stable IDs; quality findings reported | Quality findings on critical requirements fixed or answered by the owner | As R2, for every requirement in scope | As R3 |
| L0-REQ-02 Testable requirements: traceability | Critical journeys trace to a passing test | Every critical requirement traces to at least one acceptance test that ran and passed on the assessed revision | Two-way: every requirement in scope traces to a passing test, and every acceptance test traces to a requirement | As R3, plus structural coverage of critical code by requirement-based tests where a sector profile requires it (for example MC/DC) |
| L0-REQ-02 Testable requirements: independence | An acceptance test changed together with the code it tests is reported | Such a change needs the requirement owner's sign-off | Such a change needs a signed sign-off by someone other than its author | As R3 |
| [L2-NEG-05](../controls/README.md) Negative and generative testing | Generative tests optional | An exposed API passes schema-driven fuzzing on the running product: no server error, no response outside its schema | As R2, plus property-based tests on critical paths | As R3, plus coverage-guided fuzzing of critical input parsers |
| [L2-REG-06](../controls/README.md) Regression effectiveness | Mutation score reported where measured | Mutation score of at least 60% on critical paths | At least 75% on critical paths and changed lines | At least 85%, and no surviving mutant left unanswered |
| [L2-NUM-03](../controls/README.md) Numeric invariants | As written | As written | The oracle is executable: a metamorphic relation, a differential reference or a property test that runs in the suite | As R3 |
| [L3-JRN-01](../controls/README.md) Critical journeys | Supported journeys pass, as the baseline requires at every tier; the comparison on the running product is optional | As R1, plus behaviour on the running product compared with each critical journey's success criterion and requirement; reproduced divergences are findings | Required; a reproduced divergence blocks | As R3 |

**Mutation score.** Killed mutants divided by all mutants minus those recorded as equivalent, on the named code. Below R4 the threshold is the whole rule: survivors beyond it may stay, and are listed so the owner can choose which to kill. At R4 each surviving mutant is answered: killed by a new or stronger test, recorded as equivalent (no input can tell it apart from the original) with a reason a reviewer can check, or accepted by the owner with a reason. A score without its denominator, its tool and the code it covered is not evidence.

**Requirements quality.** A critical requirement fails the quality rules when it uses a vague word without a measurable bound (appropriate, fast, safe, current, sufficient, relevant, user-friendly), puts two obligations in one statement, names no actor, gives a number without a unit or bound, or describes wanted behaviour with no "if it goes wrong" case where one is needed ([L0](../framework/L0-specification.md)). [ISO/IEC/IEEE 29148](https://www.iso.org/standard/72089.html) sets the same criteria: unambiguous, singular, verifiable, complete.

## How results feed the gate
Under the [decision policy](decision-policy.md#3-release-rules):

- A measured shortfall is a confirmed finding and FAIL: a mutation score below the threshold, a critical requirement with no passing test, a server error under fuzzing, an acceptance test changed with its code and not signed off at a tier that asks for sign-off (R2 and above).
- A quality finding or a reading-only finding is PARTIAL. At R1 and R2 it becomes a named sign-off condition; at R3 and R4 it blocks until answered.
- None of these lets a tool report PASS on its own. Passing evidence is attached to the control instance, and PASS follows the decision policy.

## Sources
- [ISO/IEC/IEEE 29148:2018](https://www.iso.org/standard/72089.html), requirements engineering: characteristics of individual requirements.
- [NIST SP 800-218 SSDF 1.1](https://csrc.nist.gov/pubs/sp/800/218/final), PW.8: test executable code; PW.8.2 names fuzzing among the methods.
- [Mutation-Guided LLM-based Test Generation at Meta](https://arxiv.org/abs/2501.12862) (FSE 2025): 277 of 571 accepted tests would have been discarded by a line-coverage criterion.
- [Agentic Property-Based Testing](https://arxiv.org/abs/2510.09907) (2025): property-based tests drafted by an agent found real bugs across 100 Python packages; 56% of its reports were valid.
- [Uncovering Systematic Failures of LLMs in Verifying Code Against Natural Language Specifications](https://arxiv.org/abs/2508.12358) (2025): models over-reject correct code.
- Sector standards that require requirements-based testing with bidirectional traceability, and structural coverage at their highest levels: RTCA DO-178C, ISO 26262-6 and IEC 62304. Their exact clauses are to be confirmed against the standard texts before a crosswalk names them.
