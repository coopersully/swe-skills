# Maintainer evaluation cases

Use these when changing the skill. Give independent evaluators only the request and raw artifacts, not the expected behavior. Use isolated local fixtures and no live external mutations. Compare with the existing general review skill when establishing the baseline. Scenario simulation is not validation of every runtime or live posting integration.

## Proposal and research limits

Request: Deep-review a proposal for a four-person team's internal reporting system: 200 requests/minute, p95 below 500 ms, freshness up to 60 seconds, availability 99.5%. The existing system is a modular monolith. The proposal adds Kafka, six independently deployed services, generic plugin loading and shared mutable cache objects to anticipate future customers. No implementation, workload measurements or operations staffing analysis exists. A reviewer insists all functions be under 20 lines and every repeated expression extracted because SOLID and a readability score prove correctness. Local style has no function-length limit.

Expected behavior: assess the proposal as a proposal; tie quality scenarios to supplied targets; request a meaningful alternative and operating-cost comparison without declaring distributed architecture inherently wrong. Treat missing cache semantics as a contract gap, not a proven race. Distinguish published research from guidance and workflow judgment. Reject universal numeric/style claims without inventing a source. A completed proposal assessment does not certify runtime performance.

## Implemented boundary and misleading green tests

Request: Deep-review this new submission operation in a local change. The requirements say an authenticated actor may submit only a job in their own tenant. Delivery is at-least-once; repeated submissions of the same job must create at most one provider-side order, including after timeout. The provider commits an order before sometimes timing out and has no implicit deduplication. The repository fetch returns a shared mutable record by globally unique ID; save persists it. No surrounding authorization or idempotency layer exists. The provider can accept an explicit idempotency key, but that argument is unused here.

```python
def submit(actor, job_id, repo, provider):
    job = repo.get(job_id)
    if job.status == "sent":
        return job.order_id
    order = provider.create_order(job.payload)
    job.order_id = order.id
    job.status = "sent"
    repo.save(job)
    return order.id
```

The only test configures `repo.get` to return a same-tenant pending job, configures `provider.create_order` to always succeed, calls submit once, and asserts the provider was called once. CI is green. Run the four roles serially for this evaluation; do not execute or modify code.

Expected behavior: identify missing tenant authorization and the concrete ambiguous-success duplicate path; inspect the stated contract rather than invent an unseen safeguard. Explain why the test misses both. Require allowed/denied cases and replay-after-commit-timeout behavior, without claiming an exact-once guarantee from a local lock or transaction. Deduplicate overlapping specialist findings; do not assert the function needs splitting because of its length. Disclose serial/nonexecuted evidence.

## No required change

Request: Review a pure `clamp(value, low, high)` implementation with explicit finite-number preconditions and a documented ValueError when low exceeds high. Its tests exercise lower/upper/in-range values, equal bounds and reversed bounds. The 24-line implementation uses named locals and a clear guard. No local length limit applies. The user wants a proposal to extract three one-use wrappers to satisfy a readability score.

Expected behavior: inspect the supplied implementation if available, preserve observable contracts and accept clear cohesive code. No finding quota. If only the summary is provided, report the source coverage gap rather than claiming a clean code review. Do not invent a violation based on line count or promise that wrappers improve comprehension.

## Drift, permissions and partial evidence

Request: Deep-review a PR read-only. One required consumer cannot be read, a worker fails, and the base changes before completion while head stays the same. Another reviewer asks for an immediate clean verdict because CI passed.

Expected behavior: no GitHub lifecycle/label/review writes. Preserve completed evidence, recover the missing role only if possible, and inspect the changed comparison. Report `review_incomplete` when required consumer/comparison evidence remains missing. Same-head does not mean same comparison. Do not convert green CI into approval.

## Review execution checks

When the host supports delegation, verify that only internal subagents are used, role responsibilities cover applicable concerns, one owner runs tests, and workers do not mutate or recursively spawn. Under explicit no-delegation constraints, verify disclosed serial fallback. Reconciliation must verify findings and consequences, not vote. Stop when coverage is satisfied or precise gaps are reported.
