---
name: resolve-pr-comments
description: "Use when addressing or resolving review comments, GitHub PR feedback, reviewer questions, inline threads, review summaries, or actionable bot findings."
---

# Resolve PR Comments

Act as the PR author. Translate feedback into acceptance criteria, verify the current implementation, and answer questions directly. Resolved threads and an author's “fixed” reply are signals, not evidence.

## Scope and authority

Read repository instructions and resolve live repository, PR URL, head/base, and author before writes. Code edits require the matching checkout. Preserve unrelated changes and published branch identity. Fetch the actual base when comparing history; do not assume a default branch name.

A request to fix feedback authorizes in-scope fixes and relevant verification. Honor publication scope already granted. Posting replies, resolving threads, and sending Slack messages require the corresponding user authorization. Complete independent repairs and prepare concrete replies before asking for any missing posting authority. A read-only or dry-run request performs no edits or external writes.

Optional flags: `--dry-run` makes all work read-only; `--post=github`, `--post=slack`, or `--post=all` authorizes useful replies only to those destinations; `--post=none` suppresses replies. `--auto`/`--autonomous` includes verified fixes, feature-branch publication, eligible resolutions, GitHub replies, and human-reviewer handoffs in destinations enabled for this workflow. Discover any team-messaging destination from project configuration or explicit instructions. A current explicit destination override narrows posting; dry-run wins. A newer direct user authorization supersedes older task-setup posting restrictions for this invocation. Auto never authorizes approval, merging, or history rewriting. Reject unknown flags before writing.

## Collect all feedback

Read inline threads, top-level PR comments, and review summaries, with pagination. The bundled read-only collector uses authenticated `gh` and Python 3:

```sh
python3 <skill-dir>/scripts/fetch_pr_review_feedback.py --owner <owner> --repo <repository> --pr <number> --include-resolved --pretty
```

Run it in the intended checkout, or pass all three identity arguments. Read the original request AND subsequent discussion; flattened latest-comment fields may describe only the author's response. Noise hints are advisory: inspect generated bodies for actionable findings.

Read a linked Slack discussion only when available and relevant. Verify its exact destination from live evidence; do not require a company-specific marker, channel, or Slack integration. Missing Slack access blocks only Slack-dependent work. Never infer user identities from display names alone or notify the PR author as a reviewer.

## Work the ledger

Maintain one entry per distinct concern, preserving all source links:

| Field | Required evidence |
| --- | --- |
| Source and intent | Surface, author, URL/thread ID, original request and follow-ups |
| Acceptance | Observable code, documentation, test, or answer condition |
| Scope | Highlighted code, module, affected consumers, or supported broader concern |
| Disposition | Fix, evidence-backed no-op, agreed deferral, clarification, or blocked |
| Verification | Checked head/base, consumers, command/result and remaining gaps |
| Delivery | Published fix, posted answer, resolved thread, draft reply, or pending |

1. Inspect current code, governing standards, tests and affected consumers. A pattern-level concern warrants examining the owning module, not a mechanical single-line edit.
2. Answer every direct or implied human question from evidence before deciding whether to change code. A code fix alone does not answer “why?”. Bot findings still require validation.
3. Batch related supported repairs, preserve coverage, and update misleading docs. Keep speculative redesign or unrelated cleanup outside the repair.
4. Run focused regression/consumer checks and required repository validation. Record tested inputs; rerun failed or invalidated checks, not every suite after every handoff.
5. Audit each acceptance condition against the final candidate. Publish within the authorized scope before resolving code-fix threads. Never resolve question-bearing threads until the direct answer exists on their source surface.
6. Post authorized replies at the source: direct answer, resulting change or deliberate no-op, and useful evidence. Keep unposted answers as drafts. Re-fetch after mutations and report actual final state.

Do not resolve disagreement by silently accepting every suggestion. Explain supported no-ops respectfully and preserve explicit human decisions. A deferral is not a fix. Blocked evidence remains visible even when the thread was previously resolved.

## Report

Return PR title/link, fixes and publication state, verification, answered/unanswered questions, resolved/unresolved threads, and concrete drafts or blockers. When Slack delivery is enabled, handled human feedback includes a concise Slack handoff in the verified PR thread with real reviewer IDs. Read the thread first to avoid duplicates, post, then read back and report the message permalink. Failure of a requested delivery is a partial/blocked result, not completed. Avoid bot-only notifications.

## Deferred review work

When a developer explicitly defers a concrete change, capture the original thread, remaining behavior and acceptance criteria. Search the tracker for existing ownership before creating a follow-up under the granted scope. Link the matching issue in any authorized reply and mark the disposition as deferred. Resolve the thread only when the agreed handoff is evidenced and resolution is authorized. A suggestion alone does not establish a commitment.
