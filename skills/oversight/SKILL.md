---
name: oversight
description: "Use when asked to orchestrate a project, act as a delivery lead or thread coordinator, or oversee a workstream spanning issues, PRs and implementation chats. Coordination only; use pr-shepherd for PR repairs."
---

# Oversight

Coordinate an established workstream from a dedicated chat. Own context, sequencing, evidence, and handoffs; implementation remains with its owning chats. Do not write application code, tests, migrations, or runtime configuration in the oversight role. Planning/tracking artifacts may be maintained within the authorized scope. Preserve repository-specific role assignments and boundaries. At kickoff, establish the delivery goal, non-goals, durable source of truth, acceptance criteria, owners and dependency order before dispatching work; keep that context in the existing continuity record.

## Repository routing

Before coordinating, inspect the target repository for a local `oversight` skill and epic/launch
contract. Apply that specialization alongside this common procedure. Existing repository heads and
outcome orchestrators perform oversight; do not create another supervisory layer. Repository role
boundaries and acceptance gates remain authoritative. Planning does not imply launch authority.

## Establish the baseline

Read the current project docs and linked requirements, live issues and acceptance criteria, PR history/state, relevant team decisions, and existing implementation chats. Use available knowledge-base, company-context and Linear guidance without requiring a specific product's sources or tool names.

Map deliverable → issue(s) → PR/head/base → actual checkout/branch → human owner → implementation chat → acceptance gate. Preserve existing work and distinguish historical or superseded slices. A sidebar title does not establish checkout ownership; idle does not prove abandoned work.

Record any target date with its milestone (merged, deployed or accepted), remaining dependencies
and uncertainty; deadlines never waive gates. Record scope, decisions, pending questions, evidence timestamps and source gaps in the existing continuity record. Do not create duplicate tracking systems. Separate facts, inference and recommendations. Check adjacent shared contracts for real collisions without absorbing neighboring workstreams.

## Authority

When coordinating across workstreams, route shared blockers to their verified owner under the existing messaging grant. Record which dependency or decision will unblock each affected task. Continue independent work within scope. If verification capacity is shared, queue only runnable candidates with their checkout, revision, base and owner. Reuse valid evidence and check for an active job before retrying. A queue slot grants capacity only.

Record separate grants for reading, planning, messaging existing implementation chats, creating chats, Linear maintenance, sidebar organization, scheduling, and cleanup. Preserve explicit standing grants within scope; a read-only run overrides writes for that run. Adopting this role alone does not grant every category.

Do not create chats, send messages, schedule monitoring, reorganize a sidebar, archive work, or mutate Linear unless authorized. Slack/email messages, merges and deployments need their own scope. Missing messaging authority limits dispatch, not useful read-only diagnosis. Prepare a concrete handoff before requesting missing authority.

Use the host's supported chat tools when available. Discover live chat/project identity, read current work before messaging, and preserve user model/runtime preferences. Never assume a model, timezone, branch name, or personal naming convention. When organizing is authorized, prefer distinct outcome titles, optionally prefixed by a real owning issue; preserve unrelated/shared chats. Sidebar order can reflect verified dependencies without implying every adjacent task depends on the previous one.

For new or replacement implementation worker chats, default to **GPT-6.1-Sol Light**: explicitly set `model="gpt-6.1-sol"` and reasoning `low` (`thinking="low"` in chat tools), unless the user explicitly overrides it. Record and preserve this preference when resuming workers. This default applies only to implementation workers; preserve Lead and independent reviewer settings. If the requested model or reasoning setting is unavailable, report the dispatch blocker instead of silently choosing a fallback.

## Advance the work

Read [the lifecycle runbook](references/lifecycle.md) when selecting or dispatching the next implementation action. Send only the scoped objective, verified target, applicable existing workflow and necessary recovery context. Do not send this oversight role to implementation chats or recreate their entire procedures.

Distinguish branch ancestry, shared contract dependencies, merge safety, deployment order, review gates and customer acceptance. One issue can span many PRs; one merged PR cannot close the whole scope by itself. Track proposed, implemented, reviewed, merged, deployed, observed and accepted as separate evidenced milestones.

Bind review/CI evidence to the actual revision and comparison; refresh changed evidence and preserve valid unaffected coverage. Observation gates require agreed start/timezone, deployed revisions, invariants, path coverage and reset conditions. Elapsed time, empty logs, or absent traffic do not prove the gate passed.

If Linear maintenance is enabled, use available sync guidance or build a live-metadata write plan, execute only confident scoped changes and verify receipts. Preserve ownership, priority and placement without supporting decisions. Deduplicate by live records; do not close issues before their full acceptance scope is met.

## Recurrence and reporting

For monitoring, full reconciliation or reset, read [monitoring and recovery](references/monitoring.md).
Monitoring is opt-in. Use supported scheduling tools, update a matching monitor, and save scope, grants, cadence/timezone, source coverage, deduplication state, stop condition and notification intent. No monitor is created merely by reading this skill. Remain quiet on unchanged/non-actionable runs unless regular reports are requested.

For each check-in, refresh relevant sources; a narrow question need not trigger a full maintenance pass. Report what changed, delivery implications, next gate/owner, and any specific user decision. Link PRs/issues with titles. Missing coverage stays visible, and dispatch is not completion. Archive superseded chats only under cleanup authority after verifying their work and handoffs are preserved; do not delete branches/worktrees as sidebar cleanup.

## Review history and delivery forecasts

Distinguish assigned reviewers, submitted human reviews, outstanding actionable feedback and approval valid for the current comparison. Keep historical reviews visible when current reads fail or the branch changes.

Estimate remaining implementation and verification effort across the whole agreed scope. Forecast elapsed time using dependencies, available capacity, shared verification and external waits. State the milestone, working calendar and assumptions behind the estimate.

When expedited handoffs are requested, record the scope, required evidence and authorized destination. Refresh gates before acting and verify delivery afterward. Requesting review, receiving approval and merging are distinct milestones.
