---
name: linear-context
description: "Use when reading or updating Linear issues, projects, cycles, initiatives, labels, statuses, comments, or PR links."
---

# Linear Context

Use Linear as the work graph. Read local tracker conventions if present, then resolve live metadata for the intended workspace and team. No team key, status name, label, cycle, or identifier is portable across installations.

- Resolve authenticated user, teams, workflow states/categories, projects, labels, and relevant cycles with available Linear tools before filtering or writing. Discover tool schemas; do not assume a connector method name.
- Prefer explicit issue URLs/keys and existing PR links. Search likely matches before creating anything. Shared words alone do not prove two issues represent the same work.
- Read scope, acceptance criteria, dependencies, comments, and archival state. Archived issues may still display an active status.
- Default context requests to reads. Mutations require user-requested writes or an existing scoped grant; preserve that grant without unnecessary reconfirmation. A scheduling request alone is not a tracker write grant.
- Preserve existing owners, priorities, cycles, projects, and labels unless a requested or evidence-backed correction covers that field. Do not force code-backed work into a cycle unless the workspace actually requires it. No active cycle is a placement gap only when cycle placement is required.
- Keep human ownership unless the user explicitly chooses another assignee. Verify identity mappings across GitHub, Slack, and Linear rather than guessing from a display name.
- Completion is defined by the issue's acceptance scope. One merged PR does not complete multi-PR work or prove deployment. Blocked/canceled/deferred states need explicit resolution evidence before normal activity can advance them.
- Paginate the relevant result set or state the coverage limit. Missing access is not “no issues.”

Before writes, prepare a compact plan with issue ID/title, evidence, changed fields, confidence, and any comment text. Re-read mutable fields and source evidence, apply only confident in-scope changes, verify results, and record a sanitized audit in the project's scratch location or session record. Do not copy secrets, customer payloads, or private transcripts.

Use concise progress comments for material outcomes or decisions, not one receipt per field. Deduplicate against live history; a lost local audit must not cause duplicate comments or issues. Reference issue keys with titles and links.

If specialized sync or janitor skills are available, use them for those workflows; otherwise apply these rules directly. Context retrieval itself never implies creation or synchronization.
