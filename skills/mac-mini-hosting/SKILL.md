---
name: mac-mini-hosting
description: Plan, deploy, operate, or troubleshoot persistent services on Cooper's shared Mac Mini, including personal web apps, Minecraft servers, Discord bots, and workers. Use for this machine's hosting and service lifecycle, not ordinary development or unrelated Macs.
---

# Cooper's Mac Mini hosting

This Mac Mini is Cooper's shared, always-on host for personal projects, servers, bots, and other long-running programs. It is dedicated to hosting, but no individual project owns the machine. Prefer straightforward, inexpensive, maintainable setups with explicit ownership, persistent data, repeatable deployment, and honest recovery behavior. Scale the machinery to the workload; a small bot need not inherit an entire web application's deployment controller.

## Establish the actual host and service

Read [the host profile](references/host-profile.md) when working on this machine. It separates dated observations from conventions. Recheck facts relevant to the change: old plans, installed plists, running processes, and healthy endpoints prove different things.

Identify the target project's repository, existing runbook, runtime account, process supervisor, container engine/socket if any, network exposure, and persistent storage before changing it. Prefer its checked-in lifecycle commands. Inspect command implementations before assuming names such as `once`, `start`, or `check` are read-only.

Inventory only what is needed. Avoid dumping process environments, complete container inspections, resolved Compose configuration, secret files, or unfiltered launchd job details into chat. Record paths and configuration keys without secret values.

Keep production outside temporary worktrees, agent sessions, development environments, and checkout cleanup. Do not depend on an open terminal, an agent task, `nohup`, or an interactive shell profile for production uptime.

## Shared conventions

- Give each service a stable, project-specific name. Use it consistently for its runtime directory, supervisor label, Compose project, storage, and tunnel where applicable. Confirm current product spelling from that project's instructions; never copy another project's identity.
- Prefer a dedicated non-admin account and a dedicated container engine/profile when credential or administrative isolation warrants it. For lightweight trusted services, a separate runtime directory and narrowly scoped supervisor under an existing account can be sufficient. State the choice and its tradeoff; a Compose project alone is namespacing, not a strong security boundary.
- Use explicit engine sockets, Compose project names, working directories, executable paths, and launchd domains. Do not change the global Docker context or assume the current CLI context belongs to the target service.
- Keep app processes unprivileged. Avoid host-wide mounts, Docker socket mounts, privileged containers, and production secrets in development/PR workloads. Mount only the paths the service needs.
- Keep private configuration outside Git with restrictive ownership and permissions. Separate operator credentials from runtime credentials; use project-scoped tokens and short-lived credentials where practical. A browser login is not a durable service credential. Never copy another project's token or encryption key into a new project.
- Measure host and VM headroom before allocating resources or building releases. Budget peak build memory/disk alongside running services, growing databases/worlds, backups, and logs. A JVM heap limit is not the server's total memory use. Bound logs and caches with service-specific retention; never run broad Docker/volume pruning to make room.
- Treat host reboot, VM restart, shared runtime upgrades, router/firewall changes, and power/login changes as shared infrastructure work. Use existing authorization where it covers the action; otherwise obtain the missing scope only when necessary. Do not silently interrupt unrelated services to finish a project task.

## Choose a simple runtime and network path

Use Docker Compose on an explicitly selected existing engine or dedicated Colima profile for Linux-container workloads when that fits the project. Use native launchd supervision for a simple native program, Java server, or macOS-dependent service when it reduces complexity. Do not migrate a healthy existing service just to match a template.

Give each long-lived process one clear supervisor. With containers, launchd may supervise the VM/controller while Docker owns container restart; document the layers and maintenance behavior so they do not fight each other. Set bounded restart/backoff behavior, graceful shutdown time, and useful health checks. Docker restart policies recover exits; an `unhealthy` status alone does not restart a container. Use a bounded, service-scoped health repair only if needed.

LaunchAgents depend on a user session. A loaded job or a process restart test is not evidence of startup before login or after a power failure. Verify login/FileVault/power dependencies before promising unattended cold boot. Do not weaken disk encryption or change automatic login as a default installation step.

Choose exposure by protocol and audience:

| Workload | Default approach | Verify in the real runtime |
| --- | --- | --- |
| Public web app/webhook | Existing Cloudflare Tunnel approach with a project-owned route/tunnel and a private origin | DNS, TLS, authentication, callbacks, streaming and upload needs |
| Discord bot/worker | Outbound connections only unless its actual design receives webhooks or serves a dashboard | Provider permissions, event delivery, reconnect behavior, single-instance ownership |
| Minecraft/game server | Select a path supporting the exact edition's TCP/UDP protocols and intended players: private overlay, suitable game relay, or explicitly authorized direct ingress | Real client join from outside the LAN, allowlist/authentication, graceful world save, address stability |
| Database/admin interface | Internal container network or loopback/private authenticated access | No accidental public listener, correct credentials and recovery access |

Do not assume a standard public HTTP tunnel or proxied DNS record makes an unmodified game client work. Verify current provider protocol, client-installation, free-tier, and connection-duration constraints before choosing a relay. A paid service is a separate choice, not a hidden prerequisite.

Outbound tunnels do not require a fixed public or LAN address. Direct LAN forwarding usually requires a stable LAN destination; prefer a verified router DHCP reservation when appropriate, and check public reachability/CGNAT separately. Never claim an IP is static from one observed address. Publish only the necessary ports; keep game administration/RCON private.

## Deployment, data, and operations

For automatic deployment, contributor controls, or moving an existing service onto/off this Mac, read [deployment and migration patterns](references/deployment-and-migration.md). Apply only the sections the project needs; these patterns are guidance, not evidence that a shared deployment platform is installed.

Use repository-hosted CI to test the exact release revision, then deploy a known commit or immutable artifact. Prefer the protected release branch and GitHub-hosted CI with narrowly scoped deployment authority. Do not execute arbitrary public PR code on this production Mac. Existing self-hosted runners are facts to inspect, not permission to reuse them; changing them is separate scoped work.

Keep deployment controls and privileged host configuration outside candidate application code when they enforce a trust boundary. Avoid building a custom release platform for a small service: a small reviewed updater with a lock, exact revision, bounded steps, and clear logs can be enough.

Serialize mutations per service. Coordinate operations that actually share an engine, storage, or host resource. Make maintenance explicit so a supervisor cannot undo an intentional stop. For asynchronous deployment, persist the accepted operation and phase before the irreversible step, bound retries, and reconcile uncertain outcomes before retrying. Do not break stale locks or clear failed migration state without establishing what completed.

Keep data outside replaceable releases. Restart/redeploy must preserve database/world volumes, uploads, and identity/encryption keys. Use application-consistent database dumps or the game's supported save/stop process before copying worlds. Retain a recovery point before risky schema, world-format, or mod/plugin changes. Restoring old code does not reverse a database migration or newer player writes.

Choose backup retention and offsite storage according to Cooper's requirements and the data's value. Explain the remaining loss window plainly. A local backup is useful but does not survive loss of the Mac; neither a paid backup subscription nor the historical decision to defer nohmi offsite backups applies automatically to every project.

Expose deployed revision, deployment outcome, health, and sanitized logs through the project's ordinary CI/runbook where feasible. If collaborators need remote controls, give them typed, authenticated service-specific actions with authorization rechecks, durable request IDs, duplicate suppression, per-user/global limits, cooldowns, and an operation lock. Choose sensible values for the service; do not hardcode nohmi's limits for every project. Never turn a restart button into arbitrary shell, host reboot, volume deletion, or secret-reading access.

## Verify and hand off

Test proportionally: configuration and code checks; the real public/provider/game-client path; intended service restart; data persistence; and unrelated-service health after a shared-resource change. Use a benign bot action in the intended test channel only when authorized. Distinguish process recovery, VM recovery, login startup, and physical reboot evidence. Schedule disruptive tests only within authorized scope.

Put the operational contract in the project's own repository using [the service-record template](references/service-record.md) as a compact starting point. Fill only relevant fields, use verified commands, and label unknown or deferred items. Keep secrets and sensitive inventory in private runtime files. This user skill supplies common conventions; each repository owns its actual configuration and procedures.

Report what is running, where the runbook is, how to inspect/restart/deploy it, what was verified, and any concrete remaining constraint. Work within Cooper's existing authorization without adding approval loops or unrelated hardening projects.
