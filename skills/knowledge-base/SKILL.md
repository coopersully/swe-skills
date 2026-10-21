---
name: knowledge-base
description: "Use when retrieving engineering or product context from repository docs, or updating durable documentation after a behavior change."
---

# Knowledge Base

Use current repository documentation for durable product and engineering context. Discover the project's README, documentation index, architecture guides, domain docs, and nearest layer README; no particular path or framework is required.

## Retrieve progressively

Start with the decision the task needs to make. Find the owning current document, extract the applicable invariant, then trace the implementation and relevant consumers/tests. Read only affected domains. Code names and familiar architecture patterns do not establish product rules.

Distinguish implemented behavior, approved constraints, active proposals, and historical plans. A newer proposal does not prove shipped behavior; a historical design remains historical unless current evidence establishes its adoption. Record conflicts rather than silently picking the convenient source. Current code establishes implementation, while approved requirements establish intended behavior; discrepancies can be defects or stale documentation.

## Keep one owner per kind of information

| Information | Preferred home |
| --- | --- |
| Verified behavior, ownership, contracts, integration quirks | Current repository docs with code/tests |
| Durable approved constraint or target boundary | Current standard or decision record |
| Open design or changing proposal | The project's established proposal/decision system |
| Work status, assignees, cycles, PR state | Linear and GitHub live records |
| Conversation and clarification | Original team discussion |

Before documenting a claim, ask whether it could become false next week without a code change. If yes, retain a pointer to the operational source rather than duplicating volatile status in domain docs. Do not create a second company-memory store.

## Update when behavior changes

Update the nearest current document in the same change when a future engineer would otherwise misunderstand behavior, source-of-truth rules, data ownership, failure/retry semantics, rollout boundaries, or supported integrations. Preserve one canonical owner and link from indexes when discoverability needs it. Follow the repository's doc placement conventions.

Do not promote target designs to present-tense behavior until implementation and verification support that claim. Keep ordinary rollout progress in its live tracker. External document edits require their own task scope.

Return the governing rules, source links, current/proposed distinctions, contradictions, and documentation changes or coverage gaps. A list of unread links is not context or review evidence.
