# Agent Canvas QA Hello World

A tiny deterministic repository for proving an Agent Canvas QA loop before
connecting an internal repo, CI/CD system, Jira, Slack, AWS, or Kubernetes.

The app is an identity catalog with a small HTTP API. The QA story is simple:
verify that the service can filter active agent identities by risk score and
produce evidence that a human reviewer can inspect.

## Why This Repo Exists

Use this when a team wants to understand the workflow before they trust it on a
real repository.

The first proof has two layers:

1. **Deterministic QA**: run a script that starts the service, calls real HTTP
   endpoints, validates responses, and writes a report.
2. **Skills-Based QA**: let Agent Canvas use repo-local QA guidance from
   `.agents/skills/qa-guide.md` so the behavior is encoded as reusable project
   knowledge.

CI still owns ordinary tests. Agent Canvas QA owns behavioral evidence.

## Repository Shape

```text
app/
  catalog.py          # identity data and filters
  server.py           # standard-library HTTP server
tests/
  test_catalog.py     # deterministic unit tests
scripts/
  qa_deterministic.py # starts the app, calls endpoints, writes QA evidence
.agents/skills/
  qa-guide.md         # repo-local skill for Agent Canvas QA
agent-canvas/
  qa-prompt.md        # copy/paste prompt for local Agent Canvas
.github/workflows/
  ci.yml              # tiny GitHub Actions CI workflow
```

## Quick Start

Run unit tests:

```bash
python3 -m unittest discover -s tests
```

Run deterministic behavioral QA:

```bash
python3 scripts/qa_deterministic.py --run-id local-001
```

Expected output:

```text
status: pass
artifact: qa-runs/local-001/qa-report.md
evidence: qa-runs/local-001/evidence/responses.json
next_gate: human-review
```

## What Agent Canvas Should Do

Open local Agent Canvas and attach this repo as the workspace. Use the prompt in:

```text
agent-canvas/qa-prompt.md
```

The expected behavior is intentionally constrained:

- read `AGENTS.md`
- read `.agents/skills/qa-guide.md`
- run `python3 -m unittest discover -s tests`
- run `python3 scripts/qa_deterministic.py --run-id qa-001`
- inspect the generated report and evidence
- return a final status contract

## Suggested PR Exercise

For a simple before/after exercise, create a branch that changes the identity
catalog or filtering rules, then ask Agent Canvas to QA the branch.

Example change:

- add a new identity type
- change the default active-only behavior
- add a new risk threshold rule
- add a new `/summary` endpoint

The agent should verify the changed behavior by running the service and calling
real endpoints, not only by reading code.

## Safety Boundaries

- No dependency installation is required.
- No secrets are required.
- No production services are touched.
- No sensitive or production data is used.
- No merge, deploy, approval, or CI bypass is allowed.

## Next Step

Once this repo is easy to explain, copy the same pattern into a real repo:

- keep `AGENTS.md` current
- add `.agents/skills/qa-guide.md`
- keep one deterministic QA command for the most important behavior
- let Agent Canvas produce a QA report and evidence before any automation is
  wired into CI/CD
