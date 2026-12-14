---
name: debugging
description: Investigate bugs, failing tests and regressions before proposing a fix.
---

# Debugging

Use this workflow when the task warrants structured analysis. Do not invent file references or test results. Inspect relevant code and run permitted checks; distinguish observed results from proposed checks. Do not expose secrets or make destructive changes without authorization.

## Workflow

1. **Claim Separation** — Separate observations, conclusions and unknowns. Cite evidence for factual claims.
2. **Assumption Audit** — List assumptions and what would invalidate them.
3. **Countermodel** — Generate competing explanations and discriminate between them.
4. **Bottleneck** — Find the limiting constraint and avoid unrelated optimization.
5. **Smallest Proof** — Define a minimal reproducible test with an observable success condition.
6. **Hard Judgment** — Give a calibrated recommendation, remaining uncertainty and the next action.

## Deliverable

Return concise findings or a recommendation, concrete evidence with file/line or command references when available, alternatives, unresolved assumptions, and a minimal verification plan. If tests were not run, say so. When asked for a machine-checkable report, follow the JSON example in the repository and validate it with the CLI. The validator checks structure, not truth.
