---
name: task-context
description: "Use when scoping implementation or review and selecting the relevant repository standards, domain rules, shared owners, consumers, and tests."
---

# Task Context

Build a small evidence map before changing code or judging a design. Read repository instructions and its documentation index if present; discover equivalents rather than assuming a particular directory layout.

1. State the requested outcome, affected behavior, non-goals, and unresolved decisions. Use linked issues and current conversation for scope; do not turn adjacent work into this assignment.
2. Find governing standards and domain rules. Separate current behavior, approved requirements, and proposals. Capture the actual invariant and source, not a broad reading list.
3. Locate the canonical owner and existing implementations before adding a capability. Inspect callers, contracts, tests, and development tools. Reuse or extend established operations instead of creating parallel implementations.
4. Trace affected consumers beyond the diff, including old clients, jobs, migrations, error paths, and defaults where relevant. Choose only concerns supported by the task.
5. Identify the smallest meaningful regression/consumer checks and the repository's required completion checks. Record environmental constraints without inventing commands or claiming unavailable checks passed.
6. Update the context only when evidence changes. Reuse unchanged findings across planning, implementation, and review.

Keep a compact map: concern → governing invariant/source → owning implementation → affected consumers → verification → documentation impact. An unread source needed to judge correctness is an evidence gap.

If you ask the user to choose product behavior or compatibility, keep dependent work pending until they answer or delegate the choice. Continue independent authorized work. Urgency, silence, and a recommended answer do not settle a decision.
