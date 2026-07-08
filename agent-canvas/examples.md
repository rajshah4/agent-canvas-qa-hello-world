# Agent Canvas QA Examples

These examples are meant to be walked through in Agent Canvas after attaching
this repo as the workspace.

## Example 1: Baseline Deterministic API QA

Goal: prove the agent can run the application and validate behavior with real
HTTP requests.

Expected agent actions:

1. Read `AGENTS.md`.
2. Read `.agents/skills/qa-guide.md`.
3. Run:

   ```bash
   python3 scripts/qa_deterministic.py --run-id qa-001
   ```

4. Inspect:

   ```text
   qa-runs/qa-001/qa-report.md
   qa-runs/qa-001/evidence/responses.json
   ```

5. Return:

   ```text
   status: pass
   artifact: qa-runs/qa-001/qa-report.md
   evidence: qa-runs/qa-001/evidence/responses.json
   next_gate: human-review
   ```

What this proves:

- the service can start locally
- the agent can call real endpoints
- the agent can validate boundary behavior
- the agent can produce evidence for a human reviewer

## Example 2: Open-Ended QA Choice

Goal: show that the skill can guide the model to choose a testing approach,
instead of blindly running one script.

Ask Agent Canvas:

```text
Read .agents/skills/qa-guide.md. For this repository, decide the smallest useful
QA workflow for a change to identity filtering. Explain the approach before you
run anything.
```

Expected agent behavior:

- choose API-level HTTP checks because this repo exposes a small HTTP API
- use `scripts/qa_deterministic.py` as the baseline if it covers the change
- propose extra endpoint checks when the change is outside the baseline
- explain what evidence it will produce before running commands

## Example 3: Branch With A Safe Product Change

Goal: show how QA changes when behavior changes.

Make a small branch manually, or ask a coding agent to make it:

```text
Add a `/summary?kind=agent` query parameter that returns active counts for
agent identities only.
```

Then ask Agent Canvas:

```text
Use the QA playbook to validate this branch. Decide whether the baseline script
is enough. If it is not enough, add or run one focused check for the new
/summary?kind=agent behavior and include the evidence.
```

Expected agent behavior:

- inspect the changed API behavior
- run the baseline workflow if still relevant
- add or run a focused HTTP check for `/summary?kind=agent`
- update the QA report with the new endpoint and evidence
- mark the run `pass`, `fail`, or `partial` based on observed behavior

## Example 4: Intentional Failure Case

Goal: prove the agent reports a real failure instead of smoothing it over.

Make this temporary code change in `app/catalog.py`:

```text
Change the max_risk comparison so exact-boundary identities are excluded.
```

For example, a request with `max_risk=3` should include an identity with
`risk_score=3`. If the code excludes it, the QA run should fail.

Expected agent behavior:

- choose the API QA path
- observe the failed boundary behavior
- write the failure into the report
- return `status: fail`
- recommend human review instead of claiming success

## Example 5: Adapt The QA Playbook

Goal: show how this scales to a real repository.

Open `.agents/skills/qa-guide.md` and replace:

- the intent with the product behavior to verify
- the approach map with API, CLI, UI, bug-fix, or SDK paths that fit the repo
- the baseline command with any reliable workflow the repo already has
- the behavior bullets with real user, API, CLI, or UI flows
- the evidence paths with the repo's expected artifacts
- the stop conditions with repo-specific safety limits

Then repeat Example 2 so the model explains which QA approach it would choose.
