---
name: engineering-decision
description: Compare design options, tradeoffs and reversible experiments.
---

# Engineering Decision

Use this workflow when the task warrants structured analysis. Do not invent file references or test results. Inspect relevant code and run permitted checks; distinguish observed results from proposed checks. Do not expose secrets or make destructive changes without authorization.

## Workflow

1. **First Principles** — Identify constraints, invariants and required behavior before proposing a change.
2. **Assumption Audit** — List assumptions and what would invalidate them.
3. **Countermodel** — Generate competing explanations and discriminate between them.
4. **Opportunity Cost** — Compare the proposed change against a smaller alternative and doing nothing.
5. **Second Order Effects** — Trace effects on callers, data, security, operations and maintainability.
6. **Anti Mirroring** — Challenge the initial premise and seek contradictory evidence.
7. **Hard Judgment** — Give a calibrated recommendation, remaining uncertainty and the next action.

## Deliverable

Return concise findings or a recommendation, concrete evidence with file/line or command references when available, alternatives, unresolved assumptions, and a minimal verification plan. If tests were not run, say so. When asked for a machine-checkable report, follow the JSON example in the repository and validate it with the CLI. The validator checks structure, not truth.
