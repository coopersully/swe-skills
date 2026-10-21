---
name: worklist
description: "Use when reconciling current engineering work across Linear, GitHub, and team discussion, or requesting a recurring worklist."
---

# Worklist

Build one evidence-backed view of current engineering work. Linear supplies scope and ownership, GitHub supplies PR state, and relevant team discussion supplies commitments and decisions. A plain worklist or refresh is read-only and immediate.

## Resolve scope and mode

Use the named person/team/project or the established project context; avoid an organization-wide crawl merely because the user omitted scope. Resolve cross-system identities from verified profiles and links. Do not conflate equal display names.

Separate reporting, tracker sync, configuration inspection, and recurring scheduling. Honor existing scoped grants. Explicit sync/maintenance language can authorize tracker writes without a magic phrase; a plain refresh cannot. Scheduling does not authorize tracker changes. Use host scheduling tools only when recurrence is requested, with the user's timezone/cadence; resolve materially missing schedule information instead of importing personal defaults.

## Collect and reconcile

1. Fetch relevant live issues, open/recently completed PRs, and available shared discussions for the declared evidence window. Paginate; record observation times and unavailable sources.
2. Match work by exact links, branch identity and scope. Retain separate concerns when only generic nouns overlap. One issue may span multiple PRs and one PR may serve several issues.
3. Identify the next action owner: author fixes, reviewer decision, CI/infrastructure recovery, dependency, product decision, deployment or acceptance. Non-draft does not mean approved, and merge does not imply release.
4. Reconcile contradictions visibly. An idle chat or stale timestamp does not establish abandonment. Shared-channel access does not cover private commitments.
5. Report active work, actual blockers, next actions, and meaningful deltas. Link issue/PR titles and date the snapshot. Do not invent progress percentages.

For authorized Linear updates, use `linear-work-sync` if available; otherwise build a confident evidence-backed plan, re-read mutable records, preserve unsupported fields, verify each write, and keep a sanitized audit. No Slack/GitHub messages are sent from this workflow.

For recurring runs, update a matching automation rather than duplicating it. Save scope, sources, cadence/timezone and explicit write authority. Notify on meaningful changes or required action; unchanged/non-actionable runs stay quiet unless periodic reports were requested. Advance incremental cursors only after complete source reads; partial runs preserve prior successful state.
