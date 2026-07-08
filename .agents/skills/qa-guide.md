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

<!--
ADAPTATION NOTE:
Copy this file into another repository as `.agents/skills/qa-guide.md`, then
replace the app-specific details below. Keep the structure: intent, deterministic
first step, behavior to verify, evidence standard, and stop conditions. That
gives the QA agent a repeatable contract while still letting each repo describe
its own setup, risks, and critical user flows.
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

## Deterministic First Step

<!--
ADAPTATION NOTE:
Put the cheapest reliable commands here. These should work on a clean checkout
with documented dependencies only. Prefer one focused test command plus one
behavioral smoke command that writes an artifact. If setup needs a service,
provide the exact start command or point to a checked-in wrapper script.
-->

Always run the deterministic checks first:

```bash
python3 -m unittest discover -s tests
python3 scripts/qa_deterministic.py --run-id qa-001
```

If either command fails, stop and report `status: fail` or `status:
needs-human` with the failing command and the smallest useful next action.

## Behavior To Verify

<!--
ADAPTATION NOTE:
Replace these bullets with repo-specific QA scenarios. Write them as observable
outcomes, not implementation details. Include boundary cases, default states,
permissions, empty/error states, and any behavior CI tests often miss.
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
