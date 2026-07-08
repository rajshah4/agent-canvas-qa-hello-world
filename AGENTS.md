# Agent Instructions

This repository is a minimal Agent Canvas QA proof.

## Setup

No dependency installation is needed. Use Python 3.11 or newer.

Run tests:

```bash
python3 -m unittest discover -s tests
```

Run deterministic behavioral QA:

```bash
python3 scripts/qa_deterministic.py --run-id qa-001
```

## QA Rules

- Prefer deterministic commands before exploration.
- Start the local service only through checked-in scripts or documented
  commands.
- Exercise the changed behavior through real HTTP requests when practical.
- Write reports under `qa-runs/<run-id>/`.
- Do not install dependencies during an unattended QA run.
- Do not use secrets, production services, or sensitive data.
- Do not merge, approve, deploy, or bypass CI.

## Product Rules

- The catalog contains human and agent identities.
- Default catalog results include only active identities.
- Agent identities can be filtered with `kind=agent`.
- Risk filtering uses integer risk scores from `1` to `5`.
- `max_risk` must include identities whose risk is exactly equal to the
  threshold.
