#!/usr/bin/env python3
"""Run deterministic behavioral QA and write evidence."""

from __future__ import annotations

import argparse
import json
import socket
import subprocess
import sys
import time
from pathlib import Path
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parents[1]


def find_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def fetch_json(url: str) -> object:
    with urlopen(url, timeout=5) as response:
        return json.loads(response.read().decode("utf-8"))


def wait_for_health(base_url: str) -> None:
    last_error: Exception | None = None
    for _ in range(20):
        try:
            payload = fetch_json(f"{base_url}/health")
            if payload == {"status": "ok"}:
                return
        except Exception as exc:  # pragma: no cover - written to report
            last_error = exc
        time.sleep(0.1)
    raise RuntimeError(f"server did not become healthy: {last_error}")


def write_report(
    *,
    run_dir: Path,
    base_url: str,
    responses: dict[str, object],
    checks: list[str],
) -> Path:
    report = run_dir / "qa-report.md"
    report.write_text(
        "\n".join(
            [
                "# QA Report",
                "",
                "status: pass",
                "",
                "## Commands",
                "",
                "- `python3 scripts/qa_deterministic.py --run-id <run-id>`",
                "",
                "## Approach",
                "",
                "The API workflow was chosen because this repository exposes a",
                "small HTTP service and the behavior under review is endpoint",
                "filtering, boundary handling, and active-identity summary output.",
                "",
                "## Service Under Test",
                "",
                f"- `{base_url}`",
                "",
                "## Behavioral Checks",
                "",
                *[f"- {check}" for check in checks],
                "",
                "## Evidence",
                "",
                "- `evidence/responses.json`",
                "",
                "## Residual Risk",
                "",
                "This run exercises a small local API only. It does not validate",
                "authentication, authorization, persistence, distributed systems,",
                "browser behavior, or deployment behavior.",
                "",
                "## Recommendation",
                "",
                "Ready for human review.",
                "",
            ]
        ),
        encoding="utf-8",
    )
    return report


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    run_dir = ROOT / "qa-runs" / args.run_id
    evidence_dir = run_dir / "evidence"
    evidence_dir.mkdir(parents=True, exist_ok=True)

    port = find_free_port()
    base_url = f"http://127.0.0.1:{port}"
    server = subprocess.Popen(
        [sys.executable, "-m", "app.server", "--port", str(port)],
        cwd=ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )

    try:
        wait_for_health(base_url)
        responses = {
            "health": fetch_json(f"{base_url}/health"),
            "agent_low_risk": fetch_json(
                f"{base_url}/identities?kind=agent&max_risk=3"
            ),
            "summary": fetch_json(f"{base_url}/summary"),
        }

        agent_payload = responses["agent_low_risk"]
        if not isinstance(agent_payload, dict):
            raise AssertionError("agent response must be an object")
        identities = agent_payload["identities"]
        ids = {identity["id"] for identity in identities}
        if ids != {"agent-build-001", "agent-qa-001"}:
            raise AssertionError(f"unexpected filtered agent ids: {sorted(ids)}")
        if "agent-prod-legacy" in ids:
            raise AssertionError("suspended legacy agent leaked into active results")

        summary = responses["summary"]
        if summary != {"active_total": 3, "active_agents": 2, "active_humans": 1}:
            raise AssertionError(f"unexpected summary: {summary}")

        evidence_path = evidence_dir / "responses.json"
        evidence_path.write_text(
            json.dumps(responses, indent=2, sort_keys=True),
            encoding="utf-8",
        )
        checks = [
            "`/health` returns `status: ok`.",
            "`/identities?kind=agent&max_risk=3` returns both active agent identities.",
            "Risk threshold includes exact-boundary result `agent-build-001`.",
            "Suspended identity `agent-prod-legacy` is excluded by default.",
            "`/summary` returns expected active identity counts.",
        ]
        report = write_report(
            run_dir=run_dir,
            base_url=base_url,
            responses=responses,
            checks=checks,
        )
        print("status: pass")
        print(f"artifact: {report.relative_to(ROOT)}")
        print(f"evidence: {evidence_path.relative_to(ROOT)}")
        print("summary: deterministic API behavior verified")
        print("next_gate: human-review")
        return 0
    finally:
        server.terminate()
        try:
            server.wait(timeout=5)
        except subprocess.TimeoutExpired:
            server.kill()
            server.wait(timeout=5)


if __name__ == "__main__":
    raise SystemExit(main())
