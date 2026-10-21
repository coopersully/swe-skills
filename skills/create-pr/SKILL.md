---
name: create-pr
description: "Use when preparing, publishing, opening, or updating a GitHub pull request from local changes."
---

# Create PR

Publish a coherent, reviewable change with an accurate description and verification evidence.
Read repository instructions, contribution guidance, PR templates, and relevant current docs first.
Repository-specific publishing rules override the defaults here.

## Scope and identity

- Inspect Git status, remotes, branch, staged/unstaged/untracked changes, and existing PRs. Preserve unrelated work; stage explicit paths in mixed checkouts.
- Resolve the target from the user's request, an existing PR's live base, or the repository's documented contribution branch/default branch, in that order. A stack parent is a valid target. Never assume a branch named development exists.
- Verify repository, head repository/branch, base, and publication remote, including forks. An authentication error is not evidence that no PR exists. Reuse the matching open PR rather than creating a duplicate.
- Fetch the intended base and inspect the merge-base comparison. No catch-up is required solely because the base advanced. Preserve published branch identity; follow local conventions for new branches.
- Move work off protected/default branches before publication. Do not bypass hooks or protections. A creation request does not authorize merging, deploying, requesting reviewers, or sending chat messages.

## Prepare and publish

Default to a draft. Honor an explicit non-draft request once its required validation passes, and honor keep-draft instructions. Do not silently promote an existing draft or demote an existing non-draft PR.

1. Inspect the full change and actual consumers of changed contracts. Reuse existing helpers and update the current docs that describe changed behavior. Record known scope or evidence gaps.
2. Run whitespace checks and the repository's required validation for this change. Use focused tests while repairing; run broad required checks once findings converge. Reuse unchanged evidence with its tested revision and inputs. Never label skipped tests as passed.
3. Write a descriptive title and body following the repository template. Otherwise include the problem, resulting behavior, meaningful implementation details, linked issues, validation, and remaining risks. For stacks, explain base and dependencies. Do not invent issue keys or closing relationships; one PR may satisfy only part of an issue.
4. Commit and push only the intended change to the verified work branch. Check hook modifications and final status. Keep the body in a literal temporary Markdown file and pass it through `gh pr create --body-file` or a supported API, using the discovered repository/head/base. Follow any repository-specific creation wrapper.
5. Verify the returned URL, head/base, and draft state. Attach the PR to the chat when the host supports it. Report pending CI separately from local verification.

If the user requests an early draft before tests finish, publish with pending evidence stated, then continue the authorized validation. Local-only/no-push instructions mean prepare the reviewable change and description without publishing.

Linear remains read-only unless the user authorized tracker updates. Discover live workflow metadata before any authorized sync. Labels and non-draft state may trigger repository automation; inspect local conventions and apply only requested or required metadata, without inferring permission to notify reviewers.

## Completion

Return the PR link with its title, state, validation results and remaining blockers. A draft URL is not proof of readiness; a non-draft PR is not proof of passing CI, human approval, merge, or deployment. Never promise background continuation without an actual authorized continuation mechanism.
