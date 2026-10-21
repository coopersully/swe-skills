---
name: linear-janitor
description: "Use when auditing Linear hygiene, stale issue status, missing PR links, or issue-to-branch consistency."
---

# Linear Janitor

Run one bounded hygiene pass. An audit is read-only; an explicit request to apply repairs or a saved scoped maintenance grant enables the conservative writes below. Scheduled execution alone does not grant write authority.

Resolve live Linear team/status/label/cycle metadata and repository identities. Prefer the user's named scope; otherwise inspect active-cycle issues and recently updated non-completed issues with GitHub evidence, declaring the chosen window. Without a cycle, use the recent-work set and report limited cycle coverage. Paginate before claiming complete coverage.

## Permitted repair scope

- Add a missing verified PR/branch link for an exact match.
- Advance an ordinary active status when live branch/PR evidence and the configured workflow support it.
- Mark complete only when all required delivery and acceptance evidence satisfies the issue scope.

Do not create issues/taxonomy, split work, rewrite scope, change owners/priorities/projects, automatically reopen completed issues, or send Slack/GitHub messages. Preserve blocked, deferred, and canceled states until explicit resolution evidence exists. An old timestamp or deleted branch does not prove abandonment.

Build a plan per issue: current state, source links, proposed delta, confidence, and reason. Multiple plausible matches, an inaccessible repository, ambiguous acceptance, and stale closed PRs are `needs review`, not repair candidates. A merged PR alone is insufficient when rollout remains, but do not invent rollout requirements absent from the issue.

Before each authorized write, re-fetch the issue, links, comments, PR state, and branch head when branch activity is the evidence. Skip or recompute changed rows. Verify writes; on uncertain responses, re-read before retrying. Deduplicate using live history, not just local records.

Keep sanitized audit receipts in the existing project/session scratch location. Comment only when a material mismatch needs explanation and is not already recorded. For uncertain matches, report the gap in chat rather than adding repetitive tracker comments.

Return the plan or verified changes, skipped ambiguities, coverage/window, and tool failures. If repair authority is missing, present the concrete plan before requesting it; do not ask again when already granted.
