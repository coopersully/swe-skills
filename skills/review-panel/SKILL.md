---
name: review-panel
description: "Use when the author wants independent full reviews of a PR from multiple models or CLI harnesses, followed by evidence-based adjudication and optional scoped repairs."
---

# Review Panel

Run from the author's working context. Each configured reviewer independently reviews the full PR; the coordinator then checks every finding against implementation context and accepted decisions. Unlike `deep-review`, which splits specialist responsibilities, this panel compares independent full reviews. Agreement is a signal to investigate, not a vote that establishes correctness.

## Modes

Default to assessment: no source edits, commits, pushes, replies or thread resolutions. Reviewers write only scratch reports. A request for the panel authorizes its internal reviewer processes; do not create user-facing chats or install missing CLIs as a side effect.

- `--preset=<name>` selects a configured panel.
- `--reviewers=<harness:model[:label],...>` replaces the preset. Translate to repeated runner `--reviewer` arguments. Harness is `claude` or `codex`; model names come from the user's available configuration, not this skill's assumptions.
- `--coderabbit` includes a bounded wait and collection of an existing CodeRabbit review. Bot participation is opt-in; `--no-coderabbit` explicitly excludes it. Reject both together.
- `--apply` permits supported repairs, relevant verification, commit and normal publication to the PR head. It does not authorize replies or resolutions.
- `--auto` / `--autonomous` adds authorized GitHub source-thread replies and eligible resolutions after verified publication. Slack still requires an explicit posting destination. Panel-only findings stay in the local report.
- `--post=github|slack|all|none` selects source-feedback reply destinations under auto; bare `--post` means GitHub. An explicit `none` suppresses replies. Reject posting flags outside auto rather than silently enabling writes.
- `--dry-run` overrides write modes; reviewer processes and temporary artifacts still run, but no source or external changes occur. It is not a free preview of model usage. Use the runner's `--help` for command syntax inspection without starting models.

Reject unknown or contradictory flags. Natural-language restrictions and existing scoped authority take precedence. No mode authorizes approval, merge, deployment, reviewer assignment, unrelated tracker edits or history rewrites.

## Portable configuration

The bundled `config.json` defaults to one Claude CLI and one Codex CLI reviewer, inheriting each CLI's configured model/effort. It imposes no model version or provider subscription. Explicit model/effort fields are optional. Distinct harnesses do not prove distinct underlying models; report the actual model when verifiable, otherwise “CLI default; model unverified.” Never silently replace an unavailable requested reviewer with another model.

User overrides live in `$XDG_CONFIG_HOME/swe-skills/review-panel.json`, or `~/.config/swe-skills/review-panel.json`. Presets merge by name. `REVIEW_PANEL_PRESET` overrides the default; an explicit preset wins. `REVIEW_PANEL_CLAUDE_BIN` and `REVIEW_PANEL_CODEX_BIN` select installed binaries; otherwise use normal CLI/PATH discovery. Labels must be unique safe filenames.

```json
{
  "defaultPreset": "local-defaults",
  "presets": {
    "local-defaults": [
      {"label": "claude", "harness": "claude"},
      {"label": "codex", "harness": "codex"}
    ]
  }
}
```

The runner requires Python 3, Git, authenticated `gh`, configured reviewer CLIs, and a POSIX environment with `/bin/sh` and `ps`. Check installed CLI help when flags differ; do not bypass permission controls to make a reviewer run. Claude uses restricted read tools and `dontAsk`; Codex uses its read-only sandbox. Existing host policies still apply. These modes do not certify arbitrary installed hooks or connectors as side-effect-free: reviewers must follow the explicit no-write contract, and locally enabled integrations must respect that scope.

## 1. Establish a stable comparison

Verify the intended open PR and matching clean local checkout. Preserve dirty/unpublished work; use a suitable isolated checkout when needed. A read-only assessment does not authorize pushing unpushed commits. Never promote a draft merely to trigger a bot.

The runner fetches the actual base repository from the PR URL, including fork/enterprise cases, rather than assuming `origin` owns the base. It pins head, base and merge-base, snapshots a local diff, and rejects drift during capture. Do not change the checkout or candidate while reviewers run. Use an isolated checkout if another author needs to keep editing concurrently.

## 2. Launch and wait

```sh
python3 <skill-dir>/scripts/review_panel.py start --pr <verified-pr-url>
python3 <skill-dir>/scripts/review_panel.py wait --run <returned-run-directory> --max-wait 30
```

Optional `start` arguments: `--preset`, repeated `--reviewer`, `--review-skill`, `--timeout-minutes`, and `--output-dir`. The last chooses a scratch parent; default runs use an isolated OS temporary directory outside the candidate. Reports may contain private code; keep them local and do not commit them.

Review contract discovery prefers the target repository's `.agents/skills` or `.claude/skills`, then an installed sibling `review-pr`, then this package's [standalone contract](references/reviewer.md). An explicit path is supported. Reviewers receive raw target facts, not other models' findings or bot conclusions. They cannot execute tests or spawn more reviewers; the coordinator owns necessary checks.

`wait` accepts `--coderabbit` only when requested. Use bounded calls up to 60 seconds, with progress updates between calls. Subprocesses share the call deadline; exhausted checks are unverified rather than silently extended. `--max-wait 0` requests one snapshot with a 30-second I/O budget and no polling. The configured reviewer timeout is enforced when `wait` observes it; `start` does not create an unattended timeout service. Remain responsible for collecting the run. Do not end the turn claiming background completion will arrive without an actual supported continuation.

Exit `3` means work remains; exit `0` means all processes/bot waits are terminal, **not** that coverage passed. Inspect `reviewerArtifactsComplete`, each reviewer state, `currentComparisonVerified`, and `comparisonChanged`. Malformed structured output, launch failure, timeout or inaccessible comparison leaves coverage incomplete. Preserve usable results and report a precise recovery. No automatic infinite retries.

## 3. Collect all evidence

Read successful reports in full, including coverage gaps, and validate their `panel-findings` arrays. An empty array plus missing sources is not a clean review. Recheck relevant claims from failed/stopped partial reports manually before retaining them; never discard an actionable concern solely because its reviewer did not finish.

For opted-in CodeRabbit, distinguish current-head completion, unverified review signal, skipped, failed, not started and unavailable. The runner's status classification is a collection hint; inspect timestamps/commit associations and actual contents. Bot absence or a draft PR does not establish any particular trigger configuration. Do not post a bot trigger unless requested.

Collect actionable bot feedback across inline threads, conversation comments and review summaries with pagination, using available GitHub tools or an installed feedback collector. Noise hints and walkthrough headings must not hide embedded findings. Read human questions separately and retain them for author-side resolution. Missing bot access blocks only claims depending on that evidence.

## 4. Adjudicate

Cluster by root cause while retaining every source and distinct consumer effect. Maintain a ledger with reviewed/current comparison, finding, severity, evidence, ruling, acceptance condition, verification and publication status.

| Ruling | Evidence required |
| --- | --- |
| `agree` | Current code demonstrates the issue and the proposed correction fits |
| `agree-modified` | Issue is real, but correction needs a different scope or mechanism |
| `disagree` | Concrete counter-evidence refutes applicability or consequence |
| `already-handled` | Current implementation and relevant verification satisfy it |
| `pre-existing` | Not introduced/worsened by, or necessary to safely complete, this change |
| `needs-decision` | Unresolved product, scope or compatibility choice |

Guard against defending code simply because you wrote it. “Intentional” is not a rebuttal. Do not discount a single-reviewer finding or count several duplicate findings as independent proof. Respect explicit human decisions without rewriting evidence. Keep uncertain claims and coverage gaps visible; do not force them into `disagree`.

Check the live head **and base** even without bot participation. Changed revisions require assessing the affected delta before carrying rulings forward; preserve valid unaffected evidence. A failed required reviewer means reduced panel coverage, not a clean completed panel. Report `review_incomplete` for unmet required coverage or unverified current comparison.

## 5. Apply only when authorized

Complete `agree`/`agree-modified` repairs within the PR scope, update relevant docs, and run focused plus repository-required verification. Leave decision-dependent work pending. Inspect the final candidate and publish only to the verified unprotected work branch. Reassess affected rulings after edits; do not claim the original reviewers examined the new revision.

For auto source-thread handling, use `resolve-pr-comments` when installed, explicitly carrying permissions and the ledger. Otherwise apply its core contract: answer human questions at their source, verify acceptance conditions against published code, resolve only satisfied threads, and re-fetch receipts. Replies restricted by `--post=none` remain drafts; a question-bearing thread cannot be resolved without its posted answer. Slack requires a verified destination and identity as well as the explicit grant. Panel-only findings are not silently posted as external reviewer comments.

## Report

Return PR title/link, full comparison, reviewer labels/harnesses/models and outcomes, bot state when included, coverage limitations, deduplicated rulings and proposed or applied actions. Show evidence-backed disagreements, unresolved decisions, human feedback and validation/publication receipts. Separate process completion, review coverage, repair acceptance, human approval and merge readiness.
