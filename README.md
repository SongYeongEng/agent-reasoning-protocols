# Agent Reasoning Protocols

Reusable, evidence-driven workflows for debugging, code review and engineering decisions with coding agents. Compile task-specific prompts or use the included Agent Skills. A lightweight validator checks JSON report structure and requires references for confident claims.

**Status:** initial release candidate (0.1.0). No measured improvement in model performance is claimed. No API key, account, dependency installation or network access is required for the CLI.

## Quick start

Requires Python 3.10+; from the repository root:

```sh
python reasoning.py list
python reasoning.py compile debugging --task "Investigate intermittent cache failures"
python reasoning.py validate examples/cache-report.json
python -m unittest discover -s tests -v
```

Paste the compiled workflow into your coding agent with relevant code context. The tool does not call a model or execute generated instructions.

## Workflows

| Workflow | Use when |
| --- | --- |
| debugging | Diagnose failures and choose a discriminating test |
| code-review | Evaluate correctness, regressions and missing verification |
| engineering-decision | Compare designs and opportunity costs |
| full-audit | Apply the complete twelve-step stack to a high-impact proposal |

## Agent Skills

The `skills/` directory contains four standalone SKILL.md manifests. Copy a skill directory into the skill location supported by your agent, or reference its manifest directly in a session. Consult your agent's current documentation for installation paths.

## Structured output and evaluation

The cache report is a synthetic example, not an observed bug report. Known/supported claims require at least one nonempty evidence reference. Validation does not prove that evidence exists or a claim is true. Review evidence independently.

The evaluation cases are starter tasks for future comparisons; no model benchmark has been run. Compare the same model and context with and without a workflow; score correctness, unsupported claims, verification quality, and token/time cost. Publish failures as well as successes.

## Evidence check for coding-agent reports

A second, opt-in checker verifies that local source citations actually resolve in the checked-out repository. Use this in a CI job before reviewing a generated JSON report:

```sh
python evidence_check.py examples/evidence-report.json --root . --require-references
```

Use repository-relative UTF-8 file references such as `src/cache.py:42` or `src/cache.py:42-48`. Missing files, invalid ranges, absolute paths and paths outside the root (including symlinks) fail the check. The command returns JSON diagnostics and a nonzero exit status on failure. External URLs and command outputs are not supported by this strict local-reference checker; use the original structural validator for those reports.

**Limit:** a valid reference establishes that the location exists, not that the cited code supports the claim. Run against the same revision the agent reviewed. This is not a security sandbox; use a trusted, immutable source checkout and do not include secrets. No model quality improvement is asserted.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Reproducible bug reports and workflow improvements are welcome.

## License

MIT.
