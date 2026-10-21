# Batch PR maintenance

Use this mode for multiple PRs. The parent owns discovery and reconciliation; each worker performs the single-PR maintenance workflow in SKILL.md exactly once. A batch request does not create a recurring monitor.

## Discover the intended set

Default to the current repository and authenticated user's open PRs unless the request supplies a different author, explicit PR list, repository, organization or cross-repository scope. Resolve identities from live evidence. Include drafts unless the user restricts the set to ready-for-review work. Preserve explicit exclusions.

Paginate the full requested set through GitHub tools or CLI; a fixed result limit is not proof of completeness. Deduplicate by repository and PR identity. Record title/link, head/base, draft state and current owner activity. Report inaccessible repositories or truncated discovery as coverage gaps, not an empty queue.

## Assign one PR per worker

Use internal implementation workers when available and permitted by the host. This batch workflow requests internal delegation, not creation of user-facing chats. Respect a user restriction against delegation; use serial execution when delegation is unavailable or prohibited and disclose it.

Before writable dispatch, allocate or verify a distinct checkout/worktree for each PR. Workers must not switch branches in a shared checkout. Reuse suitable existing isolated worktrees without resetting files or disrupting active owners. If another owner is already repairing a PR, observe or defer it rather than launching competing work. If isolation cannot be established, serialize safe work or report the affected PR blocked.

Give each worker:

- The verified repository, PR title/URL, head/base and assigned checkout.
- Ownership of only that PR; other workers may be active, so preserve unrelated edits.
- The single-PR pr-shepherd workflow, repository instructions and any known dependencies.
- The caller's exact permissions and restrictions, including dry-run, replies, tracker writes and publication scope. Delegation cannot expand them.
- A return contract: outcome, comparison, repairs, commits/publication, checks, remaining gates and blockers, plus any existing record path.

Use bounded batches within actual host capacity and repository/rate-limit constraints; do not assume a fixed worker count. Serialize dependent PRs when a shared contract or publication order requires it. A dry-run worker performs no repairs, pushes or external writes. Never grant merges or approvals merely because the batch is called shepherding.

## Reconcile and finish

Track every discovered PR as assigned, completed, skipped, deferred, blocked or failed, with a reason. Wait for dispatched workers and collect their results; a launched worker is not a completed pass. Inspect partial work before retrying failed dispatches. Do not redo completed worker investigation or refresh unrelated suites.

Resolve contradictory reports and surface shared CI/infrastructure blockers once. Return scope and discovery coverage, then one row per PR with title/link, result, actions/publication, verification, remaining owner/gate and blocker. Preserve clean versus awaiting CI/human review versus blocked distinctions. Stop after the bounded batch; schedule repetition only when requested through supported scheduling tools.
