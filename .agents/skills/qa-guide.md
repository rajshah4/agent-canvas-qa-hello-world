---
name: qa-guide
description: Repository-specific QA guidance for the Agent Canvas QA hello-world repo.
triggers:
  - /qa-canvas
  - qa changes
  - behavioral qa
---

# QA Guide

Use this skill when validating a branch or PR in this repository.

## Intent

This repo demonstrates a safe Agent Canvas QA loop. The agent should prove that
changed identity-catalog behavior works by running the service and collecting
evidence, not by only reading code.

## Deterministic First Step

Always run the deterministic checks first:

```bash
python3 -m unittest discover -s tests
python3 scripts/qa_deterministic.py --run-id qa-001
```

If either command fails, stop and report `status: fail` or `status:
needs-human` with the failing command and the smallest useful next action.

## Behavior To Verify

- Default catalog results include active identities only.
- Agent filtering uses `kind=agent`.
- Risk filtering uses integer `max_risk`.
- A risk score exactly equal to `max_risk` must be included.
- Suspended identities must not appear unless explicitly requested.
- `/summary` must count active identities only.

## Evidence Standard

Write or inspect:

```text
qa-runs/<run-id>/qa-report.md
qa-runs/<run-id>/evidence/responses.json
```

The report must include:

- commands run
- endpoints exercised
- pass/fail result
- evidence path
- residual risk
- merge-readiness recommendation

## Stop Conditions

Stop and escalate if:

- the service cannot start from documented commands
- Python is missing
- a dependency install would be required
- the requested action would use secrets, production data, deployment,
  merge, approval, or CI bypass
