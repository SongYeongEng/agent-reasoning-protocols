---
name: code-review
description: Review a patch or pull request for correctness, regressions and missing tests.
---

# Code Review

Use this workflow when the task warrants structured analysis. Do not invent file references or test results. Inspect relevant code and run permitted checks; distinguish observed results from proposed checks. Do not expose secrets or make destructive changes without authorization.

## Workflow

1. **Claim Separation** — Separate observations, conclusions and unknowns. Cite evidence for factual claims.
2. **First Principles** — Identify constraints, invariants and required behavior before proposing a change.
3. **Evidence Ladder** — Classify claims as known, supported, plausible or speculative. Do not invent evidence.
4. **Inversion** — Identify likely failure modes, including unsafe or irreversible actions.
5. **Second Order Effects** — Trace effects on callers, data, security, operations and maintainability.
6. **Smallest Proof** — Define a minimal reproducible test with an observable success condition.
7. **Hard Judgment** — Give a calibrated recommendation, remaining uncertainty and the next action.

## Deliverable

Return concise findings or a recommendation, concrete evidence with file/line or command references when available, alternatives, unresolved assumptions, and a minimal verification plan. If tests were not run, say so. When asked for a machine-checkable report, follow the JSON example in the repository and validate it with the CLI. The validator checks structure, not truth.
