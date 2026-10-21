---
name: pr-shepherd
description: "Use when shepherding, babysitting, or maintaining one or multiple open PRs through CI failures, review feedback, conflicts, and merge-readiness checks, including requested monitoring."
---

# PR Shepherd

Perform one bounded maintenance pass per selected PR. Repetition belongs to an explicitly requested scheduler, not an unbounded polling loop. For requests such as “shepherd my open PRs” or “babysit my PRs,” read [batch maintenance](references/batch.md) for discovery, isolated workers and aggregate reporting. For a single PR, continue directly below.

Resolve live repository/head/base, draft state, checks, review threads and summaries, approval freshness, dependencies, and current author activity. Read repository standards and preserve existing PR identity. If the checkout does not match the PR, fix that mismatch before editing code.

## Select the next action

- If another owner is actively doing the same work, observe rather than duplicate it.
- If a real conflict or required base/contract change blocks progress, use available `catchup` guidance. Unknown mergeability and ordinary base drift are not proven conflicts.
- If feedback or human questions are actionable, use available `resolve-pr-comments` guidance: ledger, current-code acceptance audit, direct answers, verified publication and eligible resolution.
- If CI fails, inspect logs and classify code, environment, infrastructure, or flaky-test evidence. Repair supported in-scope causes without weakening checks or deleting coverage.
- If no author work remains, report the actual remaining owner/gate. Passing CI does not establish human approval or deployment.

A request to maintain/fix the PR permits in-scope author repairs, relevant checks, and normal work-branch publication unless constrained. External replies, tracker edits, history rewrites, promotion, merges, and deployments require corresponding user scope. `--dry-run` is read-only. Do not let a child workflow broaden the caller's permissions; pass restrictions explicitly. Never approve the PR while acting as its author.

Complete the selected repair and necessary prerequisites, then refresh evidence. Keep a compact record keyed to head/base and feedback content: action, acceptance condition, verification, result, and next trigger. Do not repeatedly retry an unchanged failure, rerun valid suites, or start unrelated maintenance domains. Re-read after uncertain writes before retrying.

For recurring monitoring, save PR identity, scope, allowed actions, cadence/timezone, completion condition and notification preference using supported scheduling tools. Update an existing matching monitor. Stay quiet when unchanged/non-actionable unless periodic reporting was requested. A missing tool is a limitation, not permission to emulate unattended work.

Return meaningful repairs, PR title/link, evidence for current checks and review state, exact blockers and next action. Stop the pass when no further authorized useful action is available; distinguish awaiting CI/humans from completed delivery.
