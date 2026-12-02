#!/usr/bin/env python3
"""Lightweight structure check for the Skills in this repository.

- every skills/*/SKILL.md has frontmatter with name and description
- every relative Markdown link in the repo points to a file that exists
- every references/*.md file under a skill is linked from that skill's SKILL.md
- every project (projects/*/, examples/projects/*/) has brief.md and channel-map.md
- every plan JSON parses; its rules have the required fields and no
  contribution_enabled; each `channel` in rules, plan items and assets is a heading
  in the project's channel-map.md; the weekly playbook's rule JSON equals the plan's;
  content_calendar posts (optional) have the required fields, unique post_ids, a
  valid day, known material_assets, and appear in the matching plan day's posts;
  each plan item's event_name is in rules; each day's date matches week_start
  plus D(n-1); every examples/projects day has opportunity items (projects/
  days without items are a warning, so historical runs are not rewritten)
  (runs that still have a legacy *-summary-*.md are only parsed)
"""
from __future__ import annotations

import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)\s]+)\)")
FENCE = re.compile(r"^(```|~~~).*?^\1", re.S | re.M)  # links inside code fences are templates


def frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}
    out: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


RULE_KEYS = ("event_name", "action_category", "description", "score", "mode", "limit")
POST_KEYS = ("post_id", "channel", "day", "date", "window", "format", "theme", "hook",
             "cta", "materials", "status")
DAYS = {f"D{i}" for i in range(1, 8)}
JSON_BLOCK = re.compile(r"```json\n(.*?)\n```", re.S)


def map_channels(project: Path) -> set[str]:
    path = project / "channel-map.md"
    if not path.exists():
        return set()
    return {
        line[3:].strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.startswith("## ")
    }


def check_projects(errors: list[str], warnings: list[str]) -> None:
    projects = [p for p in ROOT.glob("projects/*") if p.is_dir()]
    projects += [p for p in ROOT.glob("examples/projects/*") if p.is_dir()]
    for project in sorted(projects):
        prel = project.relative_to(ROOT)
        for name in ("brief.md", "channel-map.md"):
            if not (project / name).exists():
                errors.append(f"{prel}: missing {name}")
        channels = map_channels(project)
        for plan_path in sorted(project.glob("runs/*/*-growth-plan-*.json")):
            rel = plan_path.relative_to(ROOT)
            try:
                plan = json.loads(plan_path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as exc:
                errors.append(f"{rel}: invalid JSON ({exc})")
                continue
            if any(plan_path.parent.glob("*-summary-*.md")):
                continue  # legacy run layout, kept as history
            rules = plan.get("rules", [])
            used = []
            for i, rule in enumerate(rules):
                for key in RULE_KEYS:
                    if key not in rule:
                        errors.append(f"{rel}: rules[{i}] missing {key}")
                if "contribution_enabled" in rule:
                    errors.append(f"{rel}: rules[{i}] has contribution_enabled")
                used.append(("rules", rule.get("channel")))
            for asset in plan.get("assets", []):
                used.append(("assets", asset.get("channel")))
            asset_ids = {a.get("asset_id") for a in plan.get("assets", [])}
            day_posts = {d.get("day"): set(d.get("posts") or []) for d in plan.get("plan", [])}
            post_ids: set[str] = set()
            for i, post in enumerate(plan.get("content_calendar", [])):
                for key in POST_KEYS:
                    if key not in post:
                        errors.append(f"{rel}: content_calendar[{i}] missing {key}")
                pid = post.get("post_id")
                if pid in post_ids:
                    errors.append(f"{rel}: duplicate post_id {pid}")
                post_ids.add(pid)
                if post.get("day") not in DAYS:
                    errors.append(f"{rel}: post {pid} has invalid day {post.get('day')}")
                elif pid not in day_posts.get(post.get("day"), set()):
                    errors.append(f"{rel}: post {pid} is not listed in plan {post.get('day')} posts")
                for aid in post.get("material_assets", []):
                    if aid not in asset_ids:
                        errors.append(f"{rel}: post {pid} uses unknown asset {aid}")
                used.append(("content_calendar", post.get("channel")))
            for day, pids in day_posts.items():
                for pid in pids - post_ids:
                    errors.append(f"{rel}: plan {day} lists unknown post {pid}")
            week_start = plan.get("week_start")
            rule_names = {r.get("event_name") for r in rules if r.get("event_name")}
            example_plan = "examples" in rel.parts
            for day in plan.get("plan", []):
                day_id = day.get("day")
                items = day.get("items") or []
                if week_start and day_id in DAYS:
                    try:
                        expected = (
                            date.fromisoformat(str(week_start))
                            + timedelta(days=int(str(day_id)[1:]) - 1)
                        ).isoformat()
                    except ValueError:
                        errors.append(f"{rel}: {day_id} date {day.get('date')} or week_start {week_start} is not a valid date")
                    else:
                        if day.get("date") != expected:
                            errors.append(
                                f"{rel}: {day_id} date {day.get('date')} does not match week_start {week_start} (expected {expected})"
                            )
                if not items:
                    msg = f"{rel}: {day_id} has no opportunity items"
                    if example_plan:
                        errors.append(msg)
                    else:
                        warnings.append(msg)
                for item in items:
                    ev = item.get("event_name")
                    if ev not in rule_names:
                        errors.append(f"{rel}: {day_id} item event_name '{ev}' is not in rules")
                    used.append(("plan", item.get("channel")))
            for where, ch in used:
                if ch is None:
                    warnings.append(f"{rel}: {where} entry without channel")
                elif channels and ch not in channels:
                    errors.append(f"{rel}: channel '{ch}' is not a heading in channel-map.md")
            for md in plan_path.parent.glob("*-growth-playbook-*.md"):
                for block in JSON_BLOCK.findall(md.read_text(encoding="utf-8")):
                    try:
                        data = json.loads(block)
                    except json.JSONDecodeError:
                        continue
                    if isinstance(data, list) and data and "event_name" in data[0]:
                        if data != rules:
                            errors.append(f"{md.relative_to(ROOT)}: rule JSON differs from the plan file")
                        break


def main() -> int:
    errors: list[str] = []
    skills = sorted(ROOT.glob("skills/*/SKILL.md"))
    if not skills:
        errors.append("no skills/*/SKILL.md found")
    for skill in skills:
        rel = skill.relative_to(ROOT)
        fm = frontmatter(skill)
        for key in ("name", "description"):
            if not fm.get(key):
                errors.append(f"{rel}: frontmatter missing {key}")
        if fm.get("name") and fm["name"] != skill.parent.name:
            errors.append(f"{rel}: frontmatter name '{fm['name']}' does not match folder '{skill.parent.name}'")
        body = skill.read_text(encoding="utf-8")
        for ref in sorted((skill.parent / "references").glob("*.md")):
            if f"references/{ref.name}" not in body:
                errors.append(f"{rel}: references/{ref.name} is never linked")

    for md in sorted(ROOT.rglob("*.md")):
        if ".git" in md.parts:
            continue
        text = FENCE.sub("", md.read_text(encoding="utf-8"))
        for target in LINK.findall(text):
            if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                continue
            path = target.split("#", 1)[0]
            if path and not (md.parent / path).exists():
                errors.append(f"{md.relative_to(ROOT)}: broken link {target}")

    warnings: list[str] = []
    check_projects(errors, warnings)
    for w in warnings:
        print("warn:", w)

    if errors:
        print("FAIL")
        for e in errors:
            print("-", e)
        return 1
    print(f"OK ({len(skills)} skills)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
