# Implementation lifecycle

Maintain the actual stage separately from waiting/blocked conditions. Use the owning repository's workflows when available; otherwise send one outcome-based handoff. Never invent flags or silently grant autonomous posting.

| Evidence | Next step within existing dispatch authority |
| --- | --- |
| Equivalent work already active | Observe; no duplicate or competing instruction |
| Scope or prerequisite contract unresolved | Research or obtain the specific decision |
| Stable prerequisite now available and blocks work | Ask the owner to update/catch up and verify consumers |
| Actionable feedback or unanswered reviewer question | Route through author-side feedback resolution |
| Implementation complete without required review/verification | Invoke the owning review/verification workflow |
| Verified change needs a requested PR | Invoke the repository's creation workflow |
| Current head is reviewed and verified | Track human review, merge and release gates |
| Merged but acceptance remains | Track the explicit deployment/observation gates |
| Full acceptance scope satisfied | Report completion; perform only authorized cleanup |

Before dispatch, inspect the chat's current work and last instruction. Send one bounded handoff per owner, with PR/branch identity when ambiguous. It may chain already-authorized dependent steps with explicit continuation predicates, stop conditions and per-step receipts; after interruption resume only unfinished applicable steps. Do not interrupt related active work unless deliberate steering is authorized. A tool/task error is not a code failure; inspect partial work before retrying. Never restart completed review on unchanged evidence merely to show activity.

Track dispatch by target, action, head/base, source feedback content, delivery result and observed outcome. Counts alone miss edited questions and follow-ups. Retain actionable findings even if a thread became resolved. On new findings, inspect potentially affected consumers in nearby slices; classify affected, covered, not applicable, or unknown. Prefer one shared-owner repair followed by consumer verification over duplicate fixes. Cross-PR follow-up requires its own scoped messaging authority and does not replace the destination's review.

Base advancement alone is not a catch-up trigger. Examine affected contracts and the next gate; batch ordinary drift at integration boundaries. Do not chase an unstable parent commit-by-commit. Follow explicit catch-up requests and actual repository freshness requirements.

For each blocker, keep cause, affected gate, first observed time, latest evidence, responsible owner, attempted recovery, and the condition permitting another attempt. Preserve unresolved decisions without asking the same question each run. Retry when new evidence changes the recovery path, not merely because the clock advanced. Report material changes in deadline impact without inventing estimates.

Keep unassessed cross-workstream review findings in the existing continuity record with owner, age,
affected consumer and next trigger. Advance immediate handoff blockers first, then oldest unassessed
concerns; group related findings against their shared consumer. Unknown applicability blocks only
the affected readiness claim. Source silence does not erase this pending work.
