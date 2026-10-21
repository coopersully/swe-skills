# Standalone full-review contract

Use this fallback when the target project and installed skill collection provide no `review-pr` skill. Read repository instructions and current standards before judging the candidate. The panel prompt supplies the pinned comparison and read-only constraints.

Review the entire assigned change, including surrounding code and affected unchanged consumers. Inspect the requirements, canonical owners, interfaces, tests, failure modes and documentation. Cover architecture/reuse, correctness, authorization/privacy, readability, test sensitivity, compatibility, migrations and operations where applicable. Do not infer correctness from green CI or an author's explanation.

Require a concrete trigger or maintenance task, source evidence, affected consumer and consequence for each finding. Identify the narrowest correction that satisfies the actual contract. Separate demonstrated defects from evidence gaps, product decisions, pre-existing debt and optional style preferences. No finding quota, majority voting, or arbitrary complexity thresholds.

Use `blocking` for a demonstrated issue that blocks the requested delivery under repository policy, `should-fix` for a supported correction, and `note` for an optional nonblocking observation. Explain severity; confidence is not severity. Cite verified one-based source lines or explicitly identify a location gap. An empty findings array does not certify complete coverage.

Return the comparison, inspected scope and consumers, findings, available verification and unresolved gaps. State whether the requested review is complete within scope. No source edits, test execution, external publication, approval, thread resolution or recursive delegation. Ask the coordinator for a focused check if its result is necessary.
