# Research-informed review standards

These criteria combine the sources cataloged in [source notes](sources.md) with practical review questions authored for this skill. Read only applicable sections. The research does not validate this multi-agent workflow, establish universal numeric thresholds, or replace domain expertise.

## Design against actual requirements

Use scenario-based architectural reasoning from SEI's ATAM [S3]. Turn vague goals into a relevant event, operating condition and observable response. Identify competing qualities and the decisions connecting them; this lightweight review is not a formal ATAM evaluation.

For example, replace “scales well” with a workload and a required latency/error response. Use existing requirements and measurements; mark an unstated target unknown rather than inventing an SLO. Investigate whether a proposed cache changes freshness or isolation, not just speed.

**Evidence to collect:** key user workflow, realistic load/data sizes, failure environment, system boundary and explicit constraint. Distinguish measured performance from modeled expectations and untested claims.

**Review questions authored for this workflow:**

- Which requirement needs this new service, queue, plugin system or configurable layer? What does it add to deployment, ownership, diagnosis and recovery?
- What is the smallest viable alternative, and which verified requirement would it fail? Avoid prescribing either microservices or monoliths by default.
- Is the decision reversible? What happens during migration, mixed-version operation, rollout and rollback?
- Where do stakeholder priorities conflict? Present the tradeoff and missing decision instead of silently optimizing a preferred quality.

## Boundaries that contain change

Parnas's modular decomposition work [S2] motivates hiding change-prone decisions behind interfaces rather than dividing code solely into processing steps. Trace a realistic change and identify which consumers need knowledge of internal representations. This is not a mandate for a particular layer stack or class hierarchy.

**Inspect:** data ownership, dependency direction, public interface, representations exposed to callers, and independently changing policies. Look at the actual callers and shared-state access, not just folder names.

**Review questions authored for this workflow:**

- Who is allowed to change state, and who enforces its invariants? Can callers bypass that owner?
- Does adding a normal variant require coordinated edits across unrelated modules? Identify the concrete edit chain and reason it exists.
- Does a shared abstraction centralize the same policy, or couple similar-looking operations with different semantics?
- Does an interface simplify callers, or require them to perform a fragile sequence of preparation, mutation and cleanup?

Require a concrete change scenario or present maintenance cost before requesting a new boundary. Do not insist on interfaces for every class, one universal repository layer, or extraction of every duplicate expression.

## Readability as understandable behavior

Google's reviewer guidance [S1] treats design, complexity, tests and explanatory context as review concerns. The Buse–Weimer study [S5] connects local features to human readability judgments; such empirical associations do not prove correctness or prescribe universal formatting limits.

Use a reader task: explain what this operation does, under which conditions, and what it can change or fail to change. Trace one normal case and one relevant exceptional case. Document the actual source of confusion rather than labeling code “unclean.”

**Review questions authored for this workflow:**

- Do names reveal domain meaning, units, scope and side effects? Does a boolean hide distinct states that callers must reconstruct?
- Are mutations, early exits, error translation and asynchronous boundaries visible where a reader needs them?
- Must a maintainer jump through trivial wrappers or carry hidden call-order requirements to understand one operation?
- Are comments preserving a non-obvious constraint or rationale, and do they still match behavior?
- Would splitting the function actually reduce the concepts the reader must hold together, or merely scatter them?

Use project formatting tools for mechanical style. Line count, nesting depth, duplication percentage and cognitive-complexity scores are investigation signals, not automatic findings or proof. Preserve explicit local rules while distinguishing policy compliance from demonstrated comprehension problems.

## Correctness across real boundaries

This section is a review method authored for this skill. Derive the invariants from the domain and trace them through entry, mutation, external effects and terminal state. For a shared contract, inspect unchanged consumers and older persisted/API forms.

Choose relevant counterexamples: omitted/null/empty inputs; stale state; duplicate or out-of-order delivery; concurrent actions; crash between two effects; and ambiguous external success. Do not assume a local database transaction makes a remote effect atomic. Establish the actual mechanism before claiming a race or data-loss defect.

Security review draws on OWASP's authorization guidance [S8]: distinguish authenticated identity from permission and inspect checks for the specific operation/resource. Trace alternate entrypoints, tenant boundaries and failure paths. Relevant negative tests should cover forbidden actions as well as allowed ones. A read-only review does not authorize probing production.

Also inspect injection paths, unsafe deserialization, secret handling and sensitive outputs when the changed surface introduces them. Bring in current authoritative domain guidance for a specific uncertainty; this checklist is not security certification.

## Tests that can refute the implementation

Google's behavior-oriented testing advice [S6] favors tests organized around observable behavior. Inspect the contract and the assertion rather than counting cases.

**Review questions authored for this workflow:**

- What plausible wrong implementation would this test reject? Could its mock or fixture make the assertion pass while the real boundary fails?
- Does an integration check exercise the actual adapter/serialization/transaction boundary where the risk occurs?
- Are a relevant failure/retry case and a valid-workload control represented? Does a new guard reject permitted work?
- Are concurrency claims supported by the needed ordering/interleaving, rather than only a happy-path loop?
- Can a maintainer run the check using documented prerequisites and isolated data?

A test gap needs a missing assertion tied to a concrete risk, not “add more tests.” Mutation or negative-control experiments can resolve specific uncertainty; they are optional and must not alter the shared candidate. Coverage percentages and green CI alone do not establish behavioral sensitivity.

## Failure handling and operability

Google SRE's overload discussion [S7] shows how retry amplification and resource saturation can spread failures. Apply that mechanism where this system actually has retries, queues or capacity limits; do not transplant Google's numerical budgets.

**Review questions authored for this workflow:**

- Is retry ownership clear across layers, with a bounded elapsed budget and safe behavior after ambiguous success?
- Does a dependency slowdown accumulate unbounded work, connections, memory or latency? Which load is shed, delayed or rejected, and can permitted work still progress?
- Can an operator distinguish a retryable failure from corrupted state or permanent rejection? Are logs and metrics useful without exposing secrets?
- Is recovery evidence proportional to the change: schema compatibility, restart behavior, rollback or an explicit forward repair?

Ask for measurements or a focused experiment when capacity is the disputed claim. Absence of errors under no traffic is not successful failure testing.

## Review judgment

Google's review standard [S0] favors improving code health without demanding perfection and separates technical reasoning from personal style. Bacchelli and Bird's empirical work [S4] makes change understanding and knowledge transfer relevant outcomes, not just defect counts.

Make the smallest supported recommendation that addresses the concern. A useful explanation or design strength may belong in the report without being an actionable finding. Existing debt is context unless this change introduces, worsens or necessarily depends on it. State missing evidence and uncertain assumptions explicitly; do not dress personal preferences in research terminology.
