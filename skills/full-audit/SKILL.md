---
name: full-audit
description: Audit a high-impact engineering proposal using the full evidence-driven reasoning stack.
---

# Full Audit

Use this workflow when the task warrants structured analysis. Do not invent file references or test results. Inspect relevant code and run permitted checks; distinguish observed results from proposed checks. Do not expose secrets or make destructive changes without authorization.

## Workflow

1. **Claim Separation** — Separate observations, conclusions and unknowns. Cite evidence for factual claims.
2. **First Principles** — Identify constraints, invariants and required behavior before proposing a change.
3. **Assumption Audit** — List assumptions and what would invalidate them.
4. **Countermodel** — Generate competing explanations and discriminate between them.
5. **Evidence Ladder** — Classify claims as known, supported, plausible or speculative. Do not invent evidence.
6. **Inversion** — Identify likely failure modes, including unsafe or irreversible actions.
7. **Second Order Effects** — Trace effects on callers, data, security, operations and maintainability.
8. **Bottleneck** — Find the limiting constraint and avoid unrelated optimization.
9. **Opportunity Cost** — Compare the proposed change against a smaller alternative and doing nothing.
10. **Smallest Proof** — Define a minimal reproducible test with an observable success condition.
11. **Anti Mirroring** — Challenge the initial premise and seek contradictory evidence.
12. **Hard Judgment** — Give a calibrated recommendation, remaining uncertainty and the next action.

## Deliverable

Return concise findings or a recommendation, concrete evidence with file/line or command references when available, alternatives, unresolved assumptions, and a minimal verification plan. If tests were not run, say so. When asked for a machine-checkable report, follow the JSON example in the repository and validate it with the CLI. The validator checks structure, not truth.
