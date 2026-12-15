#!/usr/bin/env python3
"""Push a local OpenNomos project directory to the OpenNomos Cloud workbench.

Zero third-party dependencies (Python 3.10+ standard library only).
Supports either:
  - OPENNOMOS_API_KEY environment variable (API key auth), or
  - --token / OPENNOMOS_SYNC_TOKEN minted by the MCP tool `create_sync_token`
    (for OAuth MCP users without a local API key).

Usage:
  python3 skills/opennomos-playbook/scripts/sync_cloud.py projects/<product>
  python3 skills/opennomos-playbook/scripts/sync_cloud.py projects/<product> --token on_sync_...
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_ENDPOINT = "https://service.opennomos.com/v1/sync/push"
DATE_DIR_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def read_text_if_exists(path: Path) -> str | None:
    if not path.is_file():
        return None
    return path.read_text(encoding="utf-8")


def find_latest_run(project_dir: Path) -> tuple[str | None, str | None, dict | None]:
    runs_dir = project_dir / "runs"
    if not runs_dir.is_dir():
        return None, None, None

    dated_dirs = sorted(
        (d for d in runs_dir.iterdir() if d.is_dir() and DATE_DIR_RE.match(d.name)),
        key=lambda d: d.name,
        reverse=True,
    )
    for run_dir in dated_dirs:
        plan_candidates = sorted(run_dir.glob("*-growth-plan-*.json"))
        playbook_candidates = sorted(run_dir.glob("*-growth-playbook-*.md"))
        if not plan_candidates and not playbook_candidates:
            continue
        week_start = run_dir.name
        playbook_md = (
            playbook_candidates[0].read_text(encoding="utf-8")
            if playbook_candidates
            else None
        )
        plan_json = None
        if plan_candidates:
            raw = plan_candidates[0].read_text(encoding="utf-8")
            try:
                plan_json = json.loads(raw)
            except json.JSONDecodeError as exc:
                raise SystemExit(f"Invalid plan JSON in {plan_candidates[0]}: {exc}") from exc
            if isinstance(plan_json, dict) and isinstance(plan_json.get("week_start"), str):
                if DATE_DIR_RE.match(plan_json["week_start"]):
                    week_start = plan_json["week_start"]
        return week_start, playbook_md, plan_json
    return None, None, None


def collect_daily_files(project_dir: Path, limit: int = 30) -> list[dict[str, str]]:
    daily_dir = project_dir / "daily"
    if not daily_dir.is_dir():
        return []
    entries: list[dict[str, str]] = []
    files = sorted(
        (f for f in daily_dir.glob("*.md") if f.is_file() and DATE_DIR_RE.match(f.stem)),
        key=lambda f: f.stem,
    )[-limit:]
    for f in files:
        entries.append({"date": f.stem, "content": f.read_text(encoding="utf-8")})
    return entries


def build_payload(
    project_dir: Path,
    slug: str | None = None,
    name: str | None = None,
    product_url: str | None = None,
    language: str | None = None,
) -> dict:
    if not project_dir.is_dir():
        raise SystemExit(f"Project directory not found: {project_dir}")

    payload: dict = {"slug": slug or project_dir.name}
    if name:
        payload["name"] = name
    if product_url:
        payload["product_url"] = product_url
    if language:
        payload["output_language"] = language

    brief_md = read_text_if_exists(project_dir / "brief.md")
    if brief_md is not None:
        payload["brief_md"] = brief_md

    channel_map_md = read_text_if_exists(project_dir / "channel-map.md")
    if channel_map_md is not None:
        payload["channel_map_md"] = channel_map_md

    week_start, playbook_md, plan_json = find_latest_run(project_dir)
    if week_start:
        payload["week_start"] = week_start
    if playbook_md is not None:
        payload["playbook_md"] = playbook_md
    if plan_json is not None:
        payload["plan_json"] = plan_json

    daily_files = collect_daily_files(project_dir)
    if daily_files:
        payload["daily_files"] = daily_files

    has_any = any(
        k in payload
        for k in ("brief_md", "channel_map_md", "playbook_md", "plan_json", "daily_files")
    )
    if not has_any:
        raise SystemExit(
            f"No syncable files found in {project_dir} "
            "(expected brief.md, channel-map.md, runs/<date>/*, or daily/<date>.md)."
        )
    return payload


def push_payload(endpoint: str, token: str, payload: dict, timeout: int = 30) -> dict:
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        endpoint,
        data=data,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "opennomos-sync/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read().decode("utf-8")
            return json.loads(body)
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        try:
            err = json.loads(body)
            msg = err.get("message") or body
            code = err.get("code") or str(exc.code)
        except json.JSONDecodeError:
            msg = body or exc.reason
            code = str(exc.code)
        hint = ""
        if exc.code == 401:
            hint = " (Check OPENNOMOS_API_KEY or mint a fresh token via MCP create_sync_token.)"
        raise SystemExit(f"Sync failed ({exc.code} {code}): {msg}{hint}") from exc
    except urllib.error.URLError as exc:
        raise SystemExit(f"Sync request failed: {exc.reason}") from exc


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Push a local OpenNomos project folder to OpenNomos Cloud."
    )
    parser.add_argument("project_dir", help="Path to projects/<product> directory")
    parser.add_argument("--slug", help="Override project slug (defaults to folder name)")
    parser.add_argument("--name", help="Override display name")
    parser.add_argument("--product-url", help="Override product URL")
    parser.add_argument("--language", help="Override output language (e.g. zh, en)")
    parser.add_argument(
        "--token",
        help="Bearer token (OPENNOMOS_API_KEY or short-lived token from MCP create_sync_token)",
    )
    parser.add_argument(
        "--endpoint",
        default=os.environ.get("OPENNOMOS_SYNC_URL", DEFAULT_ENDPOINT),
        help=f"Sync push endpoint (default: {DEFAULT_ENDPOINT})",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print summary of files that would be pushed without uploading",
    )
    args = parser.parse_args(argv)

    project_dir = Path(args.project_dir).resolve()
    payload = build_payload(
        project_dir,
        slug=args.slug,
        name=args.name,
        product_url=args.product_url,
        language=args.language,
    )

    if args.dry_run:
        summary = {
            "slug": payload["slug"],
            "week_start": payload.get("week_start"),
            "has_brief": "brief_md" in payload,
            "has_channel_map": "channel_map_md" in payload,
            "has_playbook": "playbook_md" in payload,
            "has_plan_json": "plan_json" in payload,
            "daily_files": [d["date"] for d in payload.get("daily_files", [])],
            "payload_bytes": len(json.dumps(payload, ensure_ascii=False).encode("utf-8")),
        }
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0

    token = (
        args.token
        or os.environ.get("OPENNOMOS_SYNC_TOKEN")
        or os.environ.get("OPENNOMOS_API_KEY")
    )
    if not token:
        raise SystemExit(
            "Missing authentication token. Either set OPENNOMOS_API_KEY or pass "
            "--token <sync_token> from the MCP tool `create_sync_token`."
        )

    result = push_payload(args.endpoint, token, payload)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    url = result.get("url")
    if url:
        print(f"\nSynced to OpenNomos Cloud: {url}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
