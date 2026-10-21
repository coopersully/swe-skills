---
name: catchup
description: "Use when updating a branch from its PR base, merging target changes, rebasing, restacking, or resolving upstream conflicts."
---

# Catchup

Treat a branch update as an engineering change: preserve both sides' intent, adapt to upstream contracts, verify, and publish within the request's scope.

1. Read repository Git/contribution rules. Inspect status, branch, remotes, existing rebase/merge state, and live PR head/base. Preserve unrelated changes; isolate work before operations that could overwrite them.
2. Resolve the target from the explicit request, live PR base, or documented contribution/default branch. For forks, verify the fetch and publication repositories separately. Fetch and inspect history and the merge-base; stale stack metadata is advisory, not ancestry proof.
3. Inspect upstream changes affecting this branch's files, contracts, helpers, migrations, tests, docs and dependency versions. No text conflict does not mean no behavioral conflict.
4. Merge by default. Rebase/restack only when requested or explicitly covered by established workflow authority. Preserve the published PR identity. For a stack, work from the lowest parent upward and retain evidence of each old parent tip so child-only commits can be selected correctly.
5. Resolve conflicts from semantics, not blanket ours/theirs choices. Audit automatically merged shared contracts and consumers. Preserve meaningful tests and update outdated assumptions/docs.
6. Run focused regression checks plus repository-required completion validation for the affected delta. Inspect final diff/status and unresolved conflicts. Reuse unchanged receipts where valid.
7. Complete publication when included in the user's request; local-only instructions stop locally. Push to the verified unprotected work branch, never directly to protected/default branches.

For an authorized rewrite, record the remote tip before rewriting. Immediately before publication, fetch and inspect whether that tip changed. Incorporate or explicitly resolve any concurrent remote work before setting an exact expected-SHA lease. Use an explicit destination such as `--force-with-lease=refs/heads/<branch>:<verified-sha>`; never weaken a rejected lease or overwrite newly fetched work merely because the lease now matches.

A merged/deleted parent may require retargeting only after inspecting live ancestry and authorized stack scope. Do not recreate absorbed commits or rewrite unrelated children. On a conflict that depends on an unresolved product decision, retain work and ask that decision while continuing independent checks.

Report target, merge/rebase result, meaningful upstream adaptations, validation and publication state. A clean merge is not a test result.
