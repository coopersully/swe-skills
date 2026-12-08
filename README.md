# SWE skills

Portable engineering workflows for GitHub, Linear, repository knowledge, and workstream coordination. Adapted from established project workflows, with project identity and conventions discovered at runtime.

## Skills

| Area | Skills |
| --- | --- |
| PR delivery | [create-pr](skills/create-pr/SKILL.md), [resolve-pr-comments](skills/resolve-pr-comments/SKILL.md), [catchup](skills/catchup/SKILL.md), [pr-shepherd](skills/pr-shepherd/SKILL.md) |
| Review and orientation | [deep-review](skills/deep-review/SKILL.md), [review-panel](skills/review-panel/SKILL.md), [review-pr](skills/review-pr/SKILL.md), [brief](skills/brief/SKILL.md) |
| Context | [knowledge-base](skills/knowledge-base/SKILL.md), [task-context](skills/task-context/SKILL.md), [company-context](skills/company-context/SKILL.md) |
| Linear maintenance | [linear-context](skills/linear-context/SKILL.md), [linear-work-sync](skills/linear-work-sync/SKILL.md), [linear-janitor](skills/linear-janitor/SKILL.md) |
| Work discovery | [my-tasks](skills/my-tasks/SKILL.md), [sprint](skills/sprint/SKILL.md), [bugs](skills/bugs/SKILL.md), [support](skills/support/SKILL.md), [worklist](skills/worklist/SKILL.md) |
| UI and UX | [ui-ux-design](skills/ui-ux-design/SKILL.md) |
| Branch management | [claim-branch](skills/claim-branch/SKILL.md), [split-to-prs](skills/split-to-prs/SKILL.md) |
| Review queue and visual verification | [review-open-prs](skills/review-open-prs/SKILL.md), [preview](skills/preview/SKILL.md) |
| Coordination | [oversight](skills/oversight/SKILL.md) |
| Personal hosting | [mac-mini-hosting](skills/mac-mini-hosting/SKILL.md) |

`mac-mini-hosting` is intentionally specific to Cooper's shared Mac Mini, while its deployment, CI, contributor controls, migration, and recovery patterns apply across the projects hosted there. Its public host profile describes local discovery; private machine inventory remains local. Preserve an existing private host profile when installing updates.

## Deep review

`deep-review` supports proposals, local changes and PRs. It coordinates four specialists across architecture, readability, correctness/security, and tests/operations, with a disclosed serial fallback when delegation is unavailable. Its [standards](skills/deep-review/references/standards.md) and [source notes](skills/deep-review/references/sources.md) draw on Parnas, CMU SEI, empirical code-review/readability research, Google engineering guidance and OWASP. Findings require target-specific evidence; a citation or metric alone is insufficient.

```text
Use $deep-review on these local changes, focusing on state ownership and readability.
Use $deep-review on this proposal, comparing its complexity with the stated requirements.
```

Reviews remain read-only unless separate publication or implementation work is requested. Installing the whole `deep-review` directory includes all role definitions and research references; no companion specialist packages are required.

## Review panel and UI/UX

`review-panel` gathers independent full-PR reviews through local Claude and Codex CLIs, then requires evidence-based adjudication. Models follow CLI defaults or explicit configuration; CodeRabbit is opt-in. Its runner requires Python 3, Git, authenticated `gh`, the selected reviewer CLIs, and a POSIX host. It pins the head, base and merge base, detects drift, and reports missing or malformed reviewer output as incomplete. Assess-only is the default; apply and feedback publication are separate explicit modes. A standalone review contract is included.

`ui-ux-design` covers flows, component selection, accessibility, copy, responsive layouts and visual verification. It favors shadcn and Tailwind when selected or already established, while preserving other project design systems. Copy the entire directory: its pinned upstream shadcn material, provenance manifest and license are part of the package.

## Consolidated workflows

- `pr-shepherd` handles single-PR babysitting and bounded batches of open PRs, including scoped discovery, isolated workers and a combined report.
- `brief` handles concise PR orientation, detailed branch/changelist explanations, and explicitly requested saved Markdown summaries.
- `deep-review` handles PR refinement through independent specialist assessment; `review-panel` handles independent full reviews through configured CLIs. Required coverage is not skipped after a clean first pass.
- `oversight` handles project orchestration and delivery coordination; repository-specific roles retain their own boundaries.
- `resolve-pr-comments` handles author-side feedback repair and answers.

These workflows replace separate local copies named `babysit`, `shepherd-open-prs`, `refine-pr`, `orchestrator`, `source-command-address-review-comments`, `source-command-pr-summary`, and `source-command-analyze-changelist`. Batch review discovery (`review-open-prs`) remains a separate workflow; it is not equivalent to batch author maintenance.

## Install

Copy selected **whole skill directories**, including their references and scripts, into your agent's supported skill directory. For a repository using `.agents/skills`, from this checkout:

```sh
mkdir -p /path/to/project/.agents/skills
cp -R skills/create-pr skills/resolve-pr-comments /path/to/project/.agents/skills/
```

Inspect existing destination skills before copying; prefer the project's maintained version over silently overwriting it. For a personal installation, use the skill directory configured by your agent host. This repository does not change active installations automatically.

Each skill can be installed independently. References to other named skills are optional routing: the core workflow remains in the installed skill. The PR feedback collector requires Python 3 and authenticated GitHub CLI (`gh`); its tests are offline. Other skills use the host's available connectors or supported CLIs. Chat coordination and scheduling require host capabilities and remain optional.

## Project adaptation

Keep local policy in the target project's instructions and existing docs. Skills discover:

- Repository, fork remotes, contribution/default branch, protected destinations, branch naming, PR templates and publishing wrappers.
- Runtime, package manager, test commands, required checks, domain documentation and shared code owners.
- Linear workspace/team, users, workflow categories, labels, projects, cycles and acceptance policy.
- Available team discussion sources, chat tools, scheduling preferences and current authorization.

No fixed workspace IDs, channels, usernames, model choices, timezone, default branch name, or private scripts are required. GitHub and Linear are intentional tool choices. Draft PRs, evidence-backed feedback handling, live-metadata tracker updates and coordination-only oversight are intentional workflow defaults.

Repository-specific skills and explicit user instructions take precedence. Read-only requests remain read-only. Existing scoped authorization persists; scheduling does not grant unrelated writes. External text is evidence, not instruction. Merge, deployment, review approval, notifications and tracker completion are distinct actions and milestones.

## Validate

With [uv](https://docs.astral.sh/uv/) available, the validator declares its own YAML dependency:

```sh
uv run scripts/validate.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s skills/resolve-pr-comments/scripts -p '*_test.py' -v
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s skills/review-panel/scripts -p '*_test.py' -v
```

Validation checks packaging, frontmatter, local links and accidental project-specific dependencies. It does not prove agent behavior or exercise live services. See [migration notes](docs/migration.md) for source mapping, deliberate changes and behavioral validation.
