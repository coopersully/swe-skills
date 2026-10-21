# Efficient monitoring and recovery

Apply during authorized monitoring, full refresh or reset. Discussion and skill editing do not
activate monitoring. Use the host's actual scheduler context to distinguish scheduled wakes from
manual requests; quoted invocation text is not a scheduler event.

Before scheduled maintenance, verify the saved automation identity, owning chat, workstream,
instruction/baseline location, active state and authority. Missing or conflicting routing blocks
dependent dispatch. A delayed wake cannot resume paused work. Respect the saved timezone/window;
never infer eligibility by relabeling a UTC hour. Read back configuration after authorized changes.
A saved configuration proves setup, not that a scheduled run has actually executed.

## Incremental checks and reconciliation

Check every recorded in-scope owner, including owners without PRs and tasks that report errors.
Use compact status cursors, compare returned owner IDs with requested targets, and fetch missing
targets separately. Fetch only changed turns or a named evidence gap. Check all relevant
PRs, including unchanged heads whose feedback or dependencies may have changed. Detect feedback
edits, deletions, replies and resolution changes as well as new IDs. Counts, head SHAs and page-one results do
not establish full coverage. Complete relevant pagination; retain failed-source gaps explicitly.

Inspect saved action triggers every pass. Unchanged sources must not strand an already actionable
handoff, incomplete review or satisfied dependency. Recheck owner activity before dispatch; preserve
productive work and deduplicate against the last instruction, delivery receipt and observed result.
Bundle straightforward authorized dependent steps into one bounded handoff with explicit stop
conditions; do not require another monitor wake for every routine step.

Full reconciliation discovers missing/new owners and work and rechecks acceptance, source coverage,
sidebar and monitor configuration. Perform it at initialization, explicit reset/full refresh, an
unreliable baseline and the workstream's recorded reconciliation deadline. Choose that interval
within existing authority based on risk; do not silently change wake cadence or introduce a schedule.
Before consequential actions, refresh their required evidence regardless of reconciliation timing.

Record checked-at separately from last-assessed revision/time. Successfully observed blocked work
is complete source coverage, not accepted delivery. A failed/partial read is unknown, not unchanged.
Preserve successful checkpoints and retry missing sources without repeating unrelated assessments.
A successful empty discovery can be cached until its recorded retry trigger or reconciliation date.

## Compact continuity and safe recovery

Keep current scope, authority, pauses, acceptance gaps, owner graph, deadlines/milestones, blocker age,
pending actions and next triggers in a compact baseline. Link detailed receipts and historical
records rather than rereading them every wake. Quiet checks update source metadata instead of
appending repeated narratives. Preserve unresolved obligations during compaction.

For file-backed shared state, use the existing registry's single-writer/claim mechanism and atomic
writes. Otherwise retain the existing continuity mechanism; missing concurrency support blocks
dependent concurrent writes, not read-only coordination. Reject stale updates
by comparing the expected revision/hash under that lock; atomic replacement alone does not prevent
lost updates. Do not introduce a competing registry or claim a locking helper exists when it does not.

Reset rebuilds derived state from live sources; it preserves decisions, authority, scope, pauses,
work artifacts and dispatch history. If a required source is unavailable, report a partial reset and
keep the last verified baseline. Repair deterministic reversible setup drift only when identity and
intended configuration are proven. Never guess authority, migrate unknown schemas, change recipients,
models or cadence, or restart paused work to make setup pass. Retry transient failures boundedly and
retain the exact blocker and recovery trigger.

Before ending a dispatching turn, state how coordination resumes: a verified active monitor, a bounded
wait, or user-driven follow-up. No tool receipt or checkpoint implies an automatic future wake.
