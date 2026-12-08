---
name: claim-branch
description: Take ownership of an existing Git branch across worktrees or locate its current owner for inspection.
---

# Claim branch

Resolve the requested branch and repository. Use `git worktree list --porcelain`, then inspect status, HEAD, tracking state and local-only commits in the actual owner and intended destination. A clean invoking directory says little about a branch checked out elsewhere.

For inspection, work in the owning checkout. For an explicit takeover, attach the branch to the requested destination (by default the current task checkout). Preserve dirty files, untracked work and unique commits in both places. Coordinate with any active owner before moving their checkout. If ownership is clear and the old checkout is clean, detach it at its current commit before switching the destination. If switching fails, restore the original attachment when safe and report the actual state.

Verify the branch, commit, checkout path and status after transfer. Report any local-only work and where it lives.
