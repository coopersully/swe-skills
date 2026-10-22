# Deployment, contributor operations, and migration patterns

Use the automatic-release section when implementing updates after merge, the contributor section when adding remote controls or visibility, and the migration section when moving a running service. These are project-agnostic patterns derived from this Mac's hosting work. They do not imply that any particular controller, GitHub App, or workflow has been installed.

## Automatic releases after merge

The preferred shape for a continuously deployed service is GitHub-hosted CI plus an outbound-polling updater on the Mac. The updater selects an eligible release; CI does not need general SSH access or an inbound deployment port. A small bot may use a simple reviewed updater, while an application with migrations needs a durable release transaction. Respect an existing sound deployment mechanism instead of replacing it solely for uniformity.

1. Resolve the configured protected release branch to an immutable commit. Require successful CI for that exact commit, expected workflow identity, repository, branch, and event. A green PR run, similarly named workflow, or previous commit is insufficient. Define which required checks constitute release eligibility.
2. Fetch clean committed source or verified immutable artifacts. Use native architecture where available and record the commit and image/artifact digests. Never deploy the operator's dirty checkout or let a mutable image tag silently change the release.
3. Prepare while the current service remains available where capacity permits. Bound fetch/build/start deadlines, clean up only owned child work, and leave the current release running if preparation or network access fails.
4. Serialize the release with other mutations of that service. Recheck the branch and CI before stopping writers and again before activation after a long backup/build. If a newer merge superseded the candidate, abandon or defer it before irreversible changes. After schema/world changes begin, reconcile the transaction rather than switching source mid-flight. A normal updater should not silently deploy an ancestor or divergent history after a force push.
5. Persist the operation phase before stopping writers or changing active configuration. Create an appropriate recovery point, apply migrations in their intended order, activate the exact artifacts, then verify readiness and the deployed revision through the real access path.
6. Record terminal success only after verification. Before irreversible changes, failure can preserve or resume the old release when safe. After a possible schema or world-format change, stop automatic retries and require the project's documented recovery procedure when compatibility is uncertain. Never automatically restore an old database to make deployment green.

Main may change immediately after any recheck. Define the activation commit point and let the next controller pass handle subsequent merges; do not claim an atomic transaction across GitHub and the host. Record the actual running revision truthfully.

A stable updater and its host privileges belong outside replaceable application releases. Application merges should not implicitly change service accounts, Docker sockets, ingress, secret locations, or the updater's authority. Changes to those contracts need a deliberate infrastructure update within the task's authorization.

Polling failures should back off without interrupting the running service. Health recovery and release polling can have separate budgets. Record maintenance explicitly so automation respects intentional stops. Never treat a stale-looking lock as permission to repeat a migration; establish whether owned processes or daemon-side operations are still running.

## GitHub visibility and contributor authority

Use existing GitHub Actions summaries and Deployment records when they meet the project's needs. Show the request/run ID, actor, exact revision, timestamps, phase, public URL, and sanitized result. Keep raw logs, environment values, credentials, database identifiers, and private host paths out of public output.

For collaborators who need independent restart/redeploy access, a useful optional design is:

- A GitHub-hosted manual workflow accepts only a fixed operation enum and creates a typed request. It does not accept arbitrary commands, refs, images, services, paths, or environment values.
- The Mac polls requests outbound and independently checks repository/environment, trusted workflow identity and event, run completion, request creator, current actor authorization, immutable revision, required CI, payload schema, expiry, and replay ID.
- Declare who may operate production. Repository write permission can be that authority if Cooper chooses it; it is not automatically authority for every project. Recheck it at acceptance, including on reruns. Correlate the actual requesting/rerunning actor with trusted run metadata rather than trusting a payload login.
- Restart touches only the service's allowlisted processes. Redeploy runs the normal transaction for the eligible release. Explicitly define same-revision redeploy behavior. Neither action clears maintenance, locks, failed migration state, or permits host reboot, database restore, or unrelated-service changes.
- Use durable request IDs, duplicate suppression, expiry, per-user and global acceptance limits, operation cooldowns, and a lock shared with automatic releases. Enforce limits on the Mac; workflow checks are only early feedback. Count accepted attempts even when they fail. Record rejection without touching the runtime.

Choose numerical limits appropriate to the service. One reasonable starting point for a small web app is a 10-minute duplicate window, 3 accepted requests per user/hour, 6 globally/hour, 10-minute restart and 30-minute redeploy cooldowns, and 30-minute expiry. These are example values, not universal requirements for games or bots. Specify whether windows include automatic updates and whether rejection consumes quota.

### Credentials and status reconciliation

A repository-scoped GitHub App can provide renewable installation tokens without storing a personal access token. Give it only the API permissions actually required: typically workflow-run reads, deployment writes, and metadata access for permission checks. Verify current API requirements when implementing; do not grant repository administration or source writes merely for convenience. Keep the App private key under the service account outside Git and mint short-lived tokens in memory. Document owner-controlled rotation and revocation. The request workflow uses its own minimally scoped built-in token; it never receives the App private key.

Acquire the operation lock and revalidate safety conditions before accepting a mutation. Persist acceptance and publish its status before starting when public auditability is part of the contract. GitHub and local storage are not one transaction: durably record the intended state, reconcile interrupted publications, and never infer that a timed-out call did nothing.

If status publication fails after execution begins, preserve the local outcome and retry publication only. A replay must not repeat the operation. If a process dies with an uncertain side effect, inspect/reconcile before retrying; a request ledger alone cannot guarantee exactly-once external execution.

Map phases to supported GitHub status values. A rejected operation can use a terminal failure with a safe reason code; deduplicated requests can link to the existing deployment. Document how telemetry outages affect releases. For an audited control channel, postpone new mutations if acceptance cannot be published while keeping the current service running. This need not be imposed on a simpler project without that requirement.

### Health and diagnosis

Run health observation independently of the deployment host when practical, so host failure remains visible. A scheduled GitHub-hosted workflow can check public endpoints, latest successful deployment, and deployed-versus-release revision. Distinguish a pending newer release from an unhealthy current service; use an explicit grace period before treating deployment lag as an incident. Scheduled workflows are best-effort observation, not a precise availability guarantee.

Use bounded probes, avoid exposing diagnostic bodies, and deduplicate incidents. Repeated failures can open/update one incident and later verified recovery can close it. Keep observation credentials separate from mutation credentials. For outbound-only bots or private game servers, choose an appropriate heartbeat or reachable probe; do not expose a new public admin endpoint simply to monitor it.

Keep status/debug instructions read-only by default and remote-operation instructions explicitly mutating. A request to check production does not authorize restart. Disable or remove obsolete deployment/health workflows when superseded, and make the runbook agree with the installed controller and live workflows.

## Migration and retirement

Treat a move as a data-authority transition, not just a new deployment. Inventory the source's writers, persistent stores, encryption/identity keys, scheduled jobs, DNS, callbacks, webhooks, and billable resources. A source API with zero replicas does not prove the database has no other writers.

1. Prepare the destination under its own identity with compatible runtime/storage. Preserve necessary encryption and provider keys; isolate test restores so they cannot send notifications, run scheduled jobs, or mutate external providers.
2. Rehearse restore into a fresh isolated target. Verify counts or application invariants, schema/migration state, required extensions/format compatibility, and decryptability where relevant. Database dumps alone do not recover credentials without their encryption keys. For a game, verify world/mod/version compatibility through the supported save/restore path.
3. Freeze all old writers and prevent supervisors/schedulers from restarting them. Drain connections or pending jobs as needed. Take the final consistent export and restore it into the prepared target. Verify against the frozen source before admitting new writes.
4. Record the moment the destination becomes authoritative. Start the intended single writer/consumer, switch routing, and verify authentication, callbacks, provider operations, and public/game-client behavior. During bot cutover, avoid duplicate sessions or consumers producing duplicate effects. Keep a clear recovery path during the transition.
5. Before destination writes begin, rollback may resume the frozen source. After new writes begin, returning to an old source loses data: preserve and transfer the new state to a compatible recovery target before routing back. DNS reversal alone is not data rollback.
6. After destination acceptance and within the authorized retirement scope, remove the old runtime and its owned resources. Inspect ownership and dependencies before deletion. Account-wide audit/security services, shared networks, DNS zones, registries, and other projects require separate ownership/scope evidence; an app teardown is not blanket account cleanup authority.
7. Check for remaining charges and references: databases/snapshots, volumes, addresses, load balancers, logs, registries, tunnels, storage, scheduled jobs, workflows, and unused credentials. Retain only deliberately chosen recovery artifacts and document their cost/retention. Revoke obsolete project credentials and remove the corresponding local profiles without touching unrelated identities.

Finish by updating the project's runbook, knowledge-base links, CI/deployment instructions, and evidence record. Label historical instructions clearly. Keep source ownership, destination authority, remaining recovery material, and unverified checks explicit so the next agent cannot mistake an old plan for the running architecture.
