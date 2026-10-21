---
name: my-tasks
description: "Use when a developer asks for their assigned Linear issues, current work, backlog, or tasks filtered by status."
---

# My Tasks

Show the authenticated user's assigned Linear work. Resolve the current user and relevant teams from live metadata; do not assume the GitHub login or local account identifies the Linear user.

Read project tracker conventions if available. Fetch assigned issues with status/category, priority, project, cycle and relevant PR links. Paginate results. Validate an optional status filter against the team's live names/categories; if ambiguous, show the valid choices. Without a filter, exclude completed/canceled work unless requested.

Group by status, with concise issue-title links and priority. Include project/cycle only when useful; distinguish current-cycle work from backlog. Show totals only for the inspected scope. An access failure is not an empty result. This skill is read-only; requested edits need live issue identity and the user's specific write scope.
