# Specialist contract

Read the assigned sections of [standards](standards.md); use [source notes](sources.md) for provenance and limitations. All four roles are defined here so this skill works without separately installed specialist skills.

## Dispatch packet

Give each worker: target/version or full comparison, included local snapshot, requested outcome, accepted constraints, scope, its assigned concerns, relevant document/source locations, verification receipts and permission restrictions. Supply raw code/proposal evidence, not a desired verdict. Workers inspect beyond those initial pointers when an actual consumer or invariant requires it.

Workers are read-only, do not spawn agents, and do not post externally. Inspection does not require execution authority. All execution requests go to the coordinator, who assigns one owner and returns evidence. If a required source is inaccessible, name the exact unresolved judgment; do not fabricate a result.

## Role prompts

### Design and architecture

Trace requirements to the chosen structure. Develop concrete quality/change scenarios from actual requirements; compare meaningful alternatives and operational cost. Inspect state ownership, information leakage and dependency boundaries. Return demonstrated design risks separately from unmeasured claims and product decisions. A proposal review assesses design sufficiency, not implemented correctness.

### Readability and maintainability

Explain a representative operation and exception path from the source. Identify names, hidden state, control flow, interface obligations or scattered policy that impede that explanation or a specific maintenance task. Test whether the proposed simplification actually reduces concepts and edit propagation. Distinguish formatting preferences from supported comprehension costs; avoid line-count or extraction dogma.

### Correctness and security

Trace inputs and permissions through state transitions, side effects and consumers. Investigate relevant boundary values, interleavings, failures and compatibility paths. Show a concrete execution trace or invariant violation; label unproven possibilities as questions/gaps. For proposals, describe missing contracts or failure scenarios without claiming an implemented defect.

### Tests and operations

Inspect real assertions, fixture setup and test discovery. Determine which incorrect behaviors the evidence can reject and whether mocks bypass the critical boundary. Examine operational detection, overload/retry behavior, migration and recovery where applicable. Act as execution owner only when the coordinator assigns safe checks; do not rerun every suite as a ritual.

## Finding contract

A candidate finding contains:

- **Title and kind:** concise consequence; defect, design/maintenance problem, or proposal omission.
- **Location:** verified file/line and comparison, or proposal section/version. For supplied code snippets without files, identify the prompt snapshot and quote a short exact expression or label snippet-relative lines explicitly; never invent a path or repository revision.
- **Trigger/scenario:** actual supported inputs, event ordering, operating conditions or maintenance change.
- **Evidence and impact:** inspected implementation/consumer/contract, the resulting failure or cost, and relevant local rule or source ID. A citation alone proves neither applicability nor impact.
- **Acceptance condition:** the observable result a bounded correction must achieve, preserving valid behavior.
- **Severity and uncertainty:** impact-based priority plus explicit assumptions and missing facts.

Use repository severity definitions when present. Otherwise use this local scale: P0 is an established critical issue requiring immediate attention; P1 is high-impact and should be addressed before the affected rollout; P2 is a concrete normal-priority correction; P3 is a low-impact actionable improvement. Severity is not confidence. Missing evidence and optional style suggestions receive no fabricated defect priority.

Every report includes target, assigned concerns, inspected files/consumers, verification receipts or pending requests, candidate findings (possibly zero), gaps, and justified non-applicability. A verified absence of a required proposal element can be a finding; inability to inspect whether it exists is a coverage gap.

## Coordinator acceptance

Validate candidates independently against the target, group root causes, and retain distinct consumer effects. Disagreement needs a discriminating source, counterexample or experiment, not a majority vote. At most one focused follow-up is needed when it settles the named uncertainty; further work must identify new evidence needed rather than restart broad discovery.

Return the common result even when interrupted. Specialist completion does not imply complete coverage. Keep unchanged accepted evidence across handoffs and re-review only affected concerns after a target change.
