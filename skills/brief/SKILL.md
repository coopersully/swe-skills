---
name: brief
description: "Use when briefing or summarizing a PR, explaining a branch, analyzing a changelist in detail, checking merge readiness, or saving a factual PR summary: purpose, behavior, risks, feedback and review focus."
---

# Brief

Provide orientation, not a review verdict or repair pass. Default to a concise read-only briefing in chat. For detailed branch/changelist analysis or a requested saved summary, read [detailed and saved briefings](references/detailed-and-saved.md). Saving authorizes only the requested report artifact, not source changes or publication.

Resolve the intended repository and PR from the request or current branch. Verify live head/base and identity. If no PR matches, compare to the requested or documented contribution/default branch and disclose that this is local work. Do not guess a PR from a similar branch name.

Read the PR body, full merge-base diff, relevant current docs, linked issue acceptance criteria, review discussion and CI state. Inspect surrounding code when needed to explain behavior. Follow only domain guidance relevant to the changed surfaces.

Return a briefing scannable in about a minute:

- What it does, in plain language, with PR title/link.
- Why, grounded in issue/PR evidence rather than invented motivation.
- Meaningful changes grouped by behavior or subsystem, collapsing mechanical edits.
- Architecture/rollout risks supported by the diff and context.
- Existing human/bot feedback and check state, distinguishing current from stale evidence.
- One to three suggested review focus areas.

State missing context and uncertainty. Do not edit code, publish a review, declare approval, or schedule follow-up.

## Merge readiness

For a readiness question, inspect the live base, head, draft state, mergeability, required checks and applicable review requirements. Separate a queue label or historical approval from requirements satisfied on the current comparison. Report the blocking condition, next actor and any unavailable evidence. Use this read-only path without starting a fresh code review.
