# Agent Canvas QA Examples

These examples are meant to be walked through in Agent Canvas. Attach this repo
as the workspace, then use `agent-canvas/qa-prompt.md`.

## Example 1: Baseline Behavioral QA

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

## Example 2: Branch With A Safe Product Change

Goal: show how QA changes when the branch changes behavior.

Make a small branch manually, or ask a coding agent to make it:

```text
Add a `/summary?kind=agent` query parameter that returns active counts for
agent identities only.
```

Then ask Agent Canvas to QA the branch.

Expected agent behavior:

- inspect the changed API behavior
- run the existing deterministic QA
- add or run a focused HTTP check for `/summary?kind=agent`
- update the QA report with the new endpoint and evidence
- mark the run `pass`, `fail`, or `partial` based on observed behavior

## Example 3: Intentional Failure Case

Goal: prove the agent reports a real failure instead of smoothing it over.

Make this temporary code change in `app/catalog.py`:

```text
Change the max_risk comparison so exact-boundary identities are excluded.
```

For example, a request with `max_risk=3` should include an identity with
`risk_score=3`. If the code excludes it, the QA run should fail.

Expected agent behavior:

- run the deterministic QA command
- observe the failed boundary behavior
- write the failure into the report
- return `status: fail`
- recommend human review instead of claiming success

## Example 4: Adapt The Skill

Goal: show how this scales to a real repository.

Open `.agents/skills/qa-guide.md` and replace:

- the intent with the product behavior to verify
- the deterministic command with the repo's reliable QA command
- the behavior bullets with real user/API/CLI flows
- the evidence paths with the repo's expected artifacts
- the stop conditions with repo-specific safety limits

Then repeat Example 1.

