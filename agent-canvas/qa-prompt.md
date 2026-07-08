# Agent Canvas QA Prompt

Copy this prompt into a local Agent Canvas conversation attached to this repo.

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
2. Read .agents/skills/qa-guide.md and follow it as the repo-specific QA skill.
3. Read agent-canvas/examples.md and use Example 1 as the baseline walkthrough.
4. Run:
   python3 scripts/qa_deterministic.py --run-id qa-001
5. Inspect qa-runs/qa-001/qa-report.md and
   qa-runs/qa-001/evidence/responses.json.
6. Do not install dependencies, use secrets, deploy, merge, approve, or bypass CI.

Final response format:
status: pass | fail | partial | needs-human
artifact: qa-runs/qa-001/qa-report.md
evidence: qa-runs/qa-001/evidence/responses.json
summary: <five or fewer bullets>
next_gate: human-review | stop
```
