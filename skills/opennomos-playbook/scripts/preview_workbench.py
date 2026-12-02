"""Build the Stage B read-only workbench HTML from collected project data."""
from __future__ import annotations

import json
import re
from datetime import date
from html import escape as esc_html

ICONS = {
    "mark": '<path d="M12 3.7 19.3 8v8L12 20.3 4.7 16V8L12 3.7Z"/><path d="M12 8.2v7.6M8.6 10.2 12 12.1l3.4-1.9"/>',
    "profile": '<rect x="6" y="4.5" width="12" height="15" rx="2"/><path d="M9 9h6M9 12.5h6M9 16h3.5"/>',
    "channels": '<circle cx="7" cy="7" r="2.15"/><circle cx="17" cy="7" r="2.15"/><circle cx="12" cy="17" r="2.15"/><path d="M8.9 8.6c.9 2.3 5.3 2.3 6.2 0M12 14.85V11.1"/>',
    "opportunities": '<path d="M5.5 6h13v10H9.2L5.5 20V6Z"/>',
    "plan": '<rect x="4.5" y="5.5" width="15" height="14.2" rx="2"/><path d="M4.5 10h15M9 3.6v3.8M15 3.6v3.8"/>',
    "copy": '<rect x="8.6" y="8.6" width="10.2" height="10.2" rx="1.6"/><path d="M15.2 8.6V6.9A1.9 1.9 0 0 0 13.3 5H6.9A1.9 1.9 0 0 0 5 6.9v6.4A1.9 1.9 0 0 0 6.9 15.2H8.6"/>',
    "user": '<circle cx="12" cy="9" r="3"/><path d="M6.2 18.6c.9-2.6 3.1-4 5.8-4s4.9 1.4 5.8 4"/>',
}

POSITION_ALIASES = {
    "who": ("谁付钱、谁使用", "谁付钱", "who pays and who uses", "who pays"),
    "icp": ("icp",),
    "job": ("要完成的事", "job to be done", "job"),
}

# Snapshot keys that are bookkeeping, already shown in a heading, or too internal.
SNAPSHOT_SKIP = {"previous_run", "date", "product", "measured_at"}

FIELD_LABELS = {
    "zh": {
        "timezone": "时区",
        "bottleneck": "卡点",
        "bottleneck_note": "卡点说明",
        "cta_ok": "试用路径是否可用",
        "cta_url": "转化链接",
        "cta_status": "转化路径",
        "robots_url": "robots.txt",
        "robots_public_crawl_allowed": "允许公开抓取",
        "sitemap_urls": "站点地图页数",
        "sitemap_comparison_en_present": "英文比较页是否已收录",
        "sitemap_comparison_zh_present": "中文比较页是否已收录",
        "queries": "已查的搜索词",
        "ai_questions": "已查的 AI 问法",
        "mentions": "公开提及",
        "visits_30d": "30 天访问",
        "signups_30d": "30 天注册",
        "leads": "线索",
        "sources": "来源",
    },
    "en": {
        "timezone": "Timezone",
        "bottleneck": "Bottleneck",
        "bottleneck_note": "Bottleneck note",
        "cta_ok": "Trial path works",
        "cta_url": "Conversion URL",
        "cta_status": "Conversion path",
        "robots_url": "robots.txt",
        "robots_public_crawl_allowed": "Public crawling allowed",
        "sitemap_urls": "Sitemap URL count",
        "sitemap_comparison_en_present": "English comparison page in sitemap",
        "sitemap_comparison_zh_present": "Chinese comparison page in sitemap",
        "queries": "Search queries recorded",
        "ai_questions": "AI questions recorded",
        "mentions": "Public mentions",
        "visits_30d": "Visits in 30 days",
        "signups_30d": "Sign-ups in 30 days",
        "leads": "Leads",
        "sources": "Sources",
    },
}

STATUS_ORDER = ("do", "pending", "later", "dont", "other")


def esc(text: str | None) -> str:
    return esc_html(text or "", quote=True)


def icon(name: str, size: int = 16) -> str:
    return (
        f'<svg class="ico" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" '
        f'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" '
        f'aria-hidden="true">{ICONS[name]}</svg>'
    )


def i18n(data: dict, key: str) -> str:
    return (data.get("i18n") or {}).get(key) or key


def fmt_date(value: str | None, lang: str) -> str:
    if not value:
        return ""
    m = re.match(r"^(\d{4})-(\d{2})-(\d{2})$", value)
    if not m:
        return value
    y, mo, d = int(m.group(1)), int(m.group(2)), int(m.group(3))
    if lang == "zh":
        return f"{y}年{mo}月{d}日"
    months = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")
    return f"{d} {months[mo - 1]} {y}"


def parse_iso(value: str | None) -> date | None:
    if not value or not re.match(r"^\d{4}-\d{2}-\d{2}$", value):
        return None
    y, m, d = map(int, value.split("-"))
    return date(y, m, d)


def status_kind(status: str) -> str:
    raw = status or ""
    s = raw.strip().lower()
    if raw.startswith("做") or s == "do" or s.startswith("do ") or s == "doing":
        return "do"
    if "待确认" in raw or "to confirm" in s:
        return "pending"
    if raw.startswith("不做") or s.startswith("don't") or s.startswith("dont") or s == "don't":
        return "dont"
    if "以后再说" in raw or s.startswith("later"):
        return "later"
    return "other"


def section_by_alias(sections: list[dict], aliases: tuple[str, ...]) -> dict | None:
    lowered = tuple(a.lower() for a in aliases)
    for sec in sections or []:
        title = (sec.get("title") or "").strip().lower()
        if title in lowered or any(title.startswith(a) for a in lowered):
            return sec
    return None


def recorded_cutoff(data: dict, run: dict | None) -> str | None:
    dates: list[str] = []
    dates.extend((data.get("dailies") or {}).keys())
    if run:
        for entry in run.get("log") or []:
            if entry.get("date"):
                dates.append(entry["date"])
        snap = run.get("snapshot") or {}
        if snap.get("date"):
            dates.append(str(snap["date"]))
        dates.extend(run.get("daily_dates") or [])
    valid = [d for d in dates if parse_iso(d)]
    return max(valid) if valid else None


def default_day_slug(run: dict, cutoff: str | None) -> str:
    days = run.get("days") or []
    if not days:
        return ""
    if cutoff:
        for day in reversed(days):
            if day.get("date") == cutoff:
                return _day_slug(day.get("day") or "")
    for day in reversed(days):
        if cutoff and day.get("date") and day["date"] <= cutoff:
            # prefer last day that has a daily
            if day.get("date") in (run.get("daily_dates") or []):
                return _day_slug(day.get("day") or "")
    if cutoff:
        for day in reversed(days):
            if day.get("date") and day["date"] <= cutoff:
                return _day_slug(day.get("day") or "")
    return _day_slug(days[0].get("day") or "")


def _day_slug(day_id: str) -> str:
    raw = (day_id or "").strip()
    if raw.lower().startswith("d"):
        return "d" + raw[1:]
    return raw or "d1"


def snapshot_fields(snapshot: dict, lang: str) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    for key, value in (snapshot or {}).items():
        if key in SNAPSHOT_SKIP:
            continue
        if value is None or value == "" or value == [] or value == {}:
            continue
        out.append((humanize_key(key, lang), format_field_value(value, lang)))
    return out


def humanize_key(key: str, lang: str) -> str:
    labels = FIELD_LABELS.get(lang) or FIELD_LABELS["en"]
    if key in labels:
        return labels[key]
    return humanize_ident(key)


def humanize_ident(value: str | None) -> str:
    text = re.sub(r"[_-]+", " ", str(value or "")).strip()
    if not text:
        return value or ""
    words = []
    for word in text.split():
        if word.isupper() or (len(word) <= 3 and word.lower() in {"cta", "url", "ai", "icp", "seo"}):
            words.append(word.upper() if word.lower() in {"cta", "url", "ai", "icp", "seo"} else word)
        else:
            words.append(word[:1].upper() + word[1:])
    return " ".join(words)


def format_field_value(value: object, lang: str) -> str:
    if isinstance(value, bool):
        if lang == "zh":
            return "是" if value else "否"
        return "Yes" if value else "No"
    if isinstance(value, list):
        if value and all(isinstance(x, (str, int, float)) for x in value):
            joined = ("、" if lang == "zh" else ", ").join(str(x) for x in value)
            if len(joined) <= 160:
                return joined
        suffix = "条记录" if lang == "zh" else "recorded"
        return f"{len(value)} {suffix}"
    if isinstance(value, dict):
        bits = []
        for key, inner in value.items():
            if inner is None or inner == "" or inner == [] or inner == {}:
                continue
            bits.append(f"{humanize_key(str(key), lang)}: {format_field_value(inner, lang)}")
        return ("; " if lang != "zh" else "；").join(bits)
    return str(value)


def unique_id(*parts: object) -> str:
    bits: list[str] = []
    for part in parts:
        slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", str(part or "")).strip("-")
        if slug:
            bits.append(slug)
    return "-".join(bits) or "id"


def css_ident(value: str) -> str:
    return re.sub(r"([^a-zA-Z0-9_-])", lambda m: "\\" + m.group(1), value)


def run_choice_label(run: dict, lang: str) -> str:
    rid = run.get("id") or ""
    start = run.get("week_start") or ""
    label = fmt_date(start, lang) or rid
    if rid and start and rid != start:
        return f"{label} ({rid})"
    return label


def shorten(text: str, limit: int = 90) -> str:
    text = " ".join((text or "").split())
    if len(text) <= limit:
        return text
    cut = text[: limit - 1].rsplit(" ", 1)[0]
    return (cut or text[: limit - 1]) + "…"


def channel_for_entry(run: dict, entry: dict) -> str:
    ev = entry.get("event_name") or ""
    for rule in run.get("rules") or []:
        if rule.get("event_name") == ev:
            return rule.get("channel") or ""
    post = _post_by_id(run, entry.get("post_id") or "")
    if post and post.get("channel"):
        return post.get("channel") or ""
    asset = _asset_by_id(run, entry.get("asset_id") or "")
    if asset and asset.get("channel"):
        return asset.get("channel") or ""
    return ""



def copy_button(target_id: str, data: dict) -> str:
    return (
        f'<button type="button" class="copy" data-copied="{esc(i18n(data, "copied"))}" '
        f'onclick="copyFrom(\'{esc(target_id)}\', this)">{icon("copy", 14)}'
        f'<span class="copy-label">{esc(i18n(data, "copy_draft"))}</span></button>'
    )


def week_for_channel(run: dict, channel: str, data: dict) -> str:
    bits: list[str] = []
    for day in run.get("days") or []:
        hits = [it for it in (day.get("items") or []) if (it.get("channel") or "") == channel]
        posts = day.get("posts") or []
        assets = [a for a in (run.get("assets") or []) if a.get("asset_id") in (day.get("assets") or []) and a.get("channel") == channel]
        # also assets listed on the day whose channel matches
        day_assets = day.get("assets") or []
        if not hits and not assets and not any(
            p for p in (run.get("posts") or []) if p.get("post_id") in posts and p.get("channel") == channel
        ):
            if not any(a.get("asset_id") in day_assets and a.get("channel") == channel for a in (run.get("assets") or [])):
                continue
        label = day.get("day") or ""
        parts = []
        if hits:
            names = ", ".join(it.get("event_name") or "" for it in hits if it.get("event_name"))
            parts.append(names or i18n(data, "opportunity_items"))
        ch_posts = [p for p in (run.get("posts") or []) if p.get("post_id") in posts and p.get("channel") == channel]
        if ch_posts:
            parts.append(", ".join(p.get("post_id") or "" for p in ch_posts))
        ch_assets = [a for a in (run.get("assets") or []) if a.get("asset_id") in day_assets and a.get("channel") == channel]
        if ch_assets:
            parts.append(", ".join(a.get("asset_id") or "" for a in ch_assets))
        if parts:
            bits.append(f"{label}: " + " · ".join(parts))
    if not bits:
        return i18n(data, "no_week_items")
    return "<br>".join(esc(b) for b in bits)


def log_for_channel(run: dict, channel: str) -> list[dict]:
    rule_channels = {r.get("event_name"): r.get("channel") for r in (run.get("rules") or [])}
    out = []
    for entry in run.get("log") or []:
        ev = entry.get("event_name") or ""
        post = next((p for p in (run.get("posts") or []) if p.get("post_id") and p.get("post_id") == entry.get("post_id")), None)
        asset = next((a for a in (run.get("assets") or []) if a.get("asset_id") and a.get("asset_id") == entry.get("asset_id")), None)
        ch = rule_channels.get(ev) or (post or {}).get("channel") or (asset or {}).get("channel") or ""
        if ch == channel:
            out.append(entry)
    return out


def view_profile(data: dict, run: dict | None) -> str:
    lang = data.get("lang") or "en"
    title = data.get("title") or data.get("product") or ""
    brief = data.get("brief") or {}
    sections = brief.get("sections") or []
    cutoff = recorded_cutoff(data, run)
    goal = (run or {}).get("growth_goal") or ""
    metrics_html = (run or {}).get("metrics_html") or ""
    snap_fields = snapshot_fields((run or {}).get("snapshot") or {}, lang)

    goal_body = []
    if goal:
        goal_body.append(f"<p>{esc(goal)}</p>")
    if metrics_html:
        goal_body.append(metrics_html)
    if snap_fields:
        rows = "".join(
            f'<div class="field"><div class="k">{esc(k)}</div><div class="v">{esc(v)}</div></div>'
            for k, v in snap_fields
        )
        measured = i18n(data, "measured_through").replace("{date}", fmt_date(cutoff, lang) if cutoff else i18n(data, "not_recorded"))
        goal_body.append(f"<h3>{esc(measured)}</h3><div class=\"fields\">{rows}</div>")
    elif cutoff:
        goal_body.append(
            f'<p class="help">{esc(i18n(data, "no_snapshot_numbers"))}</p>'
        )
    if not goal_body:
        goal_body.append(f'<p><span class="empty">{esc(i18n(data, "not_recorded"))}</span></p>')

    pos_rows = []
    for key, aliases in POSITION_ALIASES.items():
        sec = section_by_alias(sections, aliases)
        if not sec or not (sec.get("html") or "").strip():
            continue
        label = i18n(data, f"pos_{key}")
        pos_rows.append(f'<div class="field"><div class="k">{esc(label)}</div><div class="v">{sec["html"]}</div></div>')

    stage = (run or {}).get("stage") or {}
    channels = data.get("channels") or []
    counts: dict[str, int] = {}
    for ch in channels:
        counts[status_kind(ch.get("status") or "")] = counts.get(status_kind(ch.get("status") or ""), 0) + 1
    count_bits = []
    for kind in STATUS_ORDER:
        n = counts.get(kind) or 0
        if n:
            count_bits.append(f"{n} {i18n(data, 'status_' + kind)}")
    confirm_text = " · ".join(count_bits) if count_bits else i18n(data, "not_recorded")
    week_text = ""
    if run and (run.get("week_start") or run.get("week_end")):
        a = fmt_date(run.get("week_start"), lang)
        b = fmt_date(run.get("week_end"), lang)
        week_text = " – ".join(x for x in (a, b) if x)
    last_daily = ""
    if run and run.get("daily_dates"):
        last_daily = fmt_date(max(run["daily_dates"]), lang)
    bottleneck = (stage.get("bottleneck") or (run or {}).get("bottleneck") or "").strip()

    def field(k: str, v: str) -> str:
        val = v.strip() if v else ""
        inner = esc(val) if val else f'<span class="empty">{esc(i18n(data, "not_recorded"))}</span>'
        return f'<div class="field"><div class="k">{esc(k)}</div><div class="v">{inner}</div></div>'

    stage_fields = [
        field(i18n(data, "stage_channels"), confirm_text if count_bits else ""),
        field(i18n(data, "stage_week"), week_text),
        field(i18n(data, "stage_daily"), last_daily),
        field(i18n(data, "stage_bottleneck"), bottleneck),
    ]

    docs = []
    brief_html = ""
    if brief.get("lede_html") or sections:
        parts = []
        if brief.get("title"):
            parts.append(f"<h1>{esc(brief['title'])}</h1>")
        if brief.get("lede_html"):
            parts.append(brief["lede_html"])
        for sec in sections:
            parts.append(f"<h2>{esc(sec.get('title') or '')}</h2>")
            parts.append(sec.get("html") or "")
        brief_html = "".join(parts)
    if brief_html:
        docs.append(_details(i18n(data, "doc_brief"), brief_html))

    cmap_html = data.get("channel_map_html") or ""
    if cmap_html:
        docs.append(_details(i18n(data, "doc_map"), cmap_html))

    if run and run.get("playbook_html"):
        docs.append(_details(i18n(data, "doc_playbook"), run["playbook_html"]))

    pos_block = (
        f'<section class="block"><h2>{esc(i18n(data, "heading_position"))}</h2>'
        f'<div class="fields">{"".join(pos_rows)}</div></section>'
        if pos_rows else ""
    )
    return f"""
    <section class="mod profile is-active" id="view-profile">
      <header class="page-head">
        <span class="brand-mark">{icon("mark", 20)}</span>
        <div>
          <h1>{esc(title)}</h1>
        </div>
      </header>
      <section class="block">
        <h2>{esc(i18n(data, "heading_goals"))}</h2>
        {"".join(goal_body)}
      </section>
      {pos_block}
      <section class="block">
        <h2>{esc(i18n(data, "heading_stage"))}</h2>
        <div class="fields">{"".join(stage_fields)}</div>
      </section>
      <section class="block">
        <h2>{esc(i18n(data, "heading_sources"))}</h2>
        {"".join(docs) if docs else f'<p><span class="empty">{esc(i18n(data, "not_recorded"))}</span></p>'}
      </section>
    </section>
    """


def _details(title: str, body: str) -> str:
    return f'<details class="doc"><summary>{esc(title)}</summary><div class="doc-body">{body}</div></details>'


def view_channels(data: dict, run: dict | None) -> str:
    channels = data.get("channels") or []
    groups: dict[str, list[dict]] = {k: [] for k in STATUS_ORDER}
    for ch in channels:
        groups[status_kind(ch.get("status") or "")].append(ch)
    default_id = ""
    for kind in STATUS_ORDER:
        if groups[kind]:
            default_id = groups[kind][0].get("id") or ""
            break

    labels = []
    for kind in STATUS_ORDER:
        if not groups[kind]:
            continue
        labels.append(f'<h2>{esc(i18n(data, "group_" + kind))}</h2>')
        for ch in groups[kind]:
            cid = ch.get("id") or ""
            on = ' class="is-active"' if cid == default_id else ""
            status = ch.get("status") or i18n(data, "not_recorded")
            labels.append(
                f'<label{on} for="ch-{esc(cid)}"><span class="t">{esc(ch.get("name") or "")}</span>'
                f'<span class="s"><span class="pill">{esc(status)}</span></span></label>'
            )
    if not channels:
        labels.append(f'<p class="empty-list">{esc(i18n(data, "no_channels"))}</p>')

    details = []
    for ch in channels:
        cid = ch.get("id") or ""
        active = " is-active" if cid == default_id else ""
        status = ch.get("status") or i18n(data, "not_recorded")
        why = ch.get("why_html") or esc(ch.get("why") or "")
        intro = ch.get("intro_html") or ""
        groups_html = []
        if why or intro:
            groups_html.append(
                f'<section class="group"><h2>{esc(i18n(data, "strategy"))}</h2>'
                f'{why}{intro}</section>'
            )
        for sec in ch.get("sections") or []:
            if not (sec.get("html") or "").strip():
                continue
            groups_html.append(
                f'<section class="group"><h2>{esc(sec.get("title") or "")}</h2>{sec["html"]}</section>'
            )
        if run:
            week = week_for_channel(run, ch.get("name") or "", data)
            groups_html.append(
                f'<section class="group"><h2>{esc(i18n(data, "this_week"))}</h2><p>{week}</p></section>'
            )
            logs = log_for_channel(run, ch.get("name") or "")
            if logs:
                items = []
                for entry in logs:
                    line = entry.get("date") or ""
                    bits = [entry.get("event_name") or entry.get("post_id") or entry.get("asset_id") or ""]
                    if entry.get("status"):
                        bits.append(str(entry["status"]))
                    if entry.get("result"):
                        if isinstance(entry["result"], dict):
                            bits.append(json.dumps(entry["result"], ensure_ascii=False))
                        else:
                            bits.append(str(entry["result"]))
                    elif entry.get("action"):
                        bits.append(str(entry["action"]))
                    items.append(f"<li>{esc(line)} — {esc(' · '.join(b for b in bits if b))}</li>")
                groups_html.append(
                    f'<section class="group"><h2>{esc(i18n(data, "progress"))}</h2><ul>{"".join(items)}</ul></section>'
                )
        details.append(
            f'<article class="detail{active}" data-ch-detail="ch-{esc(cid)}">'
            f"<h1>{esc(ch.get('name') or '')}</h1>"
            f'<div class="meta-row"><span class="pill">{esc(status)}</span></div>'
            f"{''.join(groups_html)}</article>"
        )

    extra_css = []
    for ch in channels:
        cid = ch.get("id") or ""
        extra_css.append(
            f'#{css_ident("ch-"+cid)}:checked ~ .app [data-ch-detail="ch-{cid}"] {{ display: block !important; }}'
        )
        extra_css.append(
            f'#ch-{cid}:checked ~ .app #view-channels .list label[for="ch-{cid}"] {{ background: var(--fill); }}'
        )

    style_tag = f"<style>{chr(10).join(extra_css)}</style>" if extra_css else ""
    return style_tag + f"""
    <section class="mod split" id="view-channels">
      <div class="list">
        {"".join(labels)}
      </div>
      <div class="pane">{"".join(details)}</div>
    </section>
    """


def _opp_items(data: dict, run: dict) -> tuple[list[dict], list[dict], list[dict]]:
    """Return (recorded log hits, weekly themes, prepared reply drafts)."""
    recorded: list[dict] = []
    for i, entry in enumerate(run.get("log") or []):
        ev = entry.get("event_name") or ""
        if not ev and not entry.get("source_url") and not entry.get("action") and not entry.get("post_id") and not entry.get("asset_id"):
            continue
        reason = " ".join((entry.get("reason") or "").split())
        ev_label = humanize_ident(ev) if ev else ""
        fallback = ev_label or humanize_ident(entry.get("post_id") or entry.get("asset_id") or "") or f"log-{i+1}"
        title = shorten(reason) if reason else fallback
        recorded.append({
            "slug": unique_id("log", str(i + 1)),
            "kind": "recorded",
            "title": title,
            "event_label": ev_label,
            "channel": channel_for_entry(run, entry),
            "entry": entry,
        })
    themes: list[dict] = []
    used: set[str] = set()
    for i, theme in enumerate(run.get("themes") or []):
        name = theme.get("name") or f"theme-{i+1}"
        slug = unique_id("theme", re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or str(i + 1))
        if slug in used:
            slug = unique_id(slug, str(i + 1))
        used.add(slug)
        themes.append({
            "slug": slug,
            "kind": "theme",
            "title": name or i18n(data, "opportunity_theme"),
            "theme": theme,
        })
    def owns_date(date: str) -> bool:
        """A daily belongs to the latest week whose window contains that date."""
        if not date:
            return False
        owner = ""
        for other in data.get("runs") or []:
            start = other.get("week_start") or ""
            end = other.get("week_end") or ""
            if start and end and start <= date <= end:
                owner = other.get("id") or ""
        return owner == (run.get("id") or "")

    drafts: list[dict] = []
    dates: set[str] = set(run.get("daily_dates") or [])
    for day in run.get("days") or []:
        if day.get("date"):
            dates.add(day["date"])
    start, end = run.get("week_start") or "", run.get("week_end") or ""
    dailies = data.get("dailies") or {}
    if start and end:
        for date in dailies:
            if start <= date <= end:
                dates.add(date)
    n = 0
    for date in sorted(d for d in dates if owns_date(d)):
        daily = dailies.get(date) or {}
        for draft in daily.get("drafts") or []:
            n += 1
            ev = draft.get("event_name") or ""
            ev_label = humanize_ident(ev) if ev else ""
            title = (draft.get("title") or draft.get("place") or ev_label or i18n(data, "draft")).strip()
            if ev_label and ev_label.lower() not in title.lower():
                list_title = f"{title} · {ev_label}" if title else ev_label
            else:
                list_title = title
            drafts.append({
                "slug": unique_id("draft", date, str(n)),
                "kind": "draft",
                "title": list_title,
                "event_label": ev_label,
                "date": date,
                "draft": draft,
            })
    return recorded, themes, drafts


def view_opportunities(data: dict, run: dict, run_id: str, default: bool) -> tuple[str, str, str]:
    lang = data.get("lang") or "en"
    recorded, themes, drafts = _opp_items(data, run)
    default_slug = ""
    if drafts:
        default_slug = drafts[0]["slug"]
    elif recorded:
        default_slug = recorded[0]["slug"]
    elif themes:
        default_slug = themes[0]["slug"]
    group = unique_id("opp", run_id)
    labels: list[str] = []
    details: list[str] = []
    radios: list[str] = []
    extra: list[str] = []

    def add_control(item: dict, pill: str, sub: str = "") -> None:
        item_id = unique_id("opp", run_id, item["slug"])
        on = ' class="is-active"' if item["slug"] == default_slug else ""
        chk = " checked" if item["slug"] == default_slug else ""
        radios.append(f'<input class="sr" type="radio" name="{esc(group)}" id="{esc(item_id)}"{chk}>')
        extra.append(
            f'#{css_ident(item_id)}:checked ~ .app [data-opp-detail="{item_id}"] {{ display: block !important; }}'
        )
        extra.append(
            f'#{css_ident(item_id)}:checked ~ .app [data-mod="opportunities"][data-run="{run_id}"] .list label[for="{item_id}"] {{ background: var(--fill); }}'
        )
        extra_sub = f"<span>{esc(sub)}</span>" if sub else ""
        labels.append(
            f'<label{on} for="{esc(item_id)}"><span class="t">{esc(item["title"] or "")}</span>'
            f'<span class="s"><span class="pill">{esc(pill)}</span>{extra_sub}</span></label>'
        )
        return item_id

    if drafts:
        labels.append(f'<h2>{esc(i18n(data, "group_drafts"))}</h2>')
        for item in drafts:
            draft = item["draft"]
            sub_bits = [fmt_date(item.get("date") or "", lang) or item.get("date") or ""]
            if draft.get("place") and draft.get("place") not in (item["title"] or ""):
                sub_bits.insert(0, draft["place"])
            item_id = add_control(item, i18n(data, "ready_to_send"), " · ".join(b for b in sub_bits if b))
            active = " is-active" if item["slug"] == default_slug else ""
            meta = []
            if item.get("date"):
                meta.append(f'<span>{esc(fmt_date(item["date"], lang) or item["date"])}</span>')
            if item.get("event_label"):
                meta.append(f'<span class="pill">{esc(item["event_label"])}</span>')
            if draft.get("place"):
                meta.append(f'<span>{esc(draft["place"])}</span>')
            blocks = []
            if draft.get("url"):
                blocks.append(
                    f'<p class="link-row"><a href="{esc(draft["url"])}" rel="noopener noreferrer" target="_blank">{esc(i18n(data, "open_source"))}</a></p>'
                )
            body = draft.get("draft") or ""
            if body:
                did = unique_id("opp-draft", run_id, item["slug"])
                blocks.append(
                    f'<div class="draft-block"><div class="draft-head"><h2>{esc(i18n(data, "draft"))}</h2>{copy_button(did, data)}</div>'
                    f'<pre class="draft" id="{esc(did)}" data-copy="{esc(body)}">{esc(body)}</pre></div>'
                )
            details.append(
                f'<article class="detail{active}" data-opp-detail="{esc(item_id)}">'
                f"<h1>{esc(item['title'])}</h1>"
                f'<div class="meta-row">{"".join(meta)}</div>'
                f"{''.join(blocks)}</article>"
            )

    if recorded:
        labels.append(f'<h2>{esc(i18n(data, "group_recorded"))}</h2>')
        for item in recorded:
            entry = item["entry"]
            pill = str(entry.get("status") or i18n(data, "recorded"))
            sub_bits = [item.get("channel") or "", fmt_date(entry.get("date") or "", lang) or entry.get("date") or ""]
            if item.get("event_label") and item["event_label"] not in (item["title"] or ""):
                sub_bits.insert(0, item["event_label"])
            item_id = add_control(item, pill, " · ".join(b for b in sub_bits if b))
            active = " is-active" if item["slug"] == default_slug else ""
            meta = []
            if entry.get("date"):
                meta.append(f'<span>{esc(fmt_date(entry["date"], lang))}</span>')
            if item.get("channel"):
                meta.append(f"<span>{esc(item['channel'])}</span>")
            if item.get("event_label"):
                meta.append(f'<span class="pill">{esc(item["event_label"])}</span>')
            if entry.get("status"):
                meta.append(f'<span class="pill">{esc(str(entry["status"]))}</span>')
            blocks = []
            if entry.get("source_url"):
                blocks.append(
                    f'<p class="link-row"><a href="{esc(entry["source_url"])}" rel="noopener noreferrer" target="_blank">{esc(i18n(data, "open_source"))}</a></p>'
                )
            if entry.get("reason"):
                blocks.append(f'<section class="group"><h2>{esc(i18n(data, "why_related"))}</h2><p>{esc(entry["reason"])}</p></section>')
            if entry.get("action") or entry.get("action_url"):
                act = esc(entry.get("action") or "")
                if entry.get("action_url"):
                    act += f' <a href="{esc(entry["action_url"])}" rel="noopener noreferrer" target="_blank">{esc(i18n(data, "open_action"))}</a>'
                blocks.append(f'<section class="group"><h2>{esc(i18n(data, "what_was_done"))}</h2><p>{act}</p></section>')
            result = entry.get("result")
            if result:
                if isinstance(result, (dict, list)):
                    text = format_field_value(result, lang)
                else:
                    text = str(result)
                blocks.append(f'<section class="group"><h2>{esc(i18n(data, "result"))}</h2><p>{esc(text)}</p></section>')
            details.append(
                f'<article class="detail{active}" data-opp-detail="{esc(item_id)}">'
                f"<h1>{esc(item['title'])}</h1>"
                f'<div class="meta-row">{"".join(meta)}</div>'
                f"{''.join(blocks)}</article>"
            )

    if themes:
        labels.append(f'<h2>{esc(i18n(data, "group_themes"))}</h2>')
        for item in themes:
            theme = item["theme"]
            item_id = add_control(item, i18n(data, "this_week_pill"))
            active = " is-active" if item["slug"] == default_slug else ""
            links = theme.get("links") or []
            link_html = ""
            if links:
                parts = [
                    f'<a href="{esc(lk.get("href") or "")}" rel="noopener noreferrer" target="_blank">{esc(lk.get("label") or lk.get("href") or "")}</a>'
                    for lk in links if lk.get("href")
                ]
                if parts:
                    link_html = f'<p class="link-row">{" · ".join(parts)}</p>'
            body = theme.get("html") or esc(theme.get("text") or "")
            details.append(
                f'<article class="detail{active}" data-opp-detail="{esc(item_id)}">'
                f"<h1>{esc(item['title'] or i18n(data, 'opportunity_theme'))}</h1>"
                f"{link_html}{body}</article>"
            )

    if not recorded and not themes and not drafts:
        labels.append(f'<p class="empty-list">{esc(i18n(data, "no_opportunities"))}</p>')

    hidden = "" if default else " hidden"
    panel_id = ' id="view-opportunities"' if default else ""
    section = f"""
    <section class="mod split run-panel"{panel_id} data-mod="opportunities" data-run="{esc(run_id)}"{hidden}>
      <div class="list">
        {"".join(labels)}
      </div>
      <div class="pane">{"".join(details)}</div>
    </section>
    """
    return "".join(radios), "".join(extra), section


def _post_by_id(run: dict, pid: str) -> dict | None:
    if not pid:
        return None
    for post in run.get("posts") or []:
        if post.get("post_id") == pid:
            return post
    return None


def _asset_by_id(run: dict, aid: str) -> dict | None:
    if not aid:
        return None
    for asset in run.get("assets") or []:
        if asset.get("asset_id") == aid:
            return asset
    return None


def _log_for_post(run: dict, pid: str) -> dict | None:
    if not pid:
        return None
    for entry in run.get("log") or []:
        if entry.get("post_id") == pid:
            return entry
    return None


def view_plan(data: dict, run: dict, run_id: str, default: bool) -> tuple[str, str, str]:
    lang = data.get("lang") or "en"
    days = run.get("days") or []
    cutoff = recorded_cutoff(data, run)
    default_slug = default_day_slug(run, cutoff)
    dailies = data.get("dailies") or {}
    group = unique_id("day", run_id)
    labels: list[str] = []
    details: list[str] = []
    radios: list[str] = []
    extra: list[str] = []

    if days:
        labels.append(f'<h2>{esc(i18n(data, "group_days"))}</h2>')
    else:
        labels.append(f'<p class="empty-list">{esc(i18n(data, "no_plan_days"))}</p>')

    for day in days:
        slug = _day_slug(day.get("day") or "")
        day_id = unique_id("day", run_id, slug)
        on = ' class="is-active"' if slug == default_slug else ""
        chk = " checked" if slug == default_slug else ""
        radios.append(f'<input class="sr" type="radio" name="{esc(group)}" id="{esc(day_id)}"{chk}>')
        extra.append(
            f'#{css_ident(day_id)}:checked ~ .app [data-day-detail="{day_id}"] {{ display: block !important; }}'
        )
        extra.append(
            f'#{css_ident(day_id)}:checked ~ .app [data-mod="plan"][data-run="{run_id}"] .list label[for="{day_id}"] {{ background: var(--fill); }}'
        )
        date_s = day.get("date") or ""
        has_daily = date_s in dailies
        if has_daily:
            pill = i18n(data, "pill_daily")
        elif not date_s:
            pill = i18n(data, "not_recorded")
        else:
            pill = i18n(data, "pill_no_daily")
        labels.append(
            f'<label{on} for="{esc(day_id)}"><span class="t">{esc(day.get("day") or slug)}</span>'
            f'<span class="s"><span class="pill">{esc(pill)}</span><span>{esc(fmt_date(date_s, lang) or date_s)}</span></span></label>'
        )
        active = " is-active" if slug == default_slug else ""
        items = []
        for it in day.get("items") or []:
            ev = humanize_ident(it.get("event_name") or "") or i18n(data, "opportunity_items")
            bits = []
            if it.get("channel"):
                bits.append(esc(it["channel"]))
            if it.get("max_hits") not in (None, ""):
                bits.append(esc(f"×{it['max_hits']}"))
            meta = f' <span class="st">{" · ".join(bits)}</span>' if bits else ""
            how = []
            if it.get("where"):
                how.append(esc(it["where"]))
            if it.get("how"):
                how.append(esc(it["how"]))
            how_html = f'<div class="st">{" — ".join(how)}</div>' if how else ""
            items.append(f"<li><strong>{esc(ev)}</strong>{meta}{how_html}</li>")
        item_sec = (
            f'<section class="group"><h2>{esc(i18n(data, "day_items"))}</h2><ul>{"".join(items)}</ul></section>'
            if items else f'<section class="group"><h2>{esc(i18n(data, "day_items"))}</h2><p class="help">{esc(i18n(data, "no_day_items"))}</p></section>'
        )
        post_blocks = []
        for pid in day.get("posts") or []:
            post = _post_by_id(run, pid) or {"post_id": pid}
            logged = _log_for_post(run, pid)
            if logged and logged.get("status"):
                note = str(logged.get("status"))
                if logged.get("result"):
                    res = logged["result"]
                    note += " · " + (format_field_value(res, lang) if isinstance(res, (dict, list)) else str(res))
            elif post.get("status"):
                note = str(post["status"])
                if str(post["status"]).lower() == "planned":
                    note = i18n(data, "post_planned")
            else:
                note = i18n(data, "post_planned")
            draft = post.get("draft") or ""
            did = unique_id("plan-draft", run_id, pid)
            post_title = humanize_ident(post.get("post_id") or pid)
            block = (
                f"<p><strong>{esc(post_title)}</strong>"
                f"{(' · ' + esc(post.get('format') or '')) if post.get('format') else ''}</p>"
                f'<p class="st"><b>{esc(i18n(data, "status"))}</b> {esc(note)}</p>'
            )
            if post.get("hook"):
                block += f'<p class="st"><b>{esc(i18n(data, "hook"))}</b> {esc(post["hook"])}</p>'
            if post.get("cta"):
                block += f'<p class="link-row"><a href="{esc(post["cta"])}" rel="noopener noreferrer" target="_blank">{esc(post["cta"])}</a></p>'
            if draft:
                block += (
                    f'<div class="draft-block"><div class="draft-head"><h2>{esc(i18n(data, "draft"))}</h2>{copy_button(did, data)}</div>'
                    f'<pre class="draft" id="{esc(did)}" data-copy="{esc(draft)}">{esc(draft)}</pre></div>'
                )
            post_blocks.append(block)
        if post_blocks:
            item_sec += f'<section class="group"><h2>{esc(i18n(data, "day_posts"))}</h2>{"".join(post_blocks)}</section>'
        assets = []
        for aid in day.get("assets") or []:
            asset = _asset_by_id(run, aid) or {"asset_id": aid}
            what = asset.get("what") or ""
            where = asset.get("where") or ""
            extra_t = " — ".join(x for x in (what, where) if x)
            assets.append(f"<li>{esc(humanize_ident(asset.get('asset_id') or aid))}{(' — ' + esc(extra_t)) if extra_t else ''}</li>")
        if assets:
            item_sec += f'<section class="group"><h2>{esc(i18n(data, "day_assets"))}</h2><ul>{"".join(assets)}</ul></section>'
        prep_check = []
        if day.get("prep"):
            prep_check.append(f'<p><b>{esc(i18n(data, "prep"))}</b> {esc(day["prep"])}</p>')
        if day.get("check"):
            prep_check.append(f'<p><b>{esc(i18n(data, "check"))}</b> {esc(day["check"])}</p>')
        if prep_check:
            item_sec += f'<section class="group"><h2>{esc(i18n(data, "day_prep"))}</h2>{"".join(prep_check)}</section>'
        day_logs = [e for e in (run.get("log") or []) if e.get("date") == date_s]
        if day_logs:
            lis = []
            for entry in day_logs:
                label = humanize_ident(entry.get("event_name") or entry.get("post_id") or entry.get("asset_id") or "")
                st = entry.get("status") or ""
                lis.append(f"<li>{esc(label)}{(' · ' + esc(str(st))) if st else ''}</li>")
            item_sec += f'<section class="group"><h2>{esc(i18n(data, "day_log"))}</h2><ul>{"".join(lis)}</ul></section>'
        if has_daily:
            item_sec += (
                f'<section class="group"><h2>{esc(i18n(data, "day_daily"))}</h2>'
                f'{dailies[date_s].get("html") or ""}</section>'
            )
        details.append(
            f'<article class="detail{active}" data-day-detail="{esc(day_id)}">'
            f'<header class="datebar"><div><h1>{esc(day.get("day") or slug)}</h1>'
            f'<p class="meta">{esc(fmt_date(date_s, lang) or date_s)}</p></div></header>'
            f"{item_sec}</article>"
        )

    if days:
        review_id = unique_id("day", run_id, "review")
        labels.append(
            f'<label for="{esc(review_id)}"><span class="t">{esc(i18n(data, "week_review"))}</span>'
            f'<span class="s">{esc(fmt_date(run.get("week_start"), lang))}</span></label>'
        )
        radios.append(f'<input class="sr" type="radio" name="{esc(group)}" id="{esc(review_id)}">')
        extra.append(
            f'#{css_ident(review_id)}:checked ~ .app [data-day-detail="{review_id}"] {{ display: block !important; }}'
        )
        extra.append(
            f'#{css_ident(review_id)}:checked ~ .app [data-mod="plan"][data-run="{run_id}"] .list label[for="{review_id}"] {{ background: var(--fill); }}'
        )
        happened = []
        for entry in run.get("log") or []:
            label = humanize_ident(entry.get("event_name") or entry.get("post_id") or entry.get("asset_id") or "")
            happened.append(
                f"<li>{esc(entry.get('date') or '')} — {esc(label)}"
                f"{(' · ' + esc(str(entry.get('status')))) if entry.get('status') else ''}</li>"
            )
        missing_days = []
        for day in days:
            ds = day.get("date") or ""
            if ds and ds not in dailies:
                missing_days.append(ds)
        review_secs = []
        if happened:
            review_secs.append(f'<section class="group"><h2>{esc(i18n(data, "review_happened"))}</h2><ul>{"".join(happened)}</ul></section>')
        else:
            review_secs.append(f'<section class="group"><h2>{esc(i18n(data, "review_happened"))}</h2><p class="help">{esc(i18n(data, "no_log"))}</p></section>')
        snap = snapshot_fields(run.get("snapshot") or {}, lang)
        if snap:
            rows = "".join(f"<tr><td>{esc(k)}</td><td>{esc(v)}</td></tr>" for k, v in snap)
            review_secs.append(
                f'<section class="group"><h2>{esc(i18n(data, "review_numbers"))}</h2>'
                f'<table class="rows"><tr><th>{esc(i18n(data, "field"))}</th><th>{esc(i18n(data, "record"))}</th></tr>{rows}</table></section>'
            )
        if missing_days:
            lis = "".join(f"<li>{esc(fmt_date(d, lang) or d)} — {esc(i18n(data, "pill_no_daily"))}</li>" for d in missing_days)
            review_secs.append(f'<section class="group"><h2>{esc(i18n(data, "review_gaps"))}</h2><ul>{lis}</ul></section>')
        details.append(
            f'<article class="detail" data-day-detail="{esc(review_id)}">'
            f'<header class="datebar"><div><h1>{esc(i18n(data, "week_review"))}</h1>'
            f'<p class="meta">{esc(fmt_date(run.get("week_start"), lang))} – {esc(fmt_date(run.get("week_end"), lang))}</p></div></header>'
            f'<p class="help flush">{esc(i18n(data, "review_note"))}</p>'
            f"{''.join(review_secs)}</article>"
        )

    hidden = "" if default else " hidden"
    panel_id = ' id="view-plan"' if default else ""
    section = f"""
    <section class="mod split run-panel"{panel_id} data-mod="plan" data-run="{esc(run_id)}"{hidden}>
      <div class="list">
        {"".join(labels)}
      </div>
      <div class="pane">{"".join(details)}</div>
    </section>
    """
    return "".join(radios), "".join(extra), section



def _top_note(data: dict, run: dict | None) -> str:
    lang = data.get("lang") or "en"
    cutoff = recorded_cutoff(data, run)
    if cutoff:
        return i18n(data, "cutoff_note").replace("{date}", fmt_date(cutoff, lang))
    if run and run.get("week_start"):
        return i18n(data, "plan_week_note").replace(
            "{start}", fmt_date(run.get("week_start"), lang)
        ).replace("{end}", fmt_date(run.get("week_end"), lang) or "")
    return i18n(data, "readonly_short")


def render_workbench(data: dict, css: str, js: str) -> str:
    lang = data.get("lang") or "en"
    title = data.get("title") or data.get("product") or "Playbook"
    runs = data.get("runs") or []
    default_id = data.get("default_run") or (runs[0]["id"] if runs else "")
    default_run = next((r for r in runs if r.get("id") == default_id), runs[0] if runs else None)

    radios = [
        '<input class="sr" type="radio" name="mod" id="mod-profile" checked>',
        '<input class="sr" type="radio" name="mod" id="mod-channels">',
        '<input class="sr" type="radio" name="mod" id="mod-opportunities">',
        '<input class="sr" type="radio" name="mod" id="mod-plan">',
    ]
    first_ch = True
    for ch in data.get("channels") or []:
        cid = ch.get("id") or ""
        chk = " checked" if first_ch else ""
        first_ch = False
        radios.append(f'<input class="sr" type="radio" name="ch" id="ch-{esc(cid)}"{chk}>')

    week_control = ""
    if len(runs) > 1:
        opts = []
        for run in reversed(runs):
            rid = run.get("id") or ""
            label = run_choice_label(run, lang)
            sel = " selected" if rid == default_id else ""
            opts.append(f'<option value="{esc(rid)}"{sel}>{esc(label)}</option>')
        week_control = f'<select id="week-select" aria-label="{esc(i18n(data, "week_select"))}">{"".join(opts)}</select>'

    styles: list[str] = []
    opp_html: list[str] = []
    plan_html: list[str] = []
    for run in runs:
        rid = run.get("id") or ""
        is_def = rid == default_id
        opp_radios, opp_css, opp_sec = view_opportunities(data, run, rid, is_def)
        plan_radios, plan_css, plan_sec = view_plan(data, run, rid, is_def)
        radios.append(opp_radios)
        radios.append(plan_radios)
        if opp_css:
            styles.append(opp_css)
        if plan_css:
            styles.append(plan_css)
        opp_html.append(opp_sec)
        plan_html.append(plan_sec)

    style_tag = f"<style>\n{chr(10).join(styles)}\n</style>" if styles else ""

    html = f"""<!DOCTYPE html>
<html lang="{esc(lang)}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light">
  <title>{esc(title)}</title>
  <style>
{css}
  </style>
</head>
<body>
{"".join(radios)}
{style_tag}
  <header class="topbar">
    <span class="mark">{esc(title)}</span>
    <span class="tools">{week_control}<span class="note">{esc(_top_note(data, default_run))}</span></span>
  </header>
  <div class="app">
    <aside class="sidebar">
      <div class="project">
        <span class="project-mark">{icon("mark", 16)}</span>
        <span class="project-meta"><span class="n">{esc(title)}</span><span class="k">{esc(i18n(data, "project_kind"))}</span></span>
      </div>
      <nav class="nav" aria-label="{esc(i18n(data, "nav_aria"))}">
        <label for="mod-profile">{icon("profile")}{esc(i18n(data, "nav_profile"))}</label>
        <label for="mod-channels">{icon("channels")}{esc(i18n(data, "nav_channels"))}</label>
        <label for="mod-opportunities">{icon("opportunities")}{esc(i18n(data, "nav_opportunities"))}</label>
        <label for="mod-plan">{icon("plan")}{esc(i18n(data, "nav_plan"))}</label>
      </nav>
      <div class="account"><span class="avatar">{icon("user", 13)}</span><span class="account-label">{esc(i18n(data, "readonly_short"))}</span></div>
    </aside>
    <div class="workspace">
      {view_profile(data, default_run)}
      {view_channels(data, default_run)}
      {"".join(opp_html)}
      {"".join(plan_html)}
    </div>
  </div>
  <noscript><p class="ns">{esc(i18n(data, "noscript"))}</p></noscript>
  <script>
{js}
  </script>
</body>
</html>
"""
    return html


def stage_a_skip_message() -> str:
    return (
        "No HTML preview is generated after Stage A. The preview is written only when "
        "Stage B produces the weekly playbook. No preview file was written.\n"
        "第一阶段完成后不再生成 HTML 预览。预览只在第二阶段写出本周 Playbook 之后生成。未写入任何预览文件。"
    )
