---
name: bugs
description: "Use when viewing or triaging Linear bugs, regressions, defect priority, status, or linked evidence."
---

# Bugs

Discover relevant Linear teams, statuses and configured bug labels/types. Prefer explicit classification over title keywords; use keywords only as a disclosed fallback. Validate requested status filters against live metadata and exclude completed/canceled issues by default.

Paginate the chosen scope. Return issue-title links, status, priority, owner, project, source evidence, and counts by status. Sort by native priority with unprioritized work last, then age. Separate confirmed defects from unverified reports; do not infer severity or customer impact from a title alone.

A plain listing or triage question is read-only. For requested updates, resolve the exact issue and permitted fields, preserve unrelated metadata, verify live label/status/user IDs, and confirm the mutation result. Do not invent taxonomy or create duplicate defects; search existing coverage before authorized creation. Sanitize customer evidence.
