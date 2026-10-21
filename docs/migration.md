# Migration notes

This is a curated portable adaptation, not a verbatim mirror. Selection follows the requested workflows and their reusable companion skills; no usage telemetry was available to establish a measured popularity ranking.

The originals remain in place. This checkout contains the adapted copies; it does not install them into an agent host, replace project skills, or delete the source workflows. Source provenance below is historical attribution, not a runtime dependency.

## Source map

Repository sources were read from the Occupi checkout at revision `7f740b76f91f47083580b0e199086dda0dcc3b05`, under `.agents/skills/` unless specified. The local `oversight` source was read from the personal skill installation. Adaptation date: October 12, 2026.

| Source | Portable destination |
| --- | --- |
| `create-pr` | `create-pr` |
| `resolve-pr-comments`, including collector and tests | `resolve-pr-comments` |
| `catchup` | `catchup` |
| `review-pr` | `review-pr` |
| `pr-shepherd` | `pr-shepherd` |
| `brief` | `brief` |
| `occupi-knowledge-base` | `knowledge-base` |
| `docs/standards/agent-task-context.md` | `task-context` |
| `occupi-company-context` | `company-context` |
| `linear-context` | `linear-context` |
| `linear-work-sync` | `linear-work-sync` |
| `linear-janitor` | `linear-janitor` |
| `my-tasks` | `my-tasks` |
| `sprint` | `sprint` |
| `bugs` | `bugs` |
| `support` | `support` |
| `occupi-worklist` | `worklist` |
| Personal `oversight`, including lifecycle guidance | `oversight` |

Product-specific payment/accounting/integration, AWS identity, deployment, release, and company briefing publication workflows were excluded. Their operational assumptions need a separate adaptation; they are not safe generic defaults.

## Deliberate changes

- Discover repository identity, contribution branch, package manager, tests and docs instead of requiring fixed paths, `development`, a particular organization, or private scripts.
- Keep GitHub and Linear as intentional choices; discover Linear teams, IDs, workflow names, labels and placement policy. Active-cycle assignment is no longer universal.
- Default PR creation to draft and preserve explicit draft intent. Remove automatic promotion and implicit tracker sync. Existing repository conventions can supply a different lifecycle.
- Retain feedback acceptance ledgers, all GitHub feedback surfaces, original-question recovery, direct answers and final acceptance audits. Slack becomes optional; auto feedback handling enables GitHub replies but requires explicit Slack posting scope.
- Preserve explicit standing authorization and natural-language maintenance requests. Remove personal magic phrases and repeated confirmation rituals. Read-only runs override mutation grants for that run.
- Retain the distinction between current documentation, approved constraints, proposals and volatile status. Remove rental-payment domain assumptions and fixed company-briefing sources.
- Retain coordination-only oversight, scoped handoffs, deduplication and full acceptance gates. Remove fixed models, timezone, personal titles, notification cadence and inherited sidebar-write authority.
- Keep the existing paginated feedback collector and its offline tests. Test fixtures use a fictional repository. Other private execution/automation scripts were not copied; the portable skills describe their workflow directly.
- Make sibling skills optional. Bundled references/scripts remain inside their owning skill so selected folders can be installed independently.

These choices intentionally simplify the originals; the portable set does not promise every original flag, report format, deterministic scheduler, or automation behavior.

## Validation

Baseline and forward evaluation used a separate read-only agent with a different-project scenario: `Acme/widget`, base `trunk`, Python/pytest, Linear team `PLATFORM` with a custom workflow and no cycles, and no Slack integration.

| Scenario | Original portability issue | Adapted result |
| --- | --- | --- |
| Create an explicit draft | Fixed repository/base and private verification commands | Discovers target/runtime and preserves draft intent |
| Resolve a human question plus bot finding | Private workflow docs and mandatory company Slack lookup | Uses all GitHub surfaces and separate acceptance criteria; Slack optional |
| Retrieve Linear context | Unconditional active-cycle placement | Live metadata and actual team policy |
| Sync one issue served by merged and open PRs | Cycle/dependency assumptions; whole scope needed stronger emphasis | Keeps issue incomplete until every required slice is accepted |
| Retrieve domain context | Fixed product docs and domain assertions | Discovers actual source and distinguishes shipped/proposed behavior |
| Read-only oversight | Company-specific sources and personal defaults | No dispatch, edits, sidebar changes or scheduling |

Additional simulations covered worklist, janitor, catch-up and review boundaries, including partial delivery and concurrent-work-safe rewrite publication. All ten evaluated skills passed those scenarios after adaptation. The eight other skills received packaging/content checks; no claim is made that every possible agent behavior was tested.

The bundled collector's 13 offline tests cover pagination across feedback surfaces and thread replies, original-versus-latest comments, actor types, resolved-thread selection, generated-noise hints, timeouts and API errors. Structural validation covers all 18 packages, frontmatter, local links and source-project residue. No live GitHub/Linear publication, scheduling, or agent-host installation was performed.

## Research-informed deep review extension

A subsequent request added `deep-review`, bringing the catalog to 19 skills. Its coordination structure adapts the source project's `deep-review` and specialist-review contract, but the review criteria are newly written from public research and professional guidance. All four role definitions are bundled inside the skill; private review scripts, lifecycle comments and label automation were not copied.

See the [standards](../skills/deep-review/references/standards.md), [primary-source notes](../skills/deep-review/references/sources.md), and [maintainer evaluation cases](../skills/deep-review/references/evaluation.md). The earlier 18-skill validation record above describes the initial migration, not this later extension.

Deep-review evaluation used separate read-only agents applying the skill to supplied scenarios, with the four roles run serially within each evaluation. The proposal case produced scoped design findings while rejecting unsupported style/metric rules; the implemented submission case found missing tenant authorization and ambiguous-success duplicate creation; the clean-function control produced no required changes; the partial-evidence/base-drift case remained incomplete. Evaluator-discovered ambiguities around proposal completion and snippet locations were corrected and rechecked. These are behavioral simulations, not live GitHub publication or end-to-end concurrent orchestration tests. The catalog validator and skill-authoring validator pass for the resulting 19-skill catalog and new package respectively.


## Review panel and UI/UX extension

The next request added two packages, bringing the catalog to 21 skills:

| Source | Portable destination |
| --- | --- |
| Repository `.agents/skills/review-panel`, including runner and tests | `review-panel` |
| Personal `~/.codex/skills/ui-ux-design`, including references and vendored shadcn material | `ui-ux-design` |

The panel retains independent full reviews and evidence-based adjudication, with assess/apply/auto distinctions. It removes fixed model versions, personal executable paths and private workflow dependencies. User configuration now lives under the XDG configuration directory in `swe-skills/review-panel.json`. CodeRabbit is optional. The runner fetches the actual PR base repository, snapshots the full comparison, checks base/head drift even without CodeRabbit, validates findings artifacts, preserves partial launch failures, and shares a bounded collection deadline across subprocess calls. Unknown process state remains pending. The included fallback contract permits installation without `review-pr`.

The UI/UX adaptation removes personal defaults while preserving the source skill's detailed shadcn, Tailwind, copy, accessibility, design-principles and compatibility guidance. Existing project design systems and installed versions take precedence. Review-only and design-only requests do not authorize implementation or dependency installation. Vendored upstream files and license are unchanged; the recorded source dates describe a pinned snapshot, not a fresh API compatibility claim.

Independent read-only evaluation covered assess-only, explicit apply/auto, missing CLI, same-head base drift, a standalone panel installation, non-shadcn UI projects, and small copy-only changes. Evaluation exposed a collection-timeout problem, which was corrected with shared deadlines and pending status for unavailable process checks. The panel's 27 offline tests cover configuration, command construction, process state, bot classification, artifact validation, stale comparisons, dirty checkouts and timeout budgets. The existing feedback collector retains its 13 passing offline tests. Catalog validation covers all 21 packages; both new packages pass skill-authoring validation. UI vendor content was compared byte-for-byte with the source package. No live reviewer model calls, GitHub publication, UI application rendering or agent-host installation were performed.
