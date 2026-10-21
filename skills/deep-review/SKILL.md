---
name: deep-review
description: "Use when requesting a deep review, refining a PR through independent review, or asking for fresh specialist assessment of a proposal, local changes, or PR across design, correctness and verification."
---

# Deep Review

Coordinate an evidence-backed review with independent specialists. Assess whether the system serves its requirements, remains understandable and changeable, and behaves safely under relevant failures. Review proposals, local changes, or PRs; a PR is not required. Requests to “refine a PR” or run fresh review passes route here for assessment; fixes still require their own scope. Cover all required specialties before stopping: one reviewer finding nothing does not waive the remaining concerns. If independent full-PR reviews through multiple CLI harnesses are requested, use review-panel when available instead of duplicating specialist work.

Read [review standards](references/standards.md) to select applicable criteria. The [source notes](references/sources.md) distinguish foundational research, empirical studies, professional practice and this skill's adaptations. These are review lenses, not universal architecture mandates or proof that a particular design is correct.

## Scope and boundaries

A deep-review request authorizes this skill's internal specialist delegation when the host supports it. It does not create user-facing chats, modify implementation, publish comments, approve/reject a PR, resolve threads, merge, deploy, or schedule monitoring. Keep output in chat unless the user requests a publication destination. Honor explicit read-only/no-execution restrictions.

Follow the target repository's instructions, accepted requirements and domain constraints. Discover its contribution branch, runtime, test commands and current docs; do not import another project's layout. Investigate conflicts between local practice and professional guidance rather than silently overruling local decisions or treating legacy code as the standard.

## 1. Pin the target and decisions

- PR: verify repository, title/URL, head SHA, base SHA and merge-base. Fetch the actual comparison; the current checkout may belong to another PR.
- Local changes: record base/head plus the included staged, unstaged and untracked inputs. Hash or snapshot the relevant dirty files so later edits can be detected without overwriting them.
- Supplied snippet: pin the request snapshot and included contracts/tests; use exact expression anchors or explicitly snippet-relative line numbers without inventing repository metadata.
- Proposal: record document/version, requirements, assumptions and unresolved decisions. Assess feasibility and verification plans; do not claim unimplemented runtime behavior was tested.

Create a short factual packet: intended outcome, scope, constraints, concrete quality goals, target identity, current standards, known human decisions and available verification receipts. Author claims are leads to inspect. Keep prior agent verdicts and suggested fixes out of initial specialist packets; share relevant human decisions without laundering them into proof.

Choose depth by uncertainty and impact. A tiny authorization change may deserve several specialties; a large mechanical diff may not. Identify required concerns and assign every one. Explicitly include security, migrations, UI/accessibility, performance or operations when the changed surface warrants them.

## 2. Assign independent specialists

Use the four roles in [the specialist contract](references/specialists.md):

| Role | Responsibility |
| --- | --- |
| Design and architecture | Requirements, quality scenarios, boundaries, changeability and tradeoffs |
| Readability and maintainability | Comprehension, interface burden, naming, state visibility and useful abstraction |
| Correctness and security | Invariants, consumers, permissions, compatibility, concurrency and side effects |
| Tests and operations | Assertion sensitivity, execution evidence, failure handling, rollout and recovery |

For substantial implemented work use all four. Narrow or proposal-only work may combine or omit roles with a recorded reason; omitted runtime evidence cannot certify runtime behavior. No concern may disappear because it sits between roles.

Spawn internal subagents with only the packet, role, applicable reference sections and raw target sources. Workers may inspect relevant unchanged consumers beyond the diff. They cannot mutate the candidate, post externally or spawn additional agents. Use bounded batches when slots are limited. If delegation is unavailable or prohibited, run the same roles serially and disclose the lack of independent reviewers; if independence was a required condition, that condition remains incomplete.

Assign one execution owner, normally Tests and operations. Other specialists request a focused check and state the uncertainty it resolves. Consolidate requests; inspect commands and use isolated local data. Do not reset shared fixtures or touch production as a side effect. Reuse valid receipts, record revision/environment/command/result, and run only checks necessary for the review. Unavailable required execution remains a gap.

## 3. Validate findings and tradeoffs

Each specialist returns inspected evidence, findings or none, and explicit gaps using the common contract. No finding quota and no numeric quality grade.

For each proposed finding, the coordinator verifies the target source, triggering conditions or concrete maintenance task, affected consumer and consequence. Readability concerns must identify what a reader must reconstruct and how the proposed correction reduces that burden. A metric, acronym, paper citation or preference alone is insufficient.

Deduplicate root causes while preserving distinct effects. Reconcile contradictory recommendations using requirements and evidence, not a vote or majority confidence. Compare a bounded correction with the existing design and an appropriately simpler alternative; retain intentional differences rather than blindly extracting repeated syntax. Check valid workloads as well as the counterexample before recommending new limits or guards.

Separate:

- Defects or demonstrated design/maintenance problems, with severity and acceptance condition.
- Evidence gaps that prevent a necessary judgment.
- Product/tradeoff questions requiring a decision.
- Optional improvements and broader follow-ups, which do not inflate actionable finding counts.

Honor explicit human dispositions and record any residual limitation without repeatedly relitigating it. Continue for named evidence gaps; do not repeat whole-review rounds until every agent returns zero findings.

## 4. Recheck and report

Re-read target identity, including base and dirty-file snapshot, before concluding or publishing. If it changed, assess the affected delta and invalidate relevant receipts. If that cannot be completed, report the result for the old snapshot as incomplete for the current candidate.

Return a concise report containing:

1. Target/comparison and requested scope; proposal versus implemented assessment.
2. `complete_with_findings`, `complete_no_findings`, or `review_incomplete` within that scope. Findings and gaps can coexist. Missing information counts as a gap only when needed for the requested judgment; a verified omission in the proposal itself may be a finding in an otherwise complete proposal review.
3. Severity-ordered validated findings using the specialist contract; no fabricated line numbers for proposals.
4. Coverage table: concern, specialist, inspected source/consumer, verification, and covered/finding/not-applicable/incomplete status.
5. Checks executed or reused, independent participation or fallback, meaningful design strengths, unresolved decisions and bounded next actions.

For proposal-only scope, mark implementation execution and runtime assurance as outside scope, not as incomplete rows that contradict a completed proposal assessment. Record unmeasured runtime claims as limitations or proposed validation. If the user asked for feasibility, performance assurance or production readiness and the necessary evidence is absent, that requested judgment is `review_incomplete`. Any incomplete required in-scope row makes the overall result `review_incomplete`, even when validated findings also exist.

Zero findings is not approval or proof of correctness. Report high-risk gaps even when no defect is established. Do not silently turn missing evidence into a finding, or a finding into a passing check.

If publication is requested, use the available `review-pr` workflow without repeating completed investigation, or apply the same identity/evidence checks directly. Publish only the authorized comment/review type. No automatic lifecycle comment, label change, tracker update or reviewer notification is built into this portable skill. On uncertain write results, inspect the destination before retrying.

If fixes are also requested, finish the review record, then hand verified acceptance conditions to the implementation workflow. Re-review affected contracts after edits, preserving valid unaffected coverage.

Maintainers can use [evaluation cases](references/evaluation.md) when changing this skill; keep the expected behavior out of reviewer packets.
