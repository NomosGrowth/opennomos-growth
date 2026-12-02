# Example project

This folder shows what the `opennomos-playbook` Skill leaves in a project, laid out the
same way as `projects/<product>/`. It uses **illustrative data** (Northstar Notes is not
a real customer, and the links are placeholders); it teaches format, not facts.

```
projects/northstar-notes/
  brief.md           project background (Stage A)
  channel-map.md     fitting channels with plays, leads, items and the founder's decision (Stage A)
  runs/2026-11-09/   one week's playbook and plan JSON, from the "do" channels (Stage B)
  daily/             what was executed each day
  preview/           Stage B read-only workbench preview of the files above
```

| File | What it is |
| --- | --- |
| [brief.md](projects/northstar-notes/brief.md) | Project background: goal, product, ICP, alternatives, price, stage, resources, what was tried, assumptions |
| [channel-map.md](projects/northstar-notes/channel-map.md) | Overview table, then one section per fitting channel: status, why it may work, growth plays, leads, executable items, what was searched. The Skill skips channels that don't fit, with no "not applicable" list |
| [runs/2026-11-09/northstar-notes-growth-playbook-2026-11-09.md](projects/northstar-notes/runs/2026-11-09/northstar-notes-growth-playbook-2026-11-09.md) | The week: stage and bottleneck, channels in play, opportunities, goal, rule set JSON, D1–D7 plan, content calendar, assets, per-channel specifics, items to confirm |
| [runs/2026-11-09/northstar-notes-growth-plan-2026-11-09.json](projects/northstar-notes/runs/2026-11-09/northstar-notes-growth-plan-2026-11-09.json) | Plan file: `snapshot`, `rules` and `assets` with `channel`, the D1–D7 `plan`, a planned `content_calendar`, and `log` entries from the first days |
| [daily/2026-11-09.md](projects/northstar-notes/daily/2026-11-09.md), [daily/2026-11-10.md](projects/northstar-notes/daily/2026-11-10.md) | Daily records: which run is in force and what was handled that day; the same items are in the plan file's `log` |
| [preview/index.html](projects/northstar-notes/preview/index.html) | Stage B read-only workbench (product brief, channels, opportunities, execution plan). Generated only after the weekly playbook exists (`python3 skills/opennomos-playbook/scripts/render_preview.py examples/projects/northstar-notes`) |
