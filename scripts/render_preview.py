#!/usr/bin/env python3
"""Generate a read-only Stage B workbench preview of a Playbook project.

Markdown and the plan JSON remain the source of truth. The HTML is a
derived view of those files, written only after Stage B (the weekly
playbook and plan). Stage A (brief and channel map only) does not
generate a preview page. Never write status into the preview.

  python3 scripts/render_preview.py projects/<product>
  python3 scripts/render_preview.py --check
  python3 scripts/render_preview.py --check examples/projects/northstar-notes
"""
from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from preview_workbench import render_workbench, stage_a_skip_message

TZ = ZoneInfo("Asia/Shanghai")
RUN_DIR_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})(?:-([a-z]))?$")
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
HEADING_RE = re.compile(r"^(#{1,4})\s+(.+?)\s*$")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
CHECK_RE = re.compile(r"^(\s*)[-*]\s+\[([ xX])\]\s+(.*)$")
UL_RE = re.compile(r"^(\s*)[-*]\s+(.*)$")
OL_RE = re.compile(r"^(\s*)\d+\.\s+(.*)$")

I18N = {
    "zh": {
        "today_tab": "今日",
        "week_tab": "本周",
        "opps_tab": "机会",
        "drafts_tab": "稿件",
        "playbook_tab": "Playbook",
        "readonly": "预览只读。改状态请改源文件，或告诉你的 Agent。",
        "generated": "生成于",
        "sources": "真源文件",
        "sources_note": "下面的链接在仓库的 preview/ 目录打开时可用。",
        "week_select": "周计划",
        "latest": "当前",
        "viewing": "正在查看",
        "today_is": "今天是",
        "not_today": "当前查看的不是今天。",
        "historical_week": "这是一份历史周计划。",
        "goal": "增长目标",
        "bottleneck": "卡点",
        "confirm": "待确认",
        "actions": "今日行动",
        "opp_items": "计划处理的机会类型",
        "assets": "到期资产",
        "posts": "当日稿件",
        "check": "当天检查",
        "prep": "准备",
        "daily_record": "当日记录",
        "no_daily": "这一天没有 daily 记录。",
        "no_plan_day": "这一天没有周计划条目。",
        "no_runs": "还没有周计划。预览只在第二阶段写出 Playbook 之后生成。",
        "no_plan_json": "这次运行没有计划 JSON，本周和今日按计划无法展开；Playbook 原文仍可看。",
        "unrecorded": "未记录",
        "themes": "机会类型（搜索主题）",
        "themes_help": "这些是本周要寻找或处理的机会类型，不是已经找到的具体帖子。",
        "real": "已记录的真实机会",
        "real_help": "只显示计划日志里写下的条目。没有日志就不标进度。",
        "real_none": "这一天的计划日志里，还没有记下具体机会。",
        "daily_not_log": "下面是当天 daily 里写下的内容，不作进度判断。",
        "copy": "复制",
        "copied": "已复制",
        "copy_manual": "复制未成功，请手动复制下面的文本。",
        "draft_empty": "没有记下草稿。",
        "no_posts": "本周没有内容日历条目。",
        "no_assets": "本周没有一次性资产条目。",
        "related": "关联",
        "theme": "主题",
        "day": "日",
        "channel": "渠道",
        "status": "状态",
        "channels_week": "本周渠道",
        "channels_map": "渠道地图总览",
        "metrics": "目标与计量",
        "week_strip": "7 天计划",
        "rules_note": "规则原文在计划 JSON 里；这里按机会类型展示。",
        "playbook_json_note": "规则集已在「机会」页按类型展示，源数据见计划 JSON。",
        "source_playbook": "周 Playbook",
        "source_plan": "计划 JSON",
        "source_daily": "当日记录",
        "source_brief": "简报",
        "source_map": "渠道地图",
        "handled": "已处理",
        "skipped": "已跳过",
        "none": "无合格",
        "published": "已发布",
        "moved": "已改期",
        "dropped": "已放弃",
        "planned": "已计划",
        "score": "分",
        "limit": "建议条数",
        "max_hits": "建议处理",
        "where": "在哪",
        "how": "怎么处理",
        "open_source": "打开来源",
        "empty_section": "这一节没有可展示的内容。",
        "noscript": "复制稿件需要 JavaScript。没有脚本时，仍可用左侧入口查看只读内容。",
        "brief_tab": "简报",
        "channels_tab": "渠道",
        "confirm_tab": "待确认",
        "stage_a_title": "第一阶段",
        "stage_a_note": "第一阶段不生成预览页。预览只在第二阶段写出本周 Playbook 之后生成。",
        "channels_note": "下面是渠道地图里的适合渠道。理由、线索和行动建议来自原文，状态也不另作判断。",
        "confirm_note": "这些是简报和渠道地图里仍待确认的事项。改状态请改源文件，或告诉你的 Agent。「待确认」不是「做」。",
        "pending_channels": "待确认的渠道",
        "brief_confirm": "简报中的假设与待确认",
        "why": "为什么可能有用",
        "no_brief": "没有简报。",
        "no_channels": "没有渠道地图。",
        "jump": "查看详情",
        "channel_toc": "渠道列表",
        "copy_draft": "复制稿件",
        "readonly_short": "只读原型",
        "cutoff_note": "记录截至 {date}，不是今天的待办",
        "plan_week_note": "计划周 {start} 至 {end}；尚无执行记录",
        "project_kind": "项目",
        "nav_aria": "工作",
        "nav_profile": "产品档案",
        "nav_channels": "渠道",
        "nav_opportunities": "机会",
        "nav_plan": "执行计划",
        "heading_goals": "目标与基线",
        "heading_position": "定位",
        "heading_stage": "阶段",
        "heading_sources": "完整资料",
        "pos_product": "产品",
        "pos_who": "谁付钱、谁使用",
        "pos_icp": "ICP",
        "pos_job": "要完成的事",
        "measured_through": "截至 {date} 已记下的数字",
        "no_snapshot_numbers": "这一周的快照里，没有可展示的已测数字。",
        "not_recorded": "未记录",
        "stage_channels": "渠道确认",
        "stage_week": "当前周计划",
        "stage_daily": "最后日报",
        "stage_bottleneck": "当前卡点",
        "doc_brief": "项目简报",
        "doc_map": "渠道地图",
        "doc_playbook": "当周 Playbook",
        "status_do": "做",
        "status_pending": "待确认",
        "status_later": "以后再说",
        "status_dont": "不做",
        "status_other": "其他",
        "group_do": "要做",
        "group_pending": "待确认",
        "group_later": "以后再说",
        "group_dont": "不做",
        "group_other": "其他",
        "strategy": "策略",
        "this_week": "本周安排",
        "no_week_items": "本周计划里没有排到这个渠道的机会、稿件或资产。",
        "progress": "已记下的进展",
        "group_recorded": "已记录",
        "group_drafts": "已写好的回复",
        "ready_to_send": "待手发",
        "group_themes": "本周机会",
        "recorded": "已记录",
        "this_week_pill": "本周",
        "no_opportunities": "这一周还没有写下机会主题，计划日志里也还没有具体条目。",
        "open_action": "打开行动",
        "why_related": "为什么相关",
        "what_was_done": "做了什么",
        "result": "结果",
        "opportunity_theme": "机会主题",
        "opportunity_items": "机会项",
        "group_days": "按天",
        "no_plan_days": "没有 D1–D7 计划。",
        "pill_daily": "有日报",
        "pill_no_daily": "无日报",
        "day_items": "机会安排",
        "no_day_items": "这一天没有机会项。",
        "day_posts": "稿件",
        "day_assets": "一次性资产",
        "day_prep": "准备与检查",
        "day_log": "当天日志",
        "day_daily": "当日记录",
        "post_planned": "计划中，尚无发出记录",
        "hook": "钩子",
        "draft": "稿件",
        "week_review": "本周回看",
        "review_happened": "已经记下",
        "review_numbers": "读到的数",
        "review_gaps": "没有日报的日期",
        "review_note": "只列出源文件里已经写下的记录；没有的结果不写成 0。",
        "no_log": "这一周的计划日志还是空的。",
        "field": "项目",
        "record": "记录",
    },
    "en": {
        "today_tab": "Today",
        "week_tab": "This week",
        "opps_tab": "Opportunities",
        "drafts_tab": "Drafts",
        "playbook_tab": "Playbook",
        "readonly": "Read-only preview. Change status in the source files, or tell your agent.",
        "generated": "Generated",
        "sources": "Source files",
        "sources_note": "These links work when the file is opened from the repo's preview/ folder.",
        "week_select": "Weekly plan",
        "latest": "current",
        "viewing": "Viewing",
        "today_is": "Today is",
        "not_today": "The date you are viewing is not today.",
        "historical_week": "This is a historical weekly plan.",
        "goal": "Growth goal",
        "bottleneck": "Bottleneck",
        "confirm": "Please confirm",
        "actions": "Today's actions",
        "opp_items": "Opportunity types to handle",
        "assets": "Assets due",
        "posts": "Posts due",
        "check": "Check today",
        "prep": "Prep",
        "daily_record": "Daily record",
        "no_daily": "No daily file for this date.",
        "no_plan_day": "No plan row for this date.",
        "no_runs": "No weekly plan yet. A preview is written only after Stage B produces the playbook.",
        "no_plan_json": "This run has no plan JSON, so Today and This week cannot be expanded; the Playbook text is still available.",
        "unrecorded": "Not recorded",
        "themes": "Opportunity types (search themes)",
        "themes_help": "These are the kinds of opportunities to look for this week, not specific posts already found.",
        "real": "Recorded opportunities",
        "real_help": "Only log entries already written in the plan file. No log means no progress is shown.",
        "real_none": "The plan log has no opportunity entries for this day.",
        "daily_not_log": "Text from that day's daily file is below. It is not treated as progress.",
        "copy": "Copy",
        "copied": "Copied",
        "copy_manual": "Copy did not succeed. Select and copy the text below.",
        "draft_empty": "No draft was recorded.",
        "no_posts": "No content-calendar entries this week.",
        "no_assets": "No one-off assets this week.",
        "related": "Related",
        "theme": "Theme",
        "day": "Day",
        "channel": "Channel",
        "status": "Status",
        "channels_week": "Channels this week",
        "channels_map": "Channel map overview",
        "metrics": "Goal and metrics",
        "week_strip": "7-day plan",
        "rules_note": "The rule JSON lives in the plan file; types are shown here as cards.",
        "playbook_json_note": "The rule set is shown as types on the Opportunities tab. Source data is in the plan JSON.",
        "source_playbook": "Weekly playbook",
        "source_plan": "Plan JSON",
        "source_daily": "Daily record",
        "source_brief": "Brief",
        "source_map": "Channel map",
        "handled": "Handled",
        "skipped": "Skipped",
        "none": "None found",
        "published": "Published",
        "moved": "Moved",
        "dropped": "Dropped",
        "planned": "Planned",
        "score": "score",
        "limit": "suggested count",
        "max_hits": "suggested",
        "where": "Where",
        "how": "How",
        "open_source": "Open source",
        "empty_section": "Nothing to show in this section.",
        "noscript": "Copying drafts needs JavaScript. The read-only pages still work from the left-hand nav.",
        "brief_tab": "Brief",
        "channels_tab": "Channels",
        "confirm_tab": "To confirm",
        "stage_a_title": "Stage A",
        "stage_a_note": "Stage A does not write a preview page. The preview is generated only after Stage B produces the weekly playbook.",
        "channels_note": "Channels below are from the channel map. Reasons, leads, and suggested actions come from the source text. Statuses are not reinterpreted.",
        "confirm_note": "These items are still marked to confirm in the brief or channel map. Change status in the source files, or tell your agent. “To confirm” is not “do”.",
        "pending_channels": "Channels to confirm",
        "brief_confirm": "Assumptions and items to confirm in the brief",
        "why": "Why it may work",
        "no_brief": "No brief file.",
        "no_channels": "No channel map.",
        "jump": "View details",
        "channel_toc": "Channel list",
        "copy_draft": "Copy draft",
        "readonly_short": "Read-only preview",
        "cutoff_note": "Records through {date}, not today's to-do list",
        "plan_week_note": "Plan week {start} to {end}; no execution records yet",
        "project_kind": "Project",
        "nav_aria": "Work",
        "nav_profile": "Product brief",
        "nav_channels": "Channels",
        "nav_opportunities": "Opportunities",
        "nav_plan": "Execution plan",
        "heading_goals": "Goals and baseline",
        "heading_position": "Positioning",
        "heading_stage": "Stage",
        "heading_sources": "Source files",
        "pos_product": "Product",
        "pos_who": "Who pays and who uses",
        "pos_icp": "ICP",
        "pos_job": "Job to be done",
        "measured_through": "Numbers recorded through {date}",
        "no_snapshot_numbers": "The week's snapshot has no measured numbers to show.",
        "not_recorded": "Not recorded",
        "stage_channels": "Channel confirmation",
        "stage_week": "Current weekly plan",
        "stage_daily": "Last daily",
        "stage_bottleneck": "Current bottleneck",
        "doc_brief": "Project brief",
        "doc_map": "Channel map",
        "doc_playbook": "This week's playbook",
        "status_do": "do",
        "status_pending": "to confirm",
        "status_later": "later",
        "status_dont": "don't",
        "status_other": "other",
        "group_do": "Do",
        "group_pending": "To confirm",
        "group_later": "Later",
        "group_dont": "Don't",
        "group_other": "Other",
        "strategy": "Strategy",
        "this_week": "This week",
        "no_week_items": "This week's plan has no opportunity, post, or asset on this channel.",
        "progress": "Recorded progress",
        "group_recorded": "Recorded",
        "group_drafts": "Prepared replies",
        "ready_to_send": "Ready to send",
        "group_themes": "This week's opportunities",
        "recorded": "Recorded",
        "this_week_pill": "This week",
        "no_opportunities": "This week has no opportunity themes, and the plan log has no entries yet.",
        "open_action": "Open action",
        "why_related": "Why it is relevant",
        "what_was_done": "What was done",
        "result": "Result",
        "opportunity_theme": "Opportunity theme",
        "opportunity_items": "Opportunity items",
        "group_days": "By day",
        "no_plan_days": "No D1–D7 plan.",
        "pill_daily": "Daily recorded",
        "pill_no_daily": "No daily",
        "day_items": "Opportunity items",
        "no_day_items": "No opportunity items on this day.",
        "day_posts": "Posts",
        "day_assets": "One-off assets",
        "day_prep": "Prep and check",
        "day_log": "Log for this day",
        "day_daily": "Daily record",
        "post_planned": "Planned; no publish record yet",
        "hook": "Hook",
        "draft": "Draft",
        "week_review": "Week review",
        "review_happened": "Already recorded",
        "review_numbers": "Recorded numbers",
        "review_gaps": "Dates with no daily file",
        "review_note": "Only facts already written in the source files. Missing results are not written as zero.",
        "no_log": "The plan log for this week is still empty.",
        "field": "Field",
        "record": "Record",
    },
}

SECTION_ALIASES = {
    "stage": ("当前阶段", "current stage"),
    "channels": ("本周渠道", "channels this week"),
    "opportunities": ("本周机会", "opportunities this week"),
    "metrics": ("目标与计量", "goal and metrics"),
    "rules": ("规则集", "rule set"),
    "plan": ("7 天计划", "7-day plan"),
    "calendar": ("内容日历", "content calendar"),
    "assets": ("一次性资产", "one-off assets"),
    "confirm": ("需要你确认", "please confirm"),
    "sources": ("来源", "sources"),
}

def esc(text: str) -> str:
    return html.escape(text or "", quote=True)


def parse_date(value: str | None) -> date | None:
    if not value or not ISO_DATE_RE.match(value):
        return None
    y, m, d = map(int, value.split("-"))
    return date(y, m, d)


def iso(d: date | None) -> str | None:
    return d.isoformat() if d else None


def add_days(d: date, n: int) -> date:
    return d + timedelta(days=n)


def run_sort_key(name: str) -> tuple:
    m = RUN_DIR_RE.match(name)
    if not m:
        return (name, "")
    return (m.group(1), m.group(2) or "")


def sanitize_url(url: str) -> str | None:
    if not url:
        return None
    url = url.strip()
    if url.startswith("#"):
        return url
    if re.match(r"^(https?:|mailto:)", url, re.I):
        return url
    if re.match(r"^[a-z][a-z0-9+.-]*:", url, re.I):
        return None
    if url.startswith("//"):
        return None
    return url


def relpath(target: Path, start: Path) -> str:
    return Path(os.path.relpath(target, start)).as_posix()


def rewrite_url(url: str, source_file: Path, preview_dir: Path) -> str | None:
    raw = sanitize_url(url)
    if raw is None:
        return None
    if raw.startswith("#") or re.match(r"^(https?:|mailto:)", raw, re.I):
        return raw
    path, frag = (raw.split("#", 1) + [""])[:2]
    if not path:
        return "#" + frag if frag else raw
    dest = (source_file.parent / path).resolve()
    out = relpath(dest, preview_dir)
    return f"{out}#{frag}" if frag else out


def inline_md(text: str, source_file: Path | None, preview_dir: Path | None) -> str:
    """Safely render inline Markdown: code, links, and **bold** (bold may wrap the others)."""
    s = text or ""
    out: list[str] = []
    i = 0
    n = len(s)
    while i < n:
        ch = s[i]
        if ch == "`":
            j = s.find("`", i + 1)
            if j != -1:
                out.append(f"<code>{esc(s[i + 1:j])}</code>")
                i = j + 1
                continue
        if s.startswith("**", i):
            j = s.find("**", i + 2)
            if j != -1:
                out.append("<strong>" + inline_md(s[i + 2:j], source_file, preview_dir) + "</strong>")
                i = j + 2
                continue
        if ch == "[":
            m = MD_LINK_RE.match(s, i)
            if m:
                href = m.group(2).strip()
                if source_file is not None and preview_dir is not None:
                    href = rewrite_url(href, source_file, preview_dir)
                else:
                    href = sanitize_url(href)
                label = inline_md(m.group(1), source_file, preview_dir)
                if href:
                    extra = ' target="_blank" rel="noopener noreferrer"' if re.match(r"^(https?:|mailto:)", href, re.I) else ""
                    out.append(f'<a href="{esc(href)}"{extra}>{label}</a>')
                else:
                    out.append(label)
                i = m.end()
                continue
        out.append(esc(ch))
        i += 1
    return "".join(out)



def md_to_html(text: str, source_file: Path | None = None, preview_dir: Path | None = None, skip_rule_json: bool = False, lang: str = "zh") -> str:
    text = (text or "").replace("\r\n", "\n")
    blocks: list[str] = []
    lines = text.split("\n")
    i = 0
    buf: list[str] = []

    def flush_buf() -> None:
        nonlocal buf
        if buf:
            blocks.append(_md_blocks("\n".join(buf), source_file, preview_dir))
            buf = []

    while i < len(lines):
        if lines[i].startswith("```"):
            flush_buf()
            lang_fence = lines[i][3:].strip()
            i += 1
            body: list[str] = []
            while i < len(lines) and not lines[i].startswith("```"):
                body.append(lines[i])
                i += 1
            if i < len(lines):
                i += 1
            raw = "\n".join(body)
            if skip_rule_json and lang_fence.lower() == "json" and '"event_name"' in raw:
                note = I18N.get(lang, I18N["zh"])["playbook_json_note"]
                blocks.append(
                    f'<p class="note">{esc(note)}</p>'
                    f'<details class="raw-json"><summary>JSON</summary><pre><code>{esc(raw)}</code></pre></details>'
                )
            else:
                blocks.append(f"<pre><code>{esc(raw)}</code></pre>")
            continue
        buf.append(lines[i])
        i += 1
    flush_buf()
    return "\n".join(b for b in blocks if b)


def _is_new_md_block(line: str) -> bool:
    if not line.strip():
        return True
    if HEADING_RE.match(line) or CHECK_RE.match(line) or UL_RE.match(line) or OL_RE.match(line):
        return True
    if line.startswith((">", "```", "~~~", "|")):
        return True
    if line.strip() in ("---", "***"):
        return True
    return False


def _consume_wrapped_lines(lines: list[str], i: int, parts: list[str]) -> int:
    """Append indented or lazy continuation lines onto the current block."""
    while i < len(lines) and not _is_new_md_block(lines[i]):
        parts.append(lines[i].strip())
        i += 1
    return i


def _md_blocks(text: str, source_file: Path | None, preview_dir: Path | None) -> str:
    def inl(s: str) -> str:
        return inline_md(s, source_file, preview_dir)

    lines = text.split("\n")
    out: list[str] = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        hm = HEADING_RE.match(line)
        if hm:
            level = min(len(hm.group(1)), 4)
            out.append(f"<h{level}>{inl(hm.group(2))}</h{level}>")
            i += 1
            continue
        if line.strip() in ("---", "***"):
            out.append("<hr>")
            i += 1
            continue
        if line.startswith(">"):
            q: list[str] = []
            while i < len(lines) and lines[i].startswith(">"):
                q.append(lines[i].lstrip(">").strip())
                i += 1
            out.append(f"<blockquote>{inl(' '.join(q))}</blockquote>")
            continue
        if "|" in line and i + 1 < len(lines) and re.match(r"^\s*\|?\s*[-: ]+\|", lines[i + 1]):
            table = [line]
            i += 1
            while i < len(lines) and "|" in lines[i]:
                table.append(lines[i])
                i += 1
            out.append(_md_table(table, inl))
            continue
        if CHECK_RE.match(line) or UL_RE.match(line) or OL_RE.match(line):
            items: list[str] = []
            ordered = bool(OL_RE.match(line))
            while i < len(lines):
                cm = CHECK_RE.match(lines[i])
                um = UL_RE.match(lines[i])
                om = OL_RE.match(lines[i])
                if cm:
                    parts = [cm.group(3)]
                    i += 1
                    i = _consume_wrapped_lines(lines, i, parts)
                    box = "☑" if cm.group(2).lower() == "x" else "☐"
                    items.append(f"{box} {inl(' '.join(parts))}")
                elif om and ordered:
                    parts = [om.group(2)]
                    i += 1
                    i = _consume_wrapped_lines(lines, i, parts)
                    items.append(inl(" ".join(parts)))
                elif um and not ordered:
                    parts = [um.group(2)]
                    i += 1
                    i = _consume_wrapped_lines(lines, i, parts)
                    items.append(inl(" ".join(parts)))
                else:
                    break
                # Blanks between items stay in the list if the next non-empty line is another item.
                j = i
                while j < len(lines) and not lines[j].strip():
                    j += 1
                if j < len(lines) and (
                    CHECK_RE.match(lines[j])
                    or (ordered and OL_RE.match(lines[j]))
                    or ((not ordered) and UL_RE.match(lines[j]))
                ):
                    i = j
            tag = "ol" if ordered else "ul"
            lis = "".join(f"<li>{body}</li>" for body in items)
            out.append(f"<{tag}>{lis}</{tag}>")
            continue
        para = [line]
        i += 1
        while (
            i < len(lines)
            and lines[i].strip()
            and not HEADING_RE.match(lines[i])
            and not lines[i].startswith((">", "```", "|", "-", "*"))
            and not OL_RE.match(lines[i])
        ):
            para.append(lines[i])
            i += 1
        out.append(f"<p>{inl(' '.join(para))}</p>")
    return "\n".join(out)


def _md_table(rows: list[str], inl) -> str:
    def cells(row: str) -> list[str]:
        row = row.strip()
        if row.startswith("|"):
            row = row[1:]
        if row.endswith("|"):
            row = row[:-1]
        return [c.strip() for c in row.split("|")]

    header = cells(rows[0])
    body_rows = [cells(r) for r in rows[2:]]
    thead = "<tr>" + "".join(f"<th>{inl(c)}</th>" for c in header) + "</tr>"
    tbody = "".join("<tr>" + "".join(f"<td>{inl(c)}</td>" for c in r) + "</tr>" for r in body_rows)
    return f'<div class="table-wrap"><table>{thead}{tbody}</table></div>'

def split_sections(md: str) -> list[tuple[str, str]]:
    lines = md.replace("\r\n", "\n").split("\n")
    sections: list[tuple[str, str]] = []
    current = "title"
    buf: list[str] = []
    fence: str | None = None
    for line in lines:
        stripped = line.strip()
        if fence:
            buf.append(line)
            if stripped.startswith(fence):
                fence = None
            continue
        if stripped.startswith("```") or stripped.startswith("~~~"):
            fence = "```" if stripped.startswith("```") else "~~~"
            buf.append(line)
            continue
        if line.startswith("## "):
            sections.append((current, "\n".join(buf).strip()))
            current = line[3:].strip()
            buf = []
        else:
            buf.append(line)
    sections.append((current, "\n".join(buf).strip()))
    return sections


def section_kind(title: str) -> str | None:
    t = title.strip().lower()
    for kind, aliases in SECTION_ALIASES.items():
        if t in {a.lower() for a in aliases} or t.startswith(aliases[0].lower()) or t.startswith(aliases[1].lower()):
            return kind
    return None


def first_heading(md: str) -> str:
    for line in md.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return ""


def detect_lang(playbook_md: str | None, channel_md: str | None = None) -> str:
    sample = (playbook_md or "") + "\n" + (channel_md or "")
    if re.search(r"^## (当前阶段|本周渠道|本周机会|7 天计划)", sample, re.M):
        return "zh"
    if re.search(r"^## (Current stage|Channels this week|Opportunities this week|7-day plan)", sample, re.M):
        return "en"
    if re.search(r"[一-龥]", sample):
        return "zh"
    return "en"


def parse_opportunity_themes(section_md: str, source_file: Path, preview_dir: Path) -> list[dict]:
    themes: list[dict] = []
    item_re = re.compile(r"^\s*\d+\.\s+\*\*(.+?)\*\*\s*[—–:：-]\s*(.*)$")
    lines = section_md.replace("\r\n", "\n").split("\n")
    i = 0
    while i < len(lines):
        m = item_re.match(lines[i])
        if not m:
            i += 1
            continue
        name = m.group(1).strip()
        parts = [m.group(2).strip()]
        i += 1
        i = _consume_wrapped_lines(lines, i, parts)
        rest = " ".join(p for p in parts if p).strip()
        links = []
        for lm in MD_LINK_RE.finditer(rest):
            href = rewrite_url(lm.group(2), source_file, preview_dir)
            if href:
                links.append({"label": lm.group(1), "href": href})
        themes.append({
            "name": name,
            "text": rest,
            "html": inline_md(f"**{name}** — {rest}", source_file, preview_dir),
            "links": links,
        })
    return themes


def parse_confirm_items(section_md: str, source_file: Path, preview_dir: Path) -> list[dict]:
    items: list[dict] = []
    for line in section_md.splitlines():
        m = CHECK_RE.match(line)
        if m:
            items.append({
                "checked": m.group(2).lower() == "x",
                "text": m.group(3).strip(),
                "html": inline_md(m.group(3).strip(), source_file, preview_dir),
            })
            continue
        m = UL_RE.match(line)
        if m:
            items.append({
                "checked": False,
                "text": m.group(2).strip(),
                "html": inline_md(m.group(2).strip(), source_file, preview_dir),
            })
    return items


def parse_stage(section_md: str) -> dict:
    out = {"conclusion": "", "since_last": "", "bottleneck": "", "raw": section_md}
    prefixes = (
        ("conclusion", ("一句话结论：", "一句话结论:", "In one sentence:", "In one sentence：")),
        ("since_last", ("和上次比：", "和上次比:", "Since last time:", "Since last time：")),
        ("bottleneck", ("卡点：", "卡点:", "Bottleneck:", "Bottleneck：")),
    )
    lines = section_md.replace("\r\n", "\n").split("\n")
    i = 0
    current: str | None = None
    parts: list[str] = []

    def flush() -> None:
        nonlocal current, parts
        if current:
            out[current] = " ".join(p for p in parts if p).strip()
        current = None
        parts = []

    while i < len(lines):
        raw = lines[i]
        s = re.sub(r"^[-*]\s+", "", raw).strip()
        # Unwrap a leading **label** (keep the inner text, including any colon).
        s = re.sub(r"^\*\*([^*]+)\*\*\s*", r"\1 ", s, count=1).strip()
        matched = False
        for key, keys in prefixes:
            for k in keys:
                if s.startswith(k):
                    flush()
                    current = key
                    parts = [s[len(k):].strip()]
                    i += 1
                    i = _consume_wrapped_lines(lines, i, parts)
                    matched = True
                    break
            if matched:
                break
        if not matched:
            i += 1
    flush()
    return out


def parse_overview_table(channel_md: str) -> list[dict]:
    body = ""
    for title, content in split_sections(channel_md):
        if title.strip() in ("总览", "Overview"):
            body = content
            break
    if not body:
        return []
    rows: list[dict] = []
    lines = [ln for ln in body.splitlines() if "|" in ln]
    if len(lines) < 2:
        return []
    for line in lines[2:]:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 2:
            continue
        rows.append({
            "name": cells[0],
            "status": cells[1] if len(cells) > 1 else "",
            "play": cells[2] if len(cells) > 2 else "",
            "leads": cells[3] if len(cells) > 3 else "",
        })
    return rows



def split_h3(md: str) -> tuple[str, list[tuple[str, str]]]:
    lines = md.replace("\r\n", "\n").split("\n")
    pre: list[str] = []
    subs: list[tuple[str, str]] = []
    current: str | None = None
    buf: list[str] = []
    for line in lines:
        if line.startswith("### "):
            if current is None:
                pre = buf
            else:
                subs.append((current, "\n".join(buf).strip()))
            current = line[4:].strip()
            buf = []
        else:
            buf.append(line)
    if current is None:
        return "\n".join(buf).strip(), []
    subs.append((current, "\n".join(buf).strip()))
    return "\n".join(pre).strip(), subs


CHANNEL_META = (
    ("status", ("状态：", "状态:", "Status:", "Status：")),
    ("why", ("为什么可能有用：", "为什么可能有用:", "Why it may work:", "Why it may work：")),
)

CHANNEL_SUB_ALIASES = {
    "plays": ("增长方案", "growth plays"),
    "leads": ("线索", "leads"),
    "items": ("执行项", "executable items"),
    "searched": ("搜过什么", "what was searched"),
    "owned": ("自有发布", "owned publishing"),
}


def channel_sub_kind(title: str) -> str | None:
    t = title.strip().lower()
    for kind, aliases in CHANNEL_SUB_ALIASES.items():
        if t in {a.lower() for a in aliases}:
            return kind
    return None


def parse_prefixed_fields(text: str) -> tuple[dict[str, str], str]:
    fields: dict[str, str] = {}
    leftover: list[str] = []
    current_key: str | None = None
    parts: list[str] = []

    def flush() -> None:
        nonlocal current_key, parts
        if current_key:
            fields[current_key] = "\n".join(p for p in parts if p is not None).strip()
        current_key = None
        parts = []

    for line in text.splitlines():
        matched: tuple[str, str] | None = None
        if re.match(r"^[-*]\s+", line):
            body = re.sub(r"^[-*]\s+", "", line)
            for key, keys in CHANNEL_META:
                for k in keys:
                    if body.startswith(k):
                        matched = (key, body[len(k):].strip())
                        break
                if matched:
                    break
        if matched:
            flush()
            current_key, first = matched
            parts = [first]
            continue
        if current_key:
            if line.startswith(" ") or line.startswith("\t"):
                parts.append(line.strip())
                continue
            if line.strip() and not re.match(r"^[-*]\s+", line) and not line.startswith("#"):
                parts.append(line.strip())
                continue
            flush()
        leftover.append(line)
    flush()
    return fields, "\n".join(leftover).strip()


def slugify(name: str, used: set[str]) -> str:
    s = re.sub(r"[^\w\-一-龥]+", "-", name, flags=re.UNICODE).strip("-").lower()
    s = s or "channel"
    base = s
    n = 2
    while s in used:
        s = f"{base}-{n}"
        n += 1
    used.add(s)
    return s


def is_brief_confirm_title(title: str) -> bool:
    t = title.strip()
    tl = t.lower()
    if t in ("假设与待确认", "假设和待确认", "待确认"):
        return True
    keys = ("待确认", "to confirm", "please confirm", "assumptions and confirm")
    return any(k in t or k in tl for k in keys)


def parse_brief(md: str, path: Path | None, preview_dir: Path | None, lang: str) -> dict:
    sections: list[dict] = []
    confirm = None
    lede_html = ""
    for title, body in split_sections(md or ""):
        if title == "title":
            rest = "\n".join(ln for ln in body.splitlines() if not ln.startswith("# ")).strip()
            if rest:
                lede_html = md_to_html(rest, path, preview_dir, lang=lang)
            continue
        html = md_to_html(body, path, preview_dir, lang=lang) if body else ""
        kind = "confirm" if is_brief_confirm_title(title) else "normal"
        sections.append({"title": title, "html": html, "kind": kind})
        if kind == "confirm" and confirm is None:
            confirm = {
                "title": title,
                "html": html,
                "items": parse_confirm_items(body, path, preview_dir),
            }
    return {
        "title": first_heading(md or ""),
        "lede_html": lede_html,
        "sections": sections,
        "confirm": confirm,
    }


def is_channel_map_meta(title: str) -> bool:
    t = title.strip().lower()
    if title in ("title", "总览", "Overview"):
        return True
    if t in ("更新记录", "update log", "changelog") or title in ("更新记录",):
        return True
    return False


def parse_channel_sections(md: str, path: Path | None, preview_dir: Path | None, lang: str, overview: list[dict] | None = None) -> tuple[list[dict], list[dict]]:
    channels: list[dict] = []
    notes: list[dict] = []
    used: set[str] = set()
    overview_names = {row.get("name") or "" for row in (overview or [])}
    for title, body in split_sections(md or ""):
        if is_channel_map_meta(title) or not title:
            if title not in ("title", "总览", "Overview") and body:
                notes.append({
                    "title": title,
                    "html": md_to_html(body, path, preview_dir, lang=lang),
                })
            continue
        pre, subs = split_h3(body)
        fields, leftover = parse_prefixed_fields(pre)
        status = fields.get("status") or ""
        why = fields.get("why") or ""
        why_html = inline_md(why, path, preview_dir) if why else ""
        intro_html = md_to_html(leftover, path, preview_dir, lang=lang) if leftover else ""
        sections = []
        for sub_title, sub_body in subs:
            sections.append({
                "title": sub_title,
                "kind": channel_sub_kind(sub_title) or "other",
                "html": md_to_html(sub_body, path, preview_dir, lang=lang) if sub_body else "",
            })
        item = {
            "id": slugify(title, used),
            "name": title,
            "status": status,
            "why": why,
            "why_html": why_html,
            "intro_html": intro_html,
            "sections": sections,
        }
        looks_like_channel = bool(status or why or sections or title in overview_names)
        if looks_like_channel:
            channels.append(item)
        elif body:
            notes.append({
                "title": title,
                "html": intro_html or md_to_html(body, path, preview_dir, lang=lang),
            })
    return channels, notes


def status_is_pending(status: str) -> bool:
    raw = status or ""
    return "待确认" in raw or "to confirm" in raw.lower()


def fill_channel_status_from_overview(channels: list[dict], overview: list[dict]) -> None:
    by_name = {row.get("name") or "": row for row in overview}
    for ch in channels:
        if ch.get("status"):
            continue
        row = by_name.get(ch.get("name") or "")
        if row and row.get("status"):
            ch["status"] = row["status"]


def load_json(path: Path) -> dict | None:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    return data if isinstance(data, dict) else None


def compact_plan(plan: dict) -> dict:
    rules = []
    for rule in plan.get("rules") or []:
        if not isinstance(rule, dict):
            continue
        limit = rule.get("limit") or {}
        limit_num = limit.get("limit_num") if isinstance(limit, dict) else None
        rules.append({
            "event_name": rule.get("event_name") or "",
            "channel": rule.get("channel") or "",
            "description": rule.get("description") or "",
            "score": rule.get("score"),
            "mode": rule.get("mode") or "",
            "limit_num": limit_num,
        })
    assets = []
    for asset in plan.get("assets") or []:
        if not isinstance(asset, dict):
            continue
        assets.append({
            "asset_id": asset.get("asset_id") or "",
            "channel": asset.get("channel") or "",
            "what": asset.get("what") or "",
            "where": asset.get("where") or "",
            "day": asset.get("day") or "",
        })
    posts = []
    for post in plan.get("content_calendar") or []:
        if not isinstance(post, dict):
            continue
        posts.append({
            "post_id": post.get("post_id") or "",
            "channel": post.get("channel") or "",
            "day": post.get("day") or "",
            "date": post.get("date") or "",
            "window": post.get("window") or "",
            "format": post.get("format") or "",
            "theme": post.get("theme") or "",
            "hook": post.get("hook") or "",
            "cta": post.get("cta") or "",
            "materials": post.get("materials") or "",
            "material_assets": post.get("material_assets") or [],
            "draft": post.get("draft") or "",
            "status": post.get("status"),
        })
    days = []
    for day in plan.get("plan") or []:
        if not isinstance(day, dict):
            continue
        items = []
        for item in day.get("items") or []:
            if not isinstance(item, dict):
                continue
            items.append({
                "event_name": item.get("event_name") or "",
                "channel": item.get("channel") or "",
                "max_hits": item.get("max_hits"),
                "where": item.get("where") or "",
                "how": item.get("how") or "",
            })
        days.append({
            "day": day.get("day") or "",
            "date": day.get("date") or "",
            "items": items,
            "assets": day.get("assets") or [],
            "posts": day.get("posts") or [],
            "prep": day.get("prep") or "",
            "check": day.get("check") or "",
        })
    log = []
    for entry in plan.get("log") or []:
        if not isinstance(entry, dict):
            continue
        log.append({
            "date": entry.get("date") or "",
            "event_name": entry.get("event_name") or "",
            "post_id": entry.get("post_id") or "",
            "asset_id": entry.get("asset_id") or "",
            "status": entry.get("status"),
            "source_url": entry.get("source_url") or "",
            "action_url": entry.get("action_url") or "",
            "reason": entry.get("reason") or "",
            "action": entry.get("action") or "",
            "result": entry.get("result") or entry.get("result_24h") or "",
            "next_check": entry.get("next_check") or "",
        })
    snapshot = plan.get("snapshot") if isinstance(plan.get("snapshot"), dict) else {}
    snap = {k: v for k, v in snapshot.items() if v not in (None, "", [], {})}
    return {
        "product": plan.get("product") or "",
        "growth_goal": plan.get("growth_goal") or plan.get("goal") or "",
        "week_start": plan.get("week_start") or "",
        "snapshot": snap,
        "rules": rules,
        "assets": assets,
        "posts": posts,
        "days": days,
        "log": log,
    }


def parse_playbook(path: Path | None, preview_dir: Path, lang: str) -> dict:
    empty = {
        "title": "",
        "lede": "",
        "lede_html": "",
        "path": None,
        "stage": {"conclusion": "", "since_last": "", "bottleneck": "", "raw": ""},
        "channels_html": "",
        "themes": [],
        "metrics_html": "",
        "confirm": [],
        "html": "",
    }
    if path is None or not path.exists():
        return empty
    md = path.read_text(encoding="utf-8")
    title = first_heading(md)
    sections = split_sections(md)
    lede = ""
    stage = {"conclusion": "", "since_last": "", "bottleneck": "", "raw": ""}
    channels_html = ""
    themes: list[dict] = []
    metrics_html = ""
    confirm: list[dict] = []
    for name, body in sections:
        kind = section_kind(name)
        if name == "title":
            intro = re.sub(r"^# .*\n?", "", body).strip()
            lede = intro
        elif kind == "stage":
            stage = parse_stage(body)
            stage["html"] = md_to_html(body, path, preview_dir, lang=lang)
        elif kind == "channels":
            channels_html = md_to_html(body, path, preview_dir, lang=lang)
        elif kind == "opportunities":
            themes = parse_opportunity_themes(body, path, preview_dir)
            if not themes and body.strip():
                themes = [{"name": "", "text": body.strip(), "html": md_to_html(body, path, preview_dir, lang=lang), "links": []}]
        elif kind == "metrics":
            metrics_html = md_to_html(body, path, preview_dir, lang=lang)
        elif kind == "confirm":
            confirm = parse_confirm_items(body, path, preview_dir)
    return {
        "title": title,
        "lede": lede,
        "lede_html": md_to_html(lede, path, preview_dir, lang=lang) if lede else "",
        "path": path,
        "stage": stage,
        "channels_html": channels_html,
        "themes": themes,
        "metrics_html": metrics_html,
        "confirm": confirm,
        "html": md_to_html(md, path, preview_dir, skip_rule_json=True, lang=lang),
    }


_DAILY_DRAFT_RE = re.compile(r"^(?:草稿|Draft)\s*[：:]\s*(.*)$", re.I)
_BOLD_HEAD_RE = re.compile(r"^\*\*(.+?)\*\*\s*$")
_EVENT_TICK_RE = re.compile(r"`([a-z][a-z0-9_]{2,})`")
_URL_RE = re.compile(r'https?://[^\s)>"\']+')


def parse_daily_drafts(md: str) -> list[dict]:
    """Pull prepared reply drafts out of a daily file when they are clearly marked."""
    drafts: list[dict] = []
    item: dict | None = None
    collecting = False
    buf: list[str] = []

    def flush() -> None:
        nonlocal collecting, buf
        text = "\n".join(buf).strip()
        if item and text:
            drafts.append({
                "title": item.get("title") or "",
                "place": item.get("place") or "",
                "event_name": item.get("event_name") or "",
                "url": item.get("url") or "",
                "draft": text,
            })
        collecting = False
        buf = []

    for raw in (md or "").replace("\r\n", "\n").split("\n"):
        line = raw.rstrip()
        stripped = line.strip()
        dm = _DAILY_DRAFT_RE.match(stripped)
        if dm:
            flush()
            collecting = True
            if dm.group(1).strip():
                buf.append(dm.group(1).strip())
            continue
        bold = _BOLD_HEAD_RE.match(stripped)
        heading = stripped.startswith("#") or bool(bold)
        if collecting and heading:
            flush()
        if heading:
            title = bold.group(1) if bold else stripped.lstrip("#").strip()
            evs = _EVENT_TICK_RE.findall(title)
            place = ""
            visible = _EVENT_TICK_RE.sub("", title)
            if "·" in visible:
                place = visible.split("·", 1)[0].strip(" -*")
                visible = visible.split("·", 1)[1].strip(" -*")
            place = re.sub(r"^\d+[\.、)\s]+", "", place).strip(" -*")
            visible = re.sub(r"^\d+[\.、)\s]+", "", visible).strip(" -*")
            item = {
                "title": visible or place or (evs[0] if evs else title),
                "place": place,
                "event_name": evs[0] if evs else "",
                "url": "",
            }
            continue
        if item and not collecting:
            if "原帖" in stripped or re.search(r"(?i)\b(source|url|link)\b", stripped):
                urls = _URL_RE.findall(stripped)
                if urls and not item.get("url"):
                    item["url"] = urls[0].rstrip(").,]")
        if collecting:
            buf.append(line)
    flush()
    return drafts


def parse_daily(path: Path, preview_dir: Path, lang: str) -> dict:
    md = path.read_text(encoding="utf-8")
    return {
        "date": path.stem,
        "title": first_heading(md) or path.stem,
        "html": md_to_html(md, path, preview_dir, lang=lang),
        "has_text": bool(md.strip()),
        "drafts": parse_daily_drafts(md),
    }


def week_bounds(plan: dict | None, folder_name: str) -> tuple[str, str]:
    if plan:
        dates = [d.get("date") for d in plan["days"] if parse_date(d.get("date"))]
        if dates:
            return min(dates), max(dates)
        start = parse_date(plan.get("week_start"))
        if start:
            return iso(start) or "", iso(add_days(start, 6)) or ""
    m = RUN_DIR_RE.match(folder_name)
    if m:
        start = parse_date(m.group(1))
        if start:
            return iso(start) or "", iso(add_days(start, 6)) or ""
    return "", ""


def pick_defaults(runs: list[dict], today: date) -> tuple[str, str]:
    if not runs:
        return "", iso(today) or ""
    dated: list[tuple[str, date]] = []
    for run in runs:
        for day in run.get("days") or []:
            d = parse_date(day.get("date"))
            if d:
                dated.append((run["id"], d))
    today_ids = {rid for rid, d in dated if d == today}
    if today_ids:
        for run in reversed(runs):
            if run["id"] in today_ids:
                return run["id"], iso(today) or ""
    latest = runs[-1]
    week_dates = [parse_date(d.get("date")) for d in (latest.get("days") or [])]
    week_dates = [d for d in week_dates if d]
    dailies_in_week = []
    for ds in latest.get("daily_dates") or []:
        d = parse_date(ds)
        if d and (not week_dates or (min(week_dates) <= d <= max(week_dates))):
            dailies_in_week.append(d)
    if dailies_in_week:
        return latest["id"], iso(max(dailies_in_week)) or ""
    if week_dates:
        if max(week_dates) < today:
            return latest["id"], iso(max(week_dates)) or ""
        return latest["id"], iso(min(week_dates)) or ""
    start = parse_date(latest.get("week_start"))
    return latest["id"], iso(start or today) or ""


def product_title(project: Path, playbooks: list[str], brief_md: str) -> str:
    for pb in reversed(playbooks):
        h = first_heading(pb)
        if h:
            h = re.sub(r"\s*本周增长 Playbook.*$", "", h)
            h = re.sub(r"\s*[·•].*$", "", h)
            h = re.sub(r"\s+weekly growth playbook.*$", "", h, flags=re.I)
            return h.strip()
    h = first_heading(brief_md)
    if h:
        h = re.sub(r"\s*(项目简报|项目背景|brief).*$", "", h, flags=re.I).strip()
        return h or project.name
    return project.name


def collect_project(project: Path) -> dict:
    project = project.resolve()
    preview_dir = project / "preview"
    brief = project / "brief.md"
    cmap = project / "channel-map.md"
    brief_md = brief.read_text(encoding="utf-8") if brief.exists() else ""
    cmap_md = cmap.read_text(encoding="utf-8") if cmap.exists() else ""

    run_dirs: list[Path] = []
    runs_root = project / "runs"
    if runs_root.is_dir():
        run_dirs = [p for p in runs_root.iterdir() if p.is_dir()]
        run_dirs.sort(key=lambda p: run_sort_key(p.name))

    playbook_texts: list[str] = []
    lang_seed = brief_md + "\n" + cmap_md
    for rd in run_dirs:
        pbs = list(rd.glob("*-growth-playbook-*.md"))
        if pbs:
            playbook_texts.append(pbs[0].read_text(encoding="utf-8"))
            lang_seed = playbook_texts[-1] + "\n" + lang_seed
    lang = detect_lang(playbook_texts[-1] if playbook_texts else None, cmap_md or brief_md)

    dailies: dict[str, dict] = {}
    daily_root = project / "daily"
    if daily_root.is_dir():
        for path in sorted(daily_root.glob("*.md")):
            if parse_date(path.stem):
                dailies[path.stem] = parse_daily(path, preview_dir, lang)
                dailies[path.stem]["rel"] = relpath(path, preview_dir)

    runs: list[dict] = []
    for rd in run_dirs:
        plans = list(rd.glob("*-growth-plan-*.json"))
        pbs = list(rd.glob("*-growth-playbook-*.md"))
        plan_path = plans[0] if plans else None
        pb_path = pbs[0] if pbs else None
        raw_plan = load_json(plan_path) if plan_path else None
        plan = compact_plan(raw_plan) if raw_plan else None
        pb = parse_playbook(pb_path, preview_dir, lang)
        start, end = week_bounds(plan, rd.name)
        week_start = (plan or {}).get("week_start") or start
        goal = (plan or {}).get("growth_goal") or ""
        bottleneck = ""
        if pb.get("stage", {}).get("bottleneck"):
            bottleneck = pb["stage"]["bottleneck"]
        elif plan and isinstance(plan.get("snapshot"), dict):
            bottleneck = str(plan["snapshot"].get("bottleneck") or "")
        days = (plan or {}).get("days") or []
        daily_dates = [d for d in dailies if start and end and start <= d <= end]
        runs.append({
            "id": rd.name,
            "label": rd.name,
            "week_start": week_start,
            "week_end": end,
            "growth_goal": goal,
            "bottleneck": bottleneck,
            "title": pb.get("title") or rd.name,
            "lede_html": pb.get("lede_html") or "",
            "stage": pb.get("stage") or {},
            "channels_html": pb.get("channels_html") or "",
            "themes": pb.get("themes") or [],
            "metrics_html": pb.get("metrics_html") or "",
            "confirm": pb.get("confirm") or [],
            "playbook_html": pb.get("html") or "",
            "playbook_rel": relpath(pb_path, preview_dir) if pb_path else "",
            "plan_rel": relpath(plan_path, preview_dir) if plan_path else "",
            "has_plan": bool(plan),
            "snapshot": (plan or {}).get("snapshot") or {},
            "rules": (plan or {}).get("rules") or [],
            "assets": (plan or {}).get("assets") or [],
            "posts": (plan or {}).get("posts") or [],
            "days": days,
            "log": (plan or {}).get("log") or [],
            "daily_dates": daily_dates,
        })

    today = datetime.now(TZ).date()
    default_run, default_date = pick_defaults(runs, today)
    title = product_title(project, playbook_texts, brief_md)
    generated = datetime.now(TZ).strftime("%Y-%m-%d %H:%M") + " (Asia/Shanghai)"
    brief_data = parse_brief(brief_md, brief if brief.exists() else None, preview_dir, lang) if brief_md else {"title": "", "lede_html": "", "sections": [], "confirm": None}
    overview = parse_overview_table(cmap_md) if cmap_md else []
    channels, channel_notes = parse_channel_sections(cmap_md, cmap if cmap.exists() else None, preview_dir, lang, overview) if cmap_md else ([], [])
    fill_channel_status_from_overview(channels, overview)
    has_stage_b = project_has_stage_b(project)
    channel_map_html = md_to_html(cmap_md, cmap if cmap.exists() else None, preview_dir, lang=lang) if cmap_md else ""
    pending_channels = [ch for ch in channels if status_is_pending(ch.get("status") or "")]
    tabs: list[str] = []
    if has_stage_b:
        tabs.extend(["today", "week", "opps", "drafts", "playbook"])
    if brief.exists():
        tabs.append("brief")
    if cmap.exists() or channels or overview:
        tabs.append("channels")
    if (not has_stage_b) and (brief_data.get("confirm") or pending_channels):
        tabs.append("confirm")
    default_tab = "today" if has_stage_b else ("brief" if "brief" in tabs else (tabs[0] if tabs else "brief"))
    return {
        "product": project.name,
        "title": title,
        "lang": lang,
        "generated_at": generated,
        "today": iso(today),
        "default_run": default_run,
        "default_date": default_date,
        "default_tab": default_tab,
        "has_stage_b": has_stage_b,
        "tabs": tabs,
        "brief_rel": relpath(brief, preview_dir) if brief.exists() else "",
        "map_rel": relpath(cmap, preview_dir) if cmap.exists() else "",
        "brief": brief_data,
        "channels_overview": overview,
        "channels": channels,
        "channel_notes": channel_notes,
        "channel_map_html": channel_map_html,
        "runs": runs,
        "dailies": dailies,
        "i18n": I18N[lang],
    }

HERE = Path(__file__).resolve().parent


def load_asset(name: str) -> str:
    path = HERE / name
    return path.read_text(encoding="utf-8")


def html_page(data: dict) -> str:
    css = load_asset("preview.css")
    js = load_asset("preview.js")
    return render_workbench(data, css=css, js=js)


def project_has_stage_b(project: Path) -> bool:
    runs = project / "runs"
    if not runs.is_dir():
        return False
    for rd in runs.iterdir():
        if not rd.is_dir():
            continue
        if list(rd.glob("*-growth-playbook-*.md")) or list(rd.glob("*-growth-plan-*.json")):
            return True
    return False


def render_project(project: Path) -> Path | None:
    if not project.is_dir():
        raise FileNotFoundError(f"not a project directory: {project}")
    if not project_has_stage_b(project):
        return None
    data = collect_project(project)
    preview_dir = project / "preview"
    preview_dir.mkdir(parents=True, exist_ok=True)
    dest = preview_dir / "index.html"
    dest.write_text(html_page(data), encoding="utf-8")
    return dest



def preview_invariants(html: str, *, expect_weeks: int | None = None) -> list[str]:
    """Structural checks on a generated workbench page."""
    errors: list[str] = []
    ids = re.findall(r'\sid="([^"]+)"', html)
    seen: dict[str, int] = {}
    for i in ids:
        seen[i] = seen.get(i, 0) + 1
    dups = sorted(k for k, n in seen.items() if n > 1)
    if dups:
        errors.append("duplicate ids: " + ", ".join(dups[:12]))
    app_at = html.find('<div class="app">')
    if app_at < 0:
        errors.append("missing .app")
        return errors
    radio_ids = re.findall(r'<input class="sr"[^>]*\sid="([^"]+)"', html)
    radio_after = [rid for rid in radio_ids if html.find(f'id="{rid}"') > app_at]
    if radio_after:
        errors.append("detail radios were not hoisted before .app: " + ", ".join(radio_after[:8]))
    # Default module: only the profile section is marked active in the HTML.
    active_mods = re.findall(r'<section class="mod[^"]*\bis-active\b[^"]*"[^>]*>', html)
    if not any("id=\"view-profile\"" in m or "profile" in m for m in active_mods):
        # the class and id may be in either order
        if 'id="view-profile"' not in html or not re.search(r'<section class="mod profile is-active"', html):
            errors.append(f"default module is not the profile: {active_mods}")
    other_active = [m for m in re.findall(r'<section class="mod[^"]*"', html) if "is-active" in m and "profile" not in m]
    if other_active:
        errors.append("more than the profile module starts active: " + "; ".join(other_active[:6]))
    # At most one active detail per list pane
    panes = re.split(r'(?=<section class="mod\b)', html)
    for pane in panes:
        if 'class="mod' not in pane[:80] and 'class="mod ' not in pane[:120]:
            continue
        actives = re.findall(r'<article class="detail is-active"', pane)
        if len(actives) > 1:
            mid = re.search(r'data-mod="([^"]+)"', pane)
            rid = re.search(r'data-run="([^"]+)"', pane)
            errors.append(f"multiple active details in {(mid.group(1) if mid else '?')}/{(rid.group(1) if rid else '?')}: {len(actives)}")
    # Labels must point at existing radios
    for attr, prefix in (("data-ch-detail", "ch"), ("data-opp-detail", "opp"), ("data-day-detail", "day")):
        for val in re.findall(attr + r'="([^"]+)"', html):
            if val not in seen:
                errors.append(f"{attr}={val} has no matching id")
    if expect_weeks is not None:
        week_select = 'id="week-select"' in html
        if expect_weeks <= 1 and week_select:
            errors.append("week switcher shown for a single-week project")
        if expect_weeks > 1 and not week_select:
            errors.append("week switcher missing for a multi-week project")
    return errors


def _self_check_workbench(errors: list[str]) -> None:
    import tempfile
    lead = "把公开讨论（Reddit、X 等）收成带来源、匹配理由和下一步的机会清单。"
    brief = f"""# Demo App

## 产品

{lead}

## 谁付钱、谁使用

Founders who already pay for a notes tool.

## 要完成的事

Move a team off an incumbent.
"""
    cmap = """# Map

## Community

- Status: do
- Why it may work: testers already gather here.
"""
    playbook = """# Week playbook

## This week's opportunities

1. **Incumbent switch thread** — reply to threads about leaving a tool.
"""
    def plan(week_start: str, suffix: str) -> str:
        d1 = week_start
        return json.dumps({
            "week_start": week_start,
            "stage": {"bottleneck": "the trial path"},
            "snapshot": {
                "measured_at": week_start,
                "cta_ok": False,
                "cta_status": "waitlist",
                "robots_public_crawl_allowed": True,
                "ai_questions": ["how to switch", "best alternative"],
                "bottleneck": "trial path",
                "previous_run": "none",
            },
            "plan": [
                {"day": "D1", "date": d1, "items": [{"event_name": "incumbent_switch_thread", "channel": "Reddit", "max_hits": 2}]},
                {"day": "D2", "date": d1[:8] + f"{int(d1[8:10])+1:02d}", "items": []},
            ],
            "log": [
                {"date": d1, "event_name": "incumbent_switch_thread", "status": "handled", "reason": "PM lead asks for a quieter tool than Incumbent A", "source_url": "https://example.com/a"},
                {"date": d1, "event_name": "incumbent_switch_thread", "status": "skipped", "reason": "author stopped replying", "source_url": "https://example.com/b"},
            ],
            "rules": [{"event_name": "incumbent_switch_thread", "channel": "Reddit"}],
        }, ensure_ascii=False, indent=2)

    daily = """# 2026-11-09

## 1. Reddit · `incumbent_switch_thread`

- 原帖：https://example.com/a

草稿：

Hello, I had the same switch last month.
"""
    with tempfile.TemporaryDirectory() as td:
        root = Path(td) / "demo"
        root.mkdir()
        (root / "brief.md").write_text(brief, encoding="utf-8")
        (root / "channel-map.md").write_text(cmap, encoding="utf-8")
        (root / "daily").mkdir()
        (root / "daily" / "2026-11-09.md").write_text(daily, encoding="utf-8")
        for folder, start in (("2026-11-09", "2026-11-09"), ("2026-11-09-b", "2026-11-09")):
            rd = root / "runs" / folder
            rd.mkdir(parents=True)
            (rd / f"demo-growth-playbook-{folder}.md").write_text(playbook, encoding="utf-8")
            (rd / f"demo-growth-plan-{folder}.json").write_text(plan(start, folder), encoding="utf-8")
        dest = render_project(root)
        if dest is None or not dest.exists():
            errors.append("fixture Stage B project did not render")
            return
        html = dest.read_text(encoding="utf-8")
        errors.extend(preview_invariants(html, expect_weeks=2))
        # Lead must not be auto-promoted into the page intro / positioning
        profile = html.split('id="view-profile"', 1)[-1].split('id="view-channels"', 1)[0]
        # 完整资料 may still contain it; strip that details block first
        profile_visible = re.sub(r"<details[\s\S]*?</details>", "", profile)
        if lead in profile_visible:
            errors.append("product one-liner was used as a page lead")
        if "measured_at" in profile_visible or "cta_ok" in profile_visible or "robots_public_crawl_allowed" in profile_visible or "ai_questions" in profile_visible:
            errors.append("raw snapshot keys were rendered in the product brief")
        if "试用路径是否可用" not in html and "Trial path works" not in html:
            errors.append("human snapshot labels missing")
        # Week labels must distinguish the two folders
        if "2026-11-09-b" not in html:
            errors.append("week dropdown does not mention the distinct run id")
        # Opportunity list uses reasons, not raw ids as the only title
        titles = re.findall(r'<label[^>]*for="opp-[^"]+"[^>]*>\s*<span class="t">(.*?)</span>', html)
        raw_only = [t for t in titles if t.strip() == "incumbent_switch_thread"]
        if raw_only:
            errors.append(f"opportunity list still uses raw event ids: {raw_only}")
        if "PM lead asks" not in html or "author stopped replying" not in html:
            errors.append("recorded opportunities were not distinguished by reason")
        if 'class="copy"' not in html or "Hello, I had the same switch" not in html:
            errors.append("prepared reply draft or copy button missing")
        # Day ids are week-prefixed
        if 'id="day-d1"' in html or 'id="day-d2"' in html:
            errors.append("plan day ids were not prefixed by the week/run")
        if 'id="day-2026-11-09-d1"' not in html or 'id="day-2026-11-09-b-d1"' not in html:
            errors.append("expected unique prefixed day ids were missing")
        # One checked day radio per week group
        for name in ("day-2026-11-09", "day-2026-11-09-b"):
            checked = re.findall(rf'<input class="sr" type="radio" name="{name}"[^>]*>', html)
            n = sum(1 for tag in checked if "checked" in tag)
            if n != 1:
                errors.append(f"{name} should have exactly one checked radio, got {n}")


def self_check() -> list[str]:
    errors: list[str] = []
    got = esc('<script>&"\'')
    if not got.startswith("&lt;script&gt;&amp;&quot;"):
        errors.append(f"escape mismatch: {got}")
    if "javascript:void(0)" == "javascript:void(0)" and sanitize_url("javascript:void(0)") is not None:
        errors.append("javascript URL was not rejected")
    if sanitize_url("data:text/plain,hi") is not None:
        errors.append("data URL was not rejected")
    if sanitize_url("https://example.com/a?x=1") != "https://example.com/a?x=1":
        errors.append("https URL changed")
    if sanitize_url("../../brief.md") != "../../brief.md":
        errors.append("relative URL rejected")
    sample = inline_md("see [x](https://example.com) and `<>` and **b**", None, None)
    if "<script" in sample.lower():
        errors.append("inline md leaked a script tag")
    if "&lt;&gt;" not in sample:
        errors.append(f"code brackets not escaped: {sample}")
    if 'href="https://example.com"' not in sample:
        errors.append(f"link missing: {sample}")
    if "<strong>b</strong>" not in sample:
        errors.append(f"bold missing: {sample}")
    nested = inline_md("**1. Reddit · `foo`**", None, None)
    if "**" in nested or "<strong>" not in nested or "<code>foo</code>" not in nested:
        errors.append(f"bold+code not rendered: {nested}")
    wrapped = inline_md("**`fix_line`**", None, None)
    if "**" in wrapped or "<code>fix_line</code>" not in wrapped or "<strong>" not in wrapped:
        errors.append(f"bold wrapping code not rendered: {wrapped}")
    sample_map = """# Map

## Overview

| Channel | Status | Play | Leads |
|---|---|---|---|
| Search | to confirm | Fix docs | 1 |

## Search

- Status: to confirm
- Why it may work: docs page is indexed
  but the CTA is broken.

### Growth plays

1. **Fix CTA** — point it at the trial.
"""
    chans, _notes = parse_channel_sections(sample_map, None, None, "en")
    if len(chans) != 1 or chans[0]["name"] != "Search" or chans[0]["status"] != "to confirm":
        errors.append(f"channel parse failed: {chans}")
    elif "indexed" not in (chans[0].get("why") or "") or "broken" not in (chans[0].get("why") or ""):
        errors.append(f"wrapped why not parsed: {chans[0].get('why')}")
    elif not chans[0]["sections"] or chans[0]["sections"][0]["kind"] != "plays":
        errors.append(f"growth plays not parsed: {chans[0].get('sections')}")
    sample_brief = """# Title

## Goal

Grow.

## Assumptions and confirmations

- Confirm the budget.
"""
    brief = parse_brief(sample_brief, None, None, "en")
    if not brief.get("confirm") or not brief["confirm"].get("items"):
        errors.append(f"brief confirm not parsed: {brief}")
    elif brief["confirm"]["items"][0]["text"] != "Confirm the budget.":
        errors.append(f"brief confirm text mismatch: {brief['confirm']}")
    if product_title(Path("demo"), [], "# Jev Trade 项目背景\n") != "Jev Trade":
        errors.append("product_title did not strip 项目背景")
    wrapped_list = """- **In one sentence:** a working product and 14 paying teams, but new visitors cannot
  start a trial and almost nobody finds it in search.
- **Since last time:** first run, no earlier snapshot to compare.
- **Bottleneck:** the product path. The comparison-page CTA leads to a waitlist
  (opened 2026-11-09), so traffic sent now is lost. Fixing it is D1.
"""
    list_html = md_to_html(wrapped_list, None, None, lang="en")
    if "</li></ul>\n<p>" in list_html or "<p>  start a trial" in list_html:
        errors.append(f"wrapped list item was split: {list_html}")
    if "start a trial and almost nobody finds it in search" not in list_html or "<li>" not in list_html:
        errors.append(f"wrapped list item not kept in the li: {list_html}")
    if "Fixing it is D1." not in list_html:
        errors.append(f"bottleneck continuation dropped: {list_html}")
    opp = """1. **Comparison pages for named incumbents** — 4 pages; success is 2 showing
   impressions by day 10. [SERP, 2026-11-09](https://example.com/serp)
2. **Free action-item extractor** — 100 uses and 10 sign-ups in its first week. [case](https://example.com/case)
"""
    themes = parse_opportunity_themes(opp, Path("x.md"), Path("preview"))
    if len(themes) != 2:
        errors.append(f"theme count: {themes}")
    elif "impressions by day 10" not in themes[0]["text"] or not themes[0]["links"]:
        errors.append(f"multiline theme truncated: {themes[0]}")
    elif themes[0]["links"][0].get("href") != "https://example.com/serp":
        errors.append(f"theme link missing: {themes[0]}")
    stage = parse_stage(wrapped_list)
    if "cannot start a trial" not in (stage.get("conclusion") or ""):
        errors.append(f"official stage conclusion not parsed: {stage}")
    if stage.get("bottleneck", "").find("Fixing it is D1.") < 0:
        errors.append(f"official stage bottleneck not parsed: {stage}")
    zh_stage = parse_stage("- **卡点：** 产品路径")
    if zh_stage.get("bottleneck") != "产品路径":
        errors.append(f"bold 卡点： not parsed: {zh_stage}")
    fenced = "# Title\n\n## Real\n\nHello\n\n```md\n## Fake heading\ninside fence\n```\n\nAfter\n"
    names = [n for n, _b in split_sections(fenced)]
    if "Fake heading" in names or "Real" not in names:
        errors.append(f"fenced ## was treated as a section: {names}")
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        stage_a = Path(td) / "stage-a"
        stage_a.mkdir()
        (stage_a / "brief.md").write_text("# Demo product\n\n## ICP\nBuyers.\n", encoding="utf-8")
        (stage_a / "channel-map.md").write_text("## Community\n- Status: do\n- Why it may work: testers already gather here.\n", encoding="utf-8")
        dest = render_project(stage_a)
        if dest is not None or (stage_a / "preview").exists():
            errors.append(f"Stage A wrote a preview: dest={dest}")
    _self_check_workbench(errors)
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate a read-only Stage B workbench preview for a Playbook project.")
    parser.add_argument("projects", nargs="*", type=Path, help="project directories (contain brief.md / runs / daily)")
    parser.add_argument("--check", action="store_true", help="run critical-path checks without writing preview files")
    args = parser.parse_args(argv)

    if args.check:
        errors = self_check()
        for project in args.projects:
            try:
                collect_project(project)
            except Exception as exc:
                errors.append(f"{project}: {exc}")
        if errors:
            print("CHECK FAIL")
            for e in errors:
                print("-", e)
            return 1
        print("CHECK OK")
        return 0

    if not args.projects:
        parser.print_help()
        return 2

    skipped = 0
    for project in args.projects:
        dest = render_project(project)
        if dest is None:
            print(stage_a_skip_message())
            print(f"skipped: {project}")
            skipped += 1
            continue
        print(dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
