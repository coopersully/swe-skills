---
name: linear-work-sync
description: "Use when explicitly syncing real work from PRs, branches, conversations, or status updates into Linear."
---

# Linear Work Sync

Perform one evidence-backed reconciliation pass. Use available `linear-context` guidance, or discover live workspace/team/status/label/project/user/cycle metadata directly. User-authorized sync permits confident in-scope updates; read-only/audit requests produce a plan only.

## Evidence and matching

Gather the actual work outcome, owner, links, relevant PR head/state, issue acceptance criteria, and pending gates. Sanitize private source content before it enters the plan, tracker, or audit.

Search by exact issue key/URL, linked PR URL, branch, then distinctive scope/owner/project terms. Include archived and completed candidates when relevant to avoid duplicate creation. Exact links plus matching scope are high confidence; similar names alone are not.

Use an existing issue when it confidently covers the work. Create missing issues only within authorized creation scope, for concrete work, after duplicate checks. Never create a project, cycle, status, or label merely to fill missing metadata.

## Write plan

For each row record source evidence, target issue/title, action, match confidence, intended field changes, placement, links, and optional comment. Preserve existing fields without a supported correction. Resolve a new owner only from explicit evidence and a confident live identity match.

Map evidence to the team's real workflow:

| Evidence | Supported conclusion |
| --- | --- |
| Plan or future intent | Unstarted/backlog, not completed |
| Active implementation | Started category |
| Open PR or requested review | Started or configured review state |
| Approved or merged PR | A review/merge milestone; check remaining scope |
| All acceptance criteria satisfied | Configured completed state |
| Blocker or deferral | Preserve until its resolution is established |

For multi-PR issues, account for every required slice. A merged child does not prove its parent or rollout complete. Use deployment/acceptance evidence when the issue requires it; do not impose deployment gates on documentation-only work that has no such requirement.

## Execute and verify

1. Re-read the issue, links, comments, and supporting PR state before applying a row. Recompute or skip if evidence changed.
2. Apply only supported fields using actual live IDs. Preserve unrelated labels and placement. Cycle assignment follows the workspace's policy, not a universal active-cycle rule.
3. Add a concise comment only for material progress, decisions, or blockers not already recorded. Link the source and explain the outcome; do not duplicate full PR descriptions or domain documentation.
4. On uncertain API outcomes, read before retrying. Verify each mutation and maintain a sanitized audit with timestamp, IDs, evidence, before/after fields, skips and failures.

Return updated/created/skipped work with issue titles and links, evidence gaps, and the audit location. Do not post Slack/GitHub updates, assign unrelated people, or expand adjacent workstreams as a side effect.
