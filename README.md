# Agent Canvas QA Hello World

A tiny deterministic repository for showing a simple Agent Canvas QA loop.

The app is an identity catalog with a small HTTP API. The QA story is simple:
verify that the service can filter active agent identities by risk score and
produce evidence that a human reviewer can inspect.

## Why This Repo Exists

Use this when a team wants to understand the workflow before they trust it on a
real repository.

The first proof has two layers:

1. **Agent-Run Behavioral QA**: an agent starts the service, calls real HTTP
   endpoints, validates responses, and writes a report.
2. **Skills-Based QA**: let Agent Canvas use repo-local QA guidance from
   `.agents/skills/qa-guide.md` so the behavior is encoded as reusable project
   knowledge.

The point is to show an agent running software and producing evidence a human
can inspect.

## Repository Shape

```text
app/
  catalog.py          # identity data and filters
  server.py           # standard-library HTTP server
scripts/
  qa_deterministic.py # starts the app, calls endpoints, writes QA evidence
.agents/skills/
  qa-guide.md         # repo-local skill for Agent Canvas QA
agent-canvas/
  qa-prompt.md        # optional reference prompt for scripted/API runs
  examples.md         # walkthrough examples for Agent Canvas
.github/workflows/
  ci.yml              # optional smoke check for the QA runner
```

## Let's Get Started

1. Clone this repo and enter it:

```bash
git clone <repo-url>
cd agent-canvas-qa-hello-world
```

The important files are:

```text
README.md
AGENTS.md
app/
scripts/
.agents/
agent-canvas/
```

2. Open local Agent Canvas.

Start a new conversation and attach this repo as the workspace. Use the absolute
path to your checkout.

If the agent says the workspace is empty, move the checkout to a normal
developer directory outside protected folders such as `Documents`, `Desktop`, or
cloud-synced folders, then attach that path instead.

You should be able to ask the agent:

```text
Read README.md and AGENTS.md. Tell me what this repository is for and what you
would run for a baseline QA check. Do not run commands yet.
```

Expected result:

```text
The agent explains that this is a small HTTP API and identifies
scripts/qa_deterministic.py as the baseline behavioral QA command.
```

3. Use the agent to run the deterministic QA script.

Ask Agent Canvas:

```text
Run the baseline behavioral QA for this repository. Use the checked-in
deterministic QA script, then inspect the report and evidence it creates.
```

Expected result:

```text
The agent runs:
python3 scripts/qa_deterministic.py --run-id qa-001
```

The command should return:

```text
status: pass
artifact: qa-runs/qa-001/qa-report.md
evidence: qa-runs/qa-001/evidence/responses.json
summary: deterministic API behavior verified
next_gate: human-review
```

4. Review the evidence the agent produced.

Open:

```text
qa-runs/qa-001/qa-report.md
qa-runs/qa-001/evidence/responses.json
```

Expected result:

```text
The report lists the endpoints exercised, the behavioral checks performed, the
evidence file, residual risk, and a human-review recommendation.
```

5. Now show the skill-based approach.

The deterministic script proves the agent can run a known workflow. The skill
shows how a repository can teach the agent what QA means without hard-coding
every instruction into the chat.

Ask Agent Canvas:

```text
Read .agents/skills/qa-guide.md and use it as your QA guide for this repository.
Then read agent-canvas/examples.md and explain how you would adapt this pattern
for a different API, CLI, or UI project.
```

Expected result:

```text
The agent summarizes the repo-specific QA rules, the expected evidence contract,
the stop conditions, and which parts a team would replace in another repo.
```

6. Walk through the examples:

```text
agent-canvas/examples.md
```

Expected result:

```text
The same repo can show a baseline pass, a safe branch change, an intentional
failure case, and how to adapt the QA skill for another repository.
```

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
