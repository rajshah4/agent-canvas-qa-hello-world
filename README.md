# Agent Canvas QA Hello World

A tiny deterministic repository for showing a simple Agent Canvas QA loop.

The app is an identity catalog with a small HTTP API. The QA story is simple:
verify that the service can filter active agent identities by risk score and
produce evidence that a human reviewer can inspect.

## Why This Repo Exists

Use this when a team wants to understand the workflow before they trust it on a
real repository.

The first proof has two modes:

1. **Deterministic QA Workflow**: the agent runs a checked-in workflow so the
   mechanics are repeatable: start the service, call real HTTP endpoints, and
   write evidence.
2. **Skill-Guided Open-Ended QA**: the agent reads repo-local QA guidance and
   decides the best testing approach for the change: API requests, CLI commands,
   UI checks, bug reproduction, or a focused script.

The point is to show an agent running software and producing evidence a human
can inspect, while the repo teaches the agent what "good QA" means.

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

For guided scenarios beyond the first run, use
[agent-canvas/examples.md](agent-canvas/examples.md).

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

## Run A Deterministic QA Workflow

Use this first to prove the mechanics. The agent should run one known workflow
and show you the exact evidence it produced.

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

Review the evidence the agent produced:

```text
qa-runs/qa-001/qa-report.md
qa-runs/qa-001/evidence/responses.json
```

The report should list the endpoints exercised, the behavioral checks
performed, the evidence file, residual risk, and a human-review recommendation.

## Let The QA Skill Guide Open-Ended Testing

Use this second to show the scalable pattern. The deterministic script is one
available QA path, but the more important idea is that the repo can teach the
agent how to choose a test approach.

Ask Agent Canvas:

```text
Read .agents/skills/qa-guide.md and use it as your QA playbook for this
repository. Decide how you would test a change in this repo. Explain whether
you would use API requests, CLI commands, UI checks, bug reproduction, a focused
script, or some combination of those. Do not run commands yet.
```

Expected result:

```text
The agent explains that this repo is best validated with API-level behavioral
checks, uses scripts/qa_deterministic.py as the baseline example, and describes
how it would choose other QA approaches for different kinds of changes.
```

Then ask Agent Canvas to apply the playbook:

```text
Use the QA playbook to run the smallest useful QA workflow for the current
repository state. Produce evidence and a pass/fail/partial recommendation.
```

For this repo, the agent will usually choose the deterministic API script
because it is the fastest reliable way to start the service, call the endpoints,
and write evidence. In another repo, the same playbook could lead it to a CLI
command, browser workflow, reproduction script, or SDK import check.

## Walk Through More Examples

Open [agent-canvas/examples.md](agent-canvas/examples.md) after the first
deterministic run.

The examples show a baseline pass, an open-ended API QA choice, a safe product
change, an intentional failure case, and how to adapt the QA playbook for
another repository.

## Optional Scripted Prompt

Open [agent-canvas/qa-prompt.md](agent-canvas/qa-prompt.md) only when you want
to launch the same run through an API or scripted Agent Canvas setup.

The recommended learning path is the conversational walkthrough above, then the
examples document.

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
