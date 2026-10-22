# Project hosting record template

Use this as a compact starting point for the project's checked-in operations document. Replace prompts with verified details; omit irrelevant fields. Secret values and private data never belong here. This template creates no runtime resources and imposes no shared controller.

## Identity and ownership

- Service name and purpose:
- Repository, release branch, and owner:
- Runtime account, stable runtime root, release storage:
- Supervisor label/domain and source configuration:
- Container socket/profile and Compose project, or native executable/runtime:
- Other services sharing its engine or dependencies:

## Resources and connectivity

- CPU, memory, disk allocation and measured peak requirements:
- Build headroom and log/cache retention:
- Persistent stores/volumes; paths that must survive releases:
- Public/private endpoints, protocol, port, and ingress owner:
- Outbound providers, required callbacks, and credential scope:
- Secret locations and rotation procedure, without values:

## Lifecycle and deployment

- Exact read-only status and log commands:
- Exact scoped start, maintenance stop, restart, and redeploy commands:
- Startup dependencies, login requirement, and power-loss behavior:
- Release eligibility, immutable revision/artifact, and CI visibility:
- Automatic-update trigger/polling, newer-merge handling, and activation commit point:
- Deployment status publication, telemetry-outage behavior, and independent health checks:
- Operation lock, duplicate handling, deadlines, retry limits, and failure states:
- Graceful shutdown, migration/world-save behavior, and recovery boundary:
- Contributor authority and bounded controls, if provided:
- Request provenance, expiry, duplicate/replay policy, rate limits, and credential rotation:

## Data and recovery

- Backup method, schedule, retention, location, and last restore evidence:
- Local-only/offsite status and accepted loss window:
- Required encryption/identity keys and recovery access:
- Rollback compatibility; how to preserve writes after a failed release:
- Owner procedure for a blocked operation:

## Migration and retirement (when applicable)

- Source and destination owners, writer freeze, and restore verification:
- Destination authority timestamp and preservation of post-cutover writes:
- Routing/callback/provider acceptance and recovery procedure:
- Authorized retirement targets, shared-resource exclusions, and residual costs:
- Retained recovery artifacts, revoked credentials, and retired workflows:

## Verification record

- Date, deployed revision, and actual runtime version:
- Public/client/provider checks and evidence:
- Process restart and data-persistence evidence:
- VM/login/reboot evidence, listed separately:
- Shared-service checks when relevant:
- Concrete unverified items or deliberately deferred work:
