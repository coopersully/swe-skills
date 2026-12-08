---
name: review-pr
description: "Use when reviewing a GitHub pull request for correctness, architecture, security, tests, maintainability, or operational risk."
---

# Review PR

Review the intended change against concrete behavior and the repository's current standards. A review request defaults to a read-only assessment in chat; posting a GitHub review or approval requires the user's matching authority. Reviewing does not authorize repairs or merges.

For an explicitly requested deep or multi-agent review, use `deep-review` when installed. It owns specialist coordination and supplies reusable evidence; this skill retains its publication boundaries. Ordinary reviews do not automatically invoke it.

## Establish the comparison

Resolve repository, PR title/URL, live head SHA, base SHA and merge-base. Read the full comparison, relevant repository/layer instructions, issue acceptance criteria, current domain docs, tests, and existing review discussion. Verify prior claims rather than inheriting their conclusions.

Do not judge behavior from diff lines alone. Trace canonical definitions and real consumers, including unchanged consumers of shared contracts. A standards link without the actual invariant and implementation evidence is incomplete coverage.

## Inspect relevant concerns

- Architecture and reuse: correct owner/layer, existing operations, duplicate policy and divergent safeguards. A shared helper import alone does not prove proper reuse.
- Correctness: defaults, null/empty inputs, old consumers, lifecycle/retry paths, races, partial failure and data integrity as applicable.
- Security/privacy: authorization boundaries, injection, secrets, sensitive logging and workflow changes.
- Tests: meaningful assertions and setup; ensure another guard or mock does not hide the absent protection. Use focused execution only to resolve a named uncertainty and reuse valid existing receipts.
- Operations: migrations, compatibility, rollout/rollback, observability, and deployment assumptions.
- Scope/docs: intended behavior, acceptance coverage and misleading current documentation.

Raise actionable findings with a concrete trigger, impact, source evidence and tight file/line reference. Prefer demonstrated defects or maintenance costs over taste. Validate bot findings independently. Respect an explicit human disposition; record residual uncertainty or documentation follow-up without repeatedly relitigating an accepted decision.

## Evidence and publication

Record each relevant concern as covered, finding, not applicable, or incomplete, with inspected sources/consumers/tests. Missing required evidence means incomplete review, not a clean approval. Do not run every suite merely because review began.

Re-read live head/base before an authorized publication; changed revisions require examining the affected delta. Bind inline comments to verified lines in that comparison. Never approve your own PR. A comment-only posting request does not imply approval or changes-requested authority. Slack notification and reviewer assignment require separate scope.

Use independent reviewers only when requested or required by the repository's workflow and supported by the host. Serial self-review may be useful but is not independent coverage. Return severity-ordered findings, coverage/gaps, comparison, checks used, and posted review receipt when applicable. No findings means none found within the stated coverage, not proof of perfection.

## Deferred review work

When a developer explicitly defers a concrete change, capture the original thread, remaining behavior and acceptance criteria. Search the tracker for existing ownership before creating a follow-up under the granted scope. Link the matching issue in any authorized reply and mark the disposition as deferred. Resolve the thread only when the agreed handoff is evidenced and resolution is authorized. A suggestion alone does not establish a commitment.
