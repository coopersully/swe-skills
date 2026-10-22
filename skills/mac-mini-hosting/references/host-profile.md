# Host profile: Cooper's Mac Mini

This skill is for Cooper's shared, always-on Mac Mini, used for personal web apps, game servers, Discord bots, and workers. No individual project owns the host. Favor practical, inexpensive operation, explicit ownership, persistent data, and predictable recovery.

## Discover current state locally

The public skill intentionally excludes the machine's private service inventory, account names, paths, network addresses, and security settings. Consult the operator's local host operations record and each project's maintained runbook. If a local installation includes a private host profile, preserve it rather than overwriting it with this discovery guide.

Verify the facts relevant to the task:

- Host identity, current user and privileges, hardware capacity, and free disk.
- Target service's runtime owner and stable paths, supervisor/domain, explicit engine socket or native executable, persistent data, and ingress.
- Other workloads sharing the account, engine, storage, and host resources.
- Maintenance state, deployment phase, installed controller version, and actual running revision.
- Startup dependencies, user-session requirements, power recovery, and evidence of process, VM, login, or cold-boot recovery separately.

Use current evidence rather than old plans or file presence. Installed launchd configuration does not establish a loaded job; a healthy process does not establish provider connectivity. Never claim a static address from one observation.

## Safe discovery

Start with narrow metadata checks such as:

```sh
sw_vers
sysctl -n hw.model hw.memsize hw.ncpu
id -u
pmset -g custom
df -h /System/Volumes/Data
```

Resolve local paths from the verified service record. Read selected plist fields; argument arrays may contain secrets. Inspect a project's status command before invoking it. With Docker, explicitly select the inspected engine socket and project and request only needed fields. Do not print full container inspections, resolved Compose configuration, environments, or credential-bearing command lines.

Keep discovered private inventory in the local operations record. Project repositories own their actual configuration and runbooks; this skill supplies conventions, not an installed shared platform. Do not reuse another project's account, data, tunnel token, or database merely because its setup is a useful example.

## Operator preferences and authorization

Scale isolation and deployment machinery to the workload. Preserve data and healthy neighboring services. Avoid adding paid services or broad host changes without a concrete task need. Authorization for one service is not authority to modify another, but existing scoped authorization persists across turns.

Recheck provider capabilities, costs, protocol support, and credential requirements against current official documentation when selecting a new network or deployment path. Do not encode temporary free allowances or historical machine settings as permanent requirements.
