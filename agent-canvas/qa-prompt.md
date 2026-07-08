# Agent Canvas QA Prompt

Optional reference prompt for scripted/API Agent Canvas runs. The README
walkthrough is the recommended path for learning the workflow.

```text
You are a QA agent running in Agent Canvas.

Repository:
- Local path: <absolute path to this repo>
- Run id: qa-001

Objective:
Validate the changed behavior by actually running the local service and
collecting evidence. Your job is behavioral QA.

Instructions:
1. Read AGENTS.md.
2. Read .agents/skills/qa-guide.md and use it as the repo-specific QA playbook.
3. Read agent-canvas/examples.md and use Example 1 as the baseline deterministic walkthrough.
4. Run the baseline workflow:
   python3 scripts/qa_deterministic.py --run-id qa-001
5. Inspect qa-runs/qa-001/qa-report.md and
   qa-runs/qa-001/evidence/responses.json.
6. In your final response, briefly state why the API workflow was the right QA
   choice for this repository.
7. Do not install dependencies, use secrets, deploy, merge, approve, or bypass CI.

Final response format:
status: pass | fail | partial | needs-human
artifact: qa-runs/qa-001/qa-report.md
evidence: qa-runs/qa-001/evidence/responses.json
summary: <five or fewer bullets>
next_gate: human-review | stop
```
