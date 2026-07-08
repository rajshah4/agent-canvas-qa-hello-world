"""Small standard-library HTTP API for deterministic QA."""

from __future__ import annotations

import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

from app.catalog import list_identities, summarize_identities


class Handler(BaseHTTPRequestHandler):
    server_version = "AgentCanvasQA/0.1"

    def log_message(self, format: str, *args: object) -> None:
        return

    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            self._send_json({"status": "ok"})
            return
        if parsed.path == "/identities":
            self._handle_identities(parsed.query)
            return
        if parsed.path == "/summary":
            self._send_json(summarize_identities())
            return
        self._send_json({"error": "not found"}, status=404)

    def _handle_identities(self, query: str) -> None:
        params = parse_qs(query)
        kind = _single(params, "kind")
        include_suspended = _single(params, "include_suspended") == "true"
        max_risk_raw = _single(params, "max_risk")
        max_risk = int(max_risk_raw) if max_risk_raw else None
        identities = list_identities(
            kind=kind,
            include_suspended=include_suspended,
            max_risk=max_risk,
        )
        self._send_json({"count": len(identities), "identities": identities})

    def _send_json(self, payload: object, status: int = 200) -> None:
        body = json.dumps(payload, indent=2, sort_keys=True).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


def _single(params: dict[str, list[str]], name: str) -> str | None:
    values = params.get(name)
    return values[0] if values else None


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8080)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"Serving on http://{args.host}:{args.port}", flush=True)
    server.serve_forever()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

