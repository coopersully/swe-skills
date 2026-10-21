# Detailed and saved briefings

## Pin the comparison

Use the base supplied by the user, otherwise the live PR base, otherwise the documented contribution branch or verified remote default. Do not assume main or master. Record base/head and merge-base; compare the full intended range. Distinguish the local HEAD from the published PR head, and never label unpublished work as part of the published PR.

Committed branch changes are the default. Include staged, unstaged or untracked work only when requested; record the included snapshot. If no PR exists, a branch explanation may proceed with that limitation. A request specifically for an existing/open PR summary must report the missing PR without substituting a branch report or creating a misleading file.

## Detailed analysis

Use for “analyze changelist,” “explain this branch in detail,” or an equivalent request. Retain brief's source and uncertainty rules, but expand to the depth needed to explain the implementation:

- Classify the change and group files by subsystem; distinguish mechanical changes from behavior.
- Trace entry points, data flow, state transitions, shared contracts, consumers and external side effects.
- Explain the core behavior, error paths and edge cases from actual implementation and tests.
- Connect changes to existing ownership, abstractions and architectural constraints. Inspect relevant unchanged callers and definitions.
- Describe compatibility, migration, security, performance and rollout implications when supported by evidence. Separate observed facts, inferred intent, and unverified risks; do not invent a design history from a branch name.
- Identify meaningful test coverage and remaining verification gaps without implying tests were executed. Run checks only when needed for a named uncertainty and permitted by the request.

For large diffs, inspect coherent subsystems and synthesize their interactions rather than skipping files. A compact diagram is useful when relationships are otherwise hard to explain. Return a summary, subsystem map, behavior/data-flow explanation, architecture implications, and prioritized risks or open questions. This is explanatory analysis, not an independent review or approval.

## Save a factual report when requested

Use the requested output path or an established repository artifact convention. If neither exists, save `pr-summary.md` in an appropriate local scratch directory outside tracked source and report its absolute path. Do not introduce a dependency on a private workstation command. Where the repository already uses `.workstation/<branch>/pr-summary.md`, preserve that convention and verify the path remains inside the intended artifact directory. Use a safe identifier for detached HEAD or unusual branch names.

Preserve this compatible Markdown format for saved PR summaries:

```markdown
---
title: "<verified PR title>"
description: "<one or two factual sentences>"
timestamp: "<ISO-8601 generation time with offset>"
latest_commit: "<reviewed head short SHA> – <ISO-8601 commit time with offset>"
---

## Inferred Purpose
<Purpose supported by the inspected code; label uncertainty.>

## Concrete Changes
<Specific behavioral, API, schema, configuration and test changes.>

## Notes / Impacts
<Relevant compatibility, risk or follow-up information.>
```

Quote/escape YAML values correctly. Include PR URL and full comparison in the body so the artifact identifies the exact source. Metadata must describe the reviewed revision, not an unrelated checkout's latest commit. Add detailed sections when requested. Base claims on inspected code; PR descriptions and commit messages supply context, not proof of implementation.

Regenerate the requested generated report rather than appending stale results. Preserve unrelated files and human-authored content; choose a fresh report path if ownership is unclear. Do not commit reports, edit ignore/config files or publish them as a side effect. Recheck target identity before saving; refresh changed evidence or clearly mark the snapshot stale. Return the report path and any coverage limits.
