"""Identity catalog behavior for the QA hello-world app."""

from __future__ import annotations

IDENTITIES = [
    {
        "id": "human-admin-001",
        "display_name": "Human Admin",
        "kind": "human",
        "status": "active",
        "risk_score": 2,
    },
    {
        "id": "agent-build-001",
        "display_name": "Build Automation Agent",
        "kind": "agent",
        "status": "active",
        "risk_score": 3,
    },
    {
        "id": "agent-qa-001",
        "display_name": "QA Verification Agent",
        "kind": "agent",
        "status": "active",
        "risk_score": 1,
    },
    {
        "id": "agent-prod-legacy",
        "display_name": "Legacy Production Agent",
        "kind": "agent",
        "status": "suspended",
        "risk_score": 5,
    },
]


def list_identities(
    *,
    kind: str | None = None,
    include_suspended: bool = False,
    max_risk: int | None = None,
) -> list[dict[str, object]]:
    """Return identities filtered by status, kind, and risk threshold."""

    results: list[dict[str, object]] = []
    for identity in IDENTITIES:
        if not include_suspended and identity["status"] != "active":
            continue
        if kind is not None and identity["kind"] != kind:
            continue
        if max_risk is not None and int(identity["risk_score"]) > max_risk:
            continue
        results.append(dict(identity))
    return results


def summarize_identities() -> dict[str, int]:
    """Return a small active identity summary for smoke checks."""

    active = list_identities()
    agents = [identity for identity in active if identity["kind"] == "agent"]
    humans = [identity for identity in active if identity["kind"] == "human"]
    return {
        "active_total": len(active),
        "active_agents": len(agents),
        "active_humans": len(humans),
    }

