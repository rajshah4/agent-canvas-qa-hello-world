---
name: qa-guide
description: Repository-specific QA guidance for the Agent Canvas QA hello-world repo.
triggers:
  - /qa-canvas
  - qa changes
  - behavioral qa
---

# QA Playbook

Use this playbook when validating a branch, PR, or local change in this
repository. It tells the QA agent what matters and how to choose a testing
approach.

<!--
ADAPTATION NOTE:
Copy this file into another repository as `.agents/skills/qa-guide.md`, then
replace the app-specific details below. Keep the structure: intent, how to
choose QA, behavior to verify, evidence standard, and stop conditions. That
gives the QA agent a repeatable decision guide while still letting each repo
describe its own setup, risks, and critical user flows.
-->

## Intent

<!--
ADAPTATION NOTE:
Rewrite this section in product terms. Say what behavior the QA agent should
prove by running the software. Good examples: "verify checkout can calculate
tax", "verify the CLI exports JSON", or "verify the API rejects expired tokens".
Avoid broad goals like "test the app"; name the behavior humans care about.
-->

This repo demonstrates a safe Agent Canvas QA loop. The agent should prove that
changed identity-catalog behavior works by running the service and collecting
evidence, not by only reading code.

## How The Agent Should Choose QA

<!--
ADAPTATION NOTE:
Replace this section with the testing choices that make sense for your repo.
Name the available execution paths and tell the agent when to choose each one.
The goal is not to force one script every time; the goal is to help the agent
choose the smallest real workflow that proves the changed behavior.
-->

Start by understanding the change. Choose the smallest real execution path that
proves or disproves the behavior:

- API/backend change: start the service and make HTTP requests.
- CLI change: run the command with realistic arguments and inspect output.
- UI change: open the page, interact with the changed control, and capture
  browser evidence.
- Bug fix: reproduce the bug first when practical, then verify the fixed
  behavior.
- Library or SDK change: write or run a small script that imports and calls the
  changed code.

For this repo, the baseline deterministic workflow is:

```bash
python3 scripts/qa_deterministic.py --run-id qa-001
```

Use that script when you need a repeatable baseline or when the current change
touches the identity-catalog API behavior it covers. Do not treat it as the only
valid QA path. If a change adds new behavior, add a focused request, script, or
manual browser/CLI step that exercises that behavior and include it in the
evidence.

If the selected QA path fails, stop and report `status: fail` or
`status: needs-human` with the failing command, observed behavior, and smallest
useful next action.

## Behavior To Verify

<!--
ADAPTATION NOTE:
Replace these bullets with repo-specific QA scenarios. Write them as observable
outcomes, not implementation details. Include boundary cases, default states,
permissions, empty/error states, and any behavior ordinary tests often miss.
-->

- Default catalog results include active identities only.
- Agent filtering uses `kind=agent`.
- Risk filtering uses integer `max_risk`.
- A risk score exactly equal to `max_risk` must be included.
- Suspended identities must not appear unless explicitly requested.
- `/summary` must count active identities only.

## Evidence Standard

<!--
ADAPTATION NOTE:
Decide what evidence a reviewer should trust. For APIs, use captured requests
and responses. For UI, use screenshots, video, traces, or accessibility-role
selectors. For CLIs, use command transcripts and output files. Keep the artifact
paths stable so CI, PR comments, and humans can find them later.
-->

Write or inspect:

```text
qa-runs/<run-id>/qa-report.md
qa-runs/<run-id>/evidence/responses.json
```

The report must include:

- commands run
- why that QA approach was chosen
- endpoints exercised
- pass/fail result
- evidence path
- residual risk
- merge-readiness recommendation

## Stop Conditions

<!--
ADAPTATION NOTE:
Keep this section strict. QA agents run software, so they need clearer safety
limits than code-review agents. Add project-specific blockers such as external
payment systems, private data, privileged credentials, destructive migrations,
or environments that are not safe to mutate.
-->

Stop and escalate if:

- the service cannot start from documented commands
- Python is missing
- a dependency install would be required
- the requested action would use secrets, production data, deployment,
  merge, approval, or CI bypass
