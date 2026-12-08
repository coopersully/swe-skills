---
name: split-to-prs
description: Split a branch or mixed working tree into independently reviewable pull requests.
---

# Split to prs

Inventory the full diff against the intended contribution branch or stack parent, including staged, unstaged and untracked files. Group changes by independently verifiable behavior, ownership and real dependencies. Propose titles, contents and bases. Use independent branches for independent changes and stack consumers on their prerequisites.

Before redistributing work, agree the split with the user or follow an already approved plan. Preserve a recoverable snapshot covering local commits and every affected working-tree file, including untracked files. Verify recovery coverage before moving changes.

Build each slice from its intended base using explicit paths or hunks. Verify each slice in isolation and compare their combined result to the original inventory. Publish through the project's normal workflow when authorized. Report titled PR links, dependency order and any residual changes with their location.
