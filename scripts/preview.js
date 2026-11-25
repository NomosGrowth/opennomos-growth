
(function () {
  var dataEl = document.getElementById("preview-data");
  var DATA = JSON.parse(dataEl.textContent);
  var I = DATA.i18n;
  var ALL_TABS = ["today", "week", "opps", "drafts", "playbook", "brief", "channels", "confirm"];
  var state = {
    run: DATA.default_run || (DATA.runs[0] && DATA.runs[0].id) || "",
    date: DATA.default_date || DATA.today,
    tab: DATA.default_tab || (DATA.has_stage_b ? "today" : "brief")
  };

  function visibleTabs() {
    if (DATA.tabs && DATA.tabs.length) return DATA.tabs.slice();
    if (DATA.has_stage_b) {
      var tabs = ["today", "week", "opps", "drafts", "playbook"];
      if (DATA.brief) tabs.push("brief");
      if ((DATA.channels && DATA.channels.length) || (DATA.channels_overview && DATA.channels_overview.length)) tabs.push("channels");
      return tabs;
    }
    var t = [];
    if (DATA.brief) t.push("brief");
    if ((DATA.channels && DATA.channels.length) || (DATA.channels_overview && DATA.channels_overview.length)) t.push("channels");
    if ((DATA.brief && DATA.brief.confirm) || (DATA.channels || []).some(function (c) { return channelKind(c.status) === "pending"; })) t.push("confirm");
    return t.length ? t : ["brief"];
  }

  function channelBadge(status) {
    if (!status) return badge({ label: I.unrecorded, kind: "unrecorded" });
    return el("span", { class: "badge " + channelKind(status), text: status });
  }

  function $(id) { return document.getElementById(id); }
  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    attrs = attrs || {};
    Object.keys(attrs).forEach(function (k) {
      if (k === "class") n.className = attrs[k];
      else if (k === "html") n.innerHTML = attrs[k];
      else if (k === "text") n.textContent = attrs[k];
      else n.setAttribute(k, attrs[k]);
    });
    (kids || []).forEach(function (c) { if (c) n.appendChild(c); });
    return n;
  }
  function currentRun() {
    for (var i = 0; i < DATA.runs.length; i++) if (DATA.runs[i].id === state.run) return DATA.runs[i];
    return DATA.runs[0] || null;
  }
  function runDates(run) {
    var out = [];
    if (!run) return out;
    (run.days || []).forEach(function (d) { if (d.date) out.push(d.date); });
    if (!out.length && run.week_start && run.week_end) {
      var cur = run.week_start;
      while (cur <= run.week_end) {
        out.push(cur);
        var dt = new Date(cur + "T00:00:00");
        dt.setDate(dt.getDate() + 1);
        var m = String(dt.getMonth() + 1).padStart(2, "0");
        var day = String(dt.getDate()).padStart(2, "0");
        cur = dt.getFullYear() + "-" + m + "-" + day;
      }
    }
    return out;
  }
  function dayRow(run, dateStr) {
    if (!run) return null;
    var rows = run.days || [];
    for (var i = 0; i < rows.length; i++) if (rows[i].date === dateStr) return rows[i];
    return null;
  }
  function ruleByName(run, name) {
    if (!run || !name) return null;
    for (var i = 0; i < (run.rules || []).length; i++) if (run.rules[i].event_name === name) return run.rules[i];
    return null;
  }
  function assetById(run, id) {
    for (var i = 0; i < (run.assets || []).length; i++) if (run.assets[i].asset_id === id) return run.assets[i];
    return null;
  }
  function postById(run, id) {
    for (var i = 0; i < (run.posts || []).length; i++) if (run.posts[i].post_id === id) return run.posts[i];
    return null;
  }
  function logsOn(run, dateStr) {
    return (run && run.log || []).filter(function (e) { return e.date === dateStr; });
  }
  function statusInfo(value) {
    if (value === null || value === undefined || value === "") return { label: I.unrecorded, kind: "unrecorded" };
    var key = String(value).toLowerCase();
    var map = { handled: I.handled, skipped: I.skipped, none: I.none, published: I.published, moved: I.moved, dropped: I.dropped, planned: I.planned };
    if (map[key]) return { label: map[key], kind: key };
    return { label: String(value), kind: "other" };
  }
  function badge(info) {
    return el("span", { class: "badge " + info.kind, text: info.label });
  }
  function channelKind(status) {
    var raw = status || "";
    var s = raw.toLowerCase();
    if (raw.indexOf("做") === 0 || s === "do" || /^do\b/.test(s)) return "do";
    if (raw.indexOf("不做") === 0 || s.indexOf("don't") === 0 || s.indexOf("dont") === 0) return "skip";
    if (raw.indexOf("待确认") >= 0 || s.indexOf("to confirm") >= 0) return "pending";
    if (raw.indexOf("以后再说") === 0 || s.indexOf("later") === 0) return "later";
    return "other";
  }
  function safeHref(url) {
    if (!url) return null;
    if (/^(https?:|mailto:)/i.test(url) || url.charAt(0) === "#" || url.charAt(0) === ".") return url;
    if (/^[a-z][a-z0-9+.-]*:/i.test(url) || url.indexOf("//") === 0) return null;
    return url;
  }
  function extLink(href, label) {
    var u = safeHref(href);
    if (!u) return el("span", { text: label || "" });
    var a = el("a", { text: label || I.open_source, href: u });
    if (/^(https?:|mailto:)/i.test(u)) { a.target = "_blank"; a.rel = "noopener noreferrer"; }
    return a;
  }
  function setHtml(node, html) { node.innerHTML = html || ""; return node; }
  function escText(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function inlineMd(text) {
    if (!text) return "";
    var s = String(text);
    var out = "";
    var i = 0;
    while (i < s.length) {
      if (s.charAt(i) === "`") {
        var j = s.indexOf("`", i + 1);
        if (j !== -1) {
          out += "<code>" + escText(s.slice(i + 1, j)) + "</code>";
          i = j + 1;
          continue;
        }
      }
      if (s.charAt(i) === "*" && s.charAt(i + 1) === "*") {
        var k = s.indexOf("**", i + 2);
        if (k !== -1) {
          out += "<strong>" + inlineMd(s.slice(i + 2, k)) + "</strong>";
          i = k + 2;
          continue;
        }
      }
      if (s.charAt(i) === "[") {
        var m = s.slice(i).match(/^\[([^\]]+)\]\(([^)]+)\)/);
        if (m) {
          var href = safeHref(m[2].trim());
          var label = inlineMd(m[1]);
          if (href) {
            var extra = /^(https?:|mailto:)/i.test(href) ? ' target="_blank" rel="noopener noreferrer"' : "";
            out += '<a href="' + escText(href) + '"' + extra + ">" + label + "</a>";
          } else {
            out += label;
          }
          i += m[0].length;
          continue;
        }
      }
      out += escText(s.charAt(i));
      i += 1;
    }
    return out;
  }
  function sep() { return DATA.lang === "zh" ? "： " : ": "; }
  function labeled(tag, cls, label, text) {
    var node = el(tag, { class: cls || "" });
    if (label) node.appendChild(el("strong", { text: label + sep() }));
    var span = document.createElement("span");
    span.innerHTML = inlineMd(text);
    node.appendChild(span);
    return node;
  }
  function prose(tag, cls, text) {
    return el(tag, { class: cls || "", html: inlineMd(text) });
  }

  function parseHash() {
    var h = (location.hash || "").replace(/^#/, "");
    if (!h) return;
    var parts = {};
    h.split("&").forEach(function (p) {
      var kv = p.split("=");
      if (kv[0]) parts[decodeURIComponent(kv[0])] = decodeURIComponent(kv[1] || "");
    });
    if (parts.r) state.run = parts.r;
    if (parts.d) state.date = parts.d;
    if (parts.t) state.tab = parts.t;
  }
  function writeHash() {
    var parts = [];
    if (DATA.has_stage_b) {
      parts.push("r=" + encodeURIComponent(state.run || ""));
      parts.push("d=" + encodeURIComponent(state.date || ""));
    }
    parts.push("t=" + encodeURIComponent(state.tab));
    var next = "#" + parts.join("&");
    if (location.hash !== next) history.replaceState(null, "", next);
  }

  function copyText(text, btn, area) {
    function ok() {
      var old = btn.textContent;
      btn.textContent = I.copied;
      setTimeout(function () { btn.textContent = old; }, 1500);
      area.className = "copy-fallback";
    }
    function fallback() {
      area.className = "copy-fallback on";
      area.value = text;
      area.focus();
      area.select();
    }
    function tryExec() {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "readonly");
      ta.style.position = "fixed";
      ta.style.left = "-9999px";
      document.body.appendChild(ta);
      ta.select();
      var succeeded = false;
      try { succeeded = document.execCommand("copy"); } catch (err) { succeeded = false; }
      document.body.removeChild(ta);
      if (succeeded) ok(); else fallback();
    }
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(ok, tryExec);
    } else {
      tryExec();
    }
  }

  function renderChrome() {
    var run = currentRun();
    var weekSel = $("week-select");
    var weekControls = $("week-controls");
    var daybox = $("day-strip");
    var flags = $("view-flags");
    if (!DATA.has_stage_b) {
      if (weekControls) weekControls.classList.add("hidden");
      if (daybox) { daybox.classList.add("hidden"); daybox.innerHTML = ""; }
      flags.innerHTML = "";
      flags.appendChild(el("p", { class: "note", text: I.stage_a_note }));
      $("goal-line").textContent = "";
      return;
    }
    if (weekControls) weekControls.classList.remove("hidden");
    if (daybox) daybox.classList.remove("hidden");
    weekSel.innerHTML = "";
    DATA.runs.forEach(function (r, idx) {
      var opt = el("option", { value: r.id, text: r.label + (idx === DATA.runs.length - 1 ? " · " + I.latest : "") });
      weekSel.appendChild(opt);
    });
    weekSel.value = state.run;
    var dates = runDates(run);
    if (dates.length && dates.indexOf(state.date) < 0) state.date = dates[0];
    daybox.innerHTML = "";
    (run && run.days || []).forEach(function (d) {
      var logs = logsOn(run, d.date);
      var cls = "day-btn" + (d.date === state.date ? " on" : "") + (d.date === DATA.today ? " is-today" : "") + (logs.length ? " has-log" : "");
      var btn = el("button", { class: cls, type: "button" }, [
        el("strong", { text: d.day || "" }),
        el("small", { text: d.date || "" })
      ]);
      btn.addEventListener("click", function () { state.date = d.date; render(); });
      daybox.appendChild(btn);
    });
    flags.innerHTML = "";
    var bits = [];
    bits.push(I.viewing + " " + (state.date || "") + " · " + I.today_is + " " + DATA.today);
    if (state.date !== DATA.today) bits.push(I.not_today);
    if (run && run.week_end && run.week_end < DATA.today) bits.push(I.historical_week);
    flags.appendChild(el("p", { class: "meta", text: bits.join("  ·  ") }));
    if (run && run.bottleneck) {
      flags.appendChild(labeled("p", "", I.bottleneck, run.bottleneck));
    }
    if (run && run.growth_goal) {
      var g = labeled("p", "meta", I.goal, run.growth_goal);
      $("goal-line").replaceWith(g);
      g.id = "goal-line";
    } else {
      $("goal-line").textContent = "";
    }
  }

  function itemStatus(run, dateStr, kind, id) {
    var logs = logsOn(run, dateStr).filter(function (e) {
      if (kind === "event") return e.event_name === id;
      if (kind === "post") return e.post_id === id;
      if (kind === "asset") return e.asset_id === id;
      return false;
    });
    if (!logs.length) return statusInfo(null);
    return statusInfo(logs[logs.length - 1].status);
  }

  function renderToday() {
    var root = $("panel-today");
    root.innerHTML = "";
    var run = currentRun();
    if (!DATA.runs.length) {
      root.appendChild(el("p", { class: "note", text: I.no_runs }));
      return;
    }
    if (run && !run.has_plan) {
      root.appendChild(el("p", { class: "note", text: I.no_plan_json }));
    }
    var row = dayRow(run, state.date);
    root.appendChild(el("h2", { text: I.actions + " · " + (row && row.day ? row.day + " " : "") + state.date }));
    if (!row) {
      root.appendChild(el("p", { class: "note", text: I.no_plan_day }));
    } else {
      if (row.check) {
        root.appendChild(labeled("p", "muted", I.check, row.check));
      }
      if (row.prep) {
        root.appendChild(labeled("p", "muted", I.prep, row.prep));
      }
      var g1 = el("div", { class: "grid cols-2" });
      var c1 = el("section", { class: "card" }, [el("h3", { text: I.opp_items })]);
      if (!(row.items || []).length) c1.appendChild(el("p", { class: "muted", text: I.empty_section }));
      (row.items || []).forEach(function (item) {
        var st = itemStatus(run, state.date, "event", item.event_name);
        var block = el("div", {});
        var title = el("p", {});
        title.appendChild(el("strong", { class: "mono", text: item.event_name }));
        title.appendChild(document.createTextNode("  "));
        title.appendChild(badge(st));
        block.appendChild(title);
        if (item.channel) block.appendChild(labeled("p", "muted", I.channel, item.channel));
        if (item.max_hits != null) block.appendChild(labeled("p", "muted", I.max_hits, String(item.max_hits)));
        if (item.where) block.appendChild(labeled("p", "", I.where, item.where));
        if (item.how) block.appendChild(labeled("p", "", I.how, item.how));
        c1.appendChild(block);
      });
      g1.appendChild(c1);
      var c2 = el("section", { class: "card" }, [el("h3", { text: I.assets })]);
      if (!(row.assets || []).length) c2.appendChild(el("p", { class: "muted", text: I.empty_section }));
      (row.assets || []).forEach(function (id) {
        var a = assetById(run, id) || { asset_id: id };
        var st = itemStatus(run, state.date, "asset", id);
        var block = el("div", {});
        var title = el("p", {});
        title.appendChild(el("strong", { class: "mono", text: a.asset_id || id }));
        title.appendChild(document.createTextNode("  "));
        title.appendChild(badge(st));
        block.appendChild(title);
        if (a.what) block.appendChild(prose("p", "", a.what));
        if (a.channel || a.where) block.appendChild(el("p", { class: "muted", text: [a.channel, a.where].filter(Boolean).join(" · ") }));
        c2.appendChild(block);
      });
      g1.appendChild(c2);
      root.appendChild(g1);
      var c3 = el("section", { class: "card" }, [el("h3", { text: I.posts })]);
      if (!(row.posts || []).length) c3.appendChild(el("p", { class: "muted", text: I.empty_section }));
      (row.posts || []).forEach(function (id) {
        var p = postById(run, id) || { post_id: id };
        var stLog = itemStatus(run, state.date, "post", id);
        var st = stLog.kind === "unrecorded" ? statusInfo(p.status) : stLog;
        var block = el("div", {});
        var title = el("p", {});
        title.appendChild(el("strong", { class: "mono", text: p.post_id || id }));
        title.appendChild(document.createTextNode("  "));
        title.appendChild(badge(st));
        block.appendChild(title);
        var rel = [p.channel, p.theme ? I.theme + " " + p.theme : "", p.hook].filter(Boolean).join(" · ");
        if (rel) block.appendChild(el("p", { class: "muted", text: rel }));
        c3.appendChild(block);
      });
      root.appendChild(c3);
    }

    var real = el("section", {});
    real.appendChild(el("h2", { text: I.real }));
    real.appendChild(el("p", { class: "muted", text: I.real_help }));
    var realLogs = logsOn(run, state.date).filter(function (e) { return e.event_name; });
    if (!realLogs.length) {
      real.appendChild(el("p", { class: "note", text: I.real_none }));
    } else {
      realLogs.forEach(function (e) {
        var card = el("article", { class: "card" });
        var title = el("p", {});
        title.appendChild(el("strong", { class: "mono", text: e.event_name }));
        title.appendChild(document.createTextNode("  "));
        title.appendChild(badge(statusInfo(e.status)));
        card.appendChild(title);
        if (e.reason) card.appendChild(prose("p", "", e.reason));
        if (e.action) card.appendChild(prose("p", "", e.action));
        if (e.result) card.appendChild(prose("p", "muted", e.result));
        var links = el("p", {});
        if (e.source_url) links.appendChild(extLink(e.source_url, I.open_source));
        if (e.action_url) { links.appendChild(document.createTextNode("  ")); links.appendChild(extLink(e.action_url, I.open_source)); }
        if (e.source_url || e.action_url) card.appendChild(links);
        real.appendChild(card);
      });
    }
    root.appendChild(real);

    root.appendChild(el("h2", { text: I.daily_record }));
    var daily = DATA.dailies[state.date];
    if (!daily) root.appendChild(el("p", { class: "note", text: I.no_daily }));
    else {
      if (!realLogs.length) root.appendChild(el("p", { class: "muted", text: I.daily_not_log }));
      var box = el("div", { class: "card" });
      setHtml(box, daily.html || "");
      root.appendChild(box);
    }

    if (run && (run.confirm || []).length) {
      var conf = el("section", { class: "card" }, [el("h3", { text: I.confirm })]);
      var ul = el("ul", { class: "list" });
      run.confirm.forEach(function (item) {
        var li = el("li", {});
        setHtml(li, (item.checked ? "☑ " : "☐ ") + (item.html || ""));
        ul.appendChild(li);
      });
      conf.appendChild(ul);
      root.appendChild(conf);
    }
  }

  function renderWeek() {
    var root = $("panel-week");
    root.innerHTML = "";
    var run = currentRun();
    if (!run) { root.appendChild(el("p", { class: "note", text: I.no_runs })); return; }
    if (!run.has_plan) root.appendChild(el("p", { class: "note", text: I.no_plan_json }));
    if (run.lede_html) { var le = el("div", { class: "note" }); setHtml(le, run.lede_html); root.appendChild(le); }
    if (run.stage && run.stage.html) {
      var st = el("section", { class: "card" }, [el("h3", { text: I.bottleneck })]);
      setHtml(st.appendChild(el("div", {})), run.stage.html);
      root.appendChild(st);
    }
    if (run.channels_html) {
      var ch = el("section", { class: "card" }, [el("h3", { text: I.channels_week })]);
      setHtml(ch.appendChild(el("div", {})), run.channels_html);
      root.appendChild(ch);
    }
    if (run.metrics_html) {
      var mt = el("section", { class: "card" }, [el("h3", { text: I.metrics })]);
      setHtml(mt.appendChild(el("div", {})), run.metrics_html);
      root.appendChild(mt);
    }
    root.appendChild(el("h2", { text: I.week_strip }));
    var wrap = el("div", { class: "table-wrap" });
    var table = el("table", {});
    table.appendChild(el("thead", {}, [el("tr", {}, [
      el("th", { text: I.day }),
      el("th", { text: I.opp_items }),
      el("th", { text: I.assets + " / " + I.posts }),
      el("th", { text: I.check })
    ])]));
    var tb = el("tbody", {});
    (run.days || []).forEach(function (d) {
      var items = (d.items || []).map(function (it) {
        return (it.event_name || "") + (it.max_hits != null ? " ×" + it.max_hits : "");
      }).join("； ") || "—";
      var extras = [].concat(d.assets || [], d.posts || []).join(", ") || "—";
      var tr = el("tr", {});
      if (d.date === state.date) tr.style.background = "var(--sage-soft)";
      tr.appendChild(el("td", { text: (d.day || "") + " " + (d.date || "") }));
      tr.appendChild(el("td", { text: items }));
      tr.appendChild(el("td", { class: "mono", text: extras }));
      tr.appendChild(el("td", { html: inlineMd(d.check || "") }));
      tb.appendChild(tr);
    });
    table.appendChild(tb);
    wrap.appendChild(table);
    root.appendChild(wrap);
    if ((DATA.channels_overview || []).length) {
      root.appendChild(el("h2", { text: I.channels_map }));
      var t2 = el("table", {});
      t2.appendChild(el("thead", {}, [el("tr", {}, [
        el("th", { text: I.channel }),
        el("th", { text: I.status }),
        el("th", { text: I.theme })
      ])]));
      var tb2 = el("tbody", {});
      DATA.channels_overview.forEach(function (c) {
        tb2.appendChild(el("tr", {}, [
          el("td", { text: c.name }),
          el("td", {}, [badge({ label: c.status, kind: channelKind(c.status) })]),
          el("td", { text: c.play || "" })
        ]));
      });
      t2.appendChild(tb2);
      root.appendChild(el("div", { class: "table-wrap" }, [t2]));
    }
  }

  function renderOpps() {
    var root = $("panel-opps");
    root.innerHTML = "";
    var run = currentRun();
    root.appendChild(el("h2", { text: I.themes }));
    root.appendChild(el("p", { class: "muted", text: I.themes_help }));
    var themes = (run && run.themes) || [];
    var rules = (run && run.rules) || [];
    if (!themes.length && !rules.length) root.appendChild(el("p", { class: "note", text: I.empty_section }));
    var grid = el("div", { class: "grid cols-2" });
    themes.forEach(function (t) {
      var card = el("article", { class: "card" });
      card.appendChild(el("div", { class: "kicker", text: I.themes }));
      if (t.html) setHtml(card.appendChild(el("div", {})), t.html);
      else card.appendChild(el("h3", { text: t.name || "" }));
      grid.appendChild(card);
    });
    rules.forEach(function (r) {
      var card = el("article", { class: "card" });
      card.appendChild(el("div", { class: "kicker", text: I.channel + " · " + (r.channel || "") }));
      card.appendChild(el("h3", { class: "mono", text: r.event_name }));
      if (r.description) card.appendChild(prose("p", "", r.description));
      var meta = [];
      if (r.score != null) meta.push(I.score + " " + r.score);
      if (r.mode) meta.push(r.mode);
      if (r.limit_num != null) meta.push(I.limit + " " + r.limit_num);
      if (meta.length) card.appendChild(el("p", { class: "muted", text: meta.join(" · ") }));
      grid.appendChild(card);
    });
    root.appendChild(grid);
    if (run) {
      root.appendChild(el("h2", { text: I.real + " · " + state.date }));
      root.appendChild(el("p", { class: "muted", text: I.real_help + " " + I.rules_note }));
      var realLogs = logsOn(run, state.date).filter(function (e) { return e.event_name || e.post_id || e.asset_id; });
      if (!realLogs.length) root.appendChild(el("p", { class: "note", text: I.real_none }));
      realLogs.forEach(function (e) {
        var card = el("article", { class: "card" });
        var name = e.event_name || e.post_id || e.asset_id;
        var title = el("p", {});
        title.appendChild(el("strong", { class: "mono", text: name }));
        title.appendChild(document.createTextNode("  "));
        title.appendChild(badge(statusInfo(e.status)));
        card.appendChild(title);
        if (e.reason) card.appendChild(prose("p", "", e.reason));
        if (e.action) card.appendChild(prose("p", "", e.action));
        if (e.source_url) card.appendChild(el("p", {}, [extLink(e.source_url, I.open_source)]));
        root.appendChild(card);
      });
    }
  }

  function relatedForPost(run, post) {
    var bits = [];
    if (post.day) bits.push(I.day + " " + post.day);
    if (post.date) bits.push(post.date);
    if (post.theme) bits.push(I.theme + " " + post.theme);
    (post.material_assets || []).forEach(function (id) { bits.push(id); });
    var match = ruleByName(run, post.theme);
    if (match) bits.push(I.related + " " + match.event_name);
    return bits.join(" · ");
  }

  function renderDrafts() {
    var root = $("panel-drafts");
    root.innerHTML = "";
    var run = currentRun();
    if (!run) { root.appendChild(el("p", { class: "note", text: I.no_runs })); return; }
    root.appendChild(el("h2", { text: I.posts }));
    if (!(run.posts || []).length) root.appendChild(el("p", { class: "note", text: I.no_posts }));
    (run.posts || []).forEach(function (p) {
      var card = el("article", { class: "card" });
      var stLog = itemStatus(run, p.date || state.date, "post", p.post_id);
      var st = stLog.kind === "unrecorded" ? statusInfo(p.status) : stLog;
      var title = el("p", {});
      title.appendChild(el("strong", { class: "mono", text: p.post_id }));
      title.appendChild(document.createTextNode("  "));
      title.appendChild(badge(st));
      card.appendChild(title);
      var rel = relatedForPost(run, p);
      if (rel) card.appendChild(el("p", { class: "muted", text: rel }));
      if (p.channel || p.format) card.appendChild(el("p", { class: "muted", text: [p.channel, p.format, p.window].filter(Boolean).join(" · ") }));
      if (p.hook) card.appendChild(prose("p", "", p.hook));
      if (p.cta) card.appendChild(prose("p", "muted", p.cta));
      if (p.materials) card.appendChild(prose("p", "muted", p.materials));
      if (p.draft) {
        card.appendChild(el("div", { class: "draft", text: p.draft }));
        var area = el("textarea", { class: "copy-fallback", readonly: "readonly" });
        var btn = el("button", { class: "copy-btn", type: "button", text: I.copy });
        btn.addEventListener("click", function () { copyText(p.draft, btn, area); });
        card.appendChild(el("div", { class: "copy-row" }, [btn]));
        card.appendChild(area);
      } else {
        card.appendChild(el("p", { class: "muted", text: I.draft_empty }));
      }
      root.appendChild(card);
    });
    root.appendChild(el("h2", { text: I.assets }));
    if (!(run.assets || []).length) root.appendChild(el("p", { class: "note", text: I.no_assets }));
    (run.assets || []).forEach(function (a) {
      var card = el("article", { class: "card" });
      card.appendChild(el("p", {}, [el("strong", { class: "mono", text: a.asset_id })]));
      if (a.day) card.appendChild(el("p", { class: "muted", text: a.day }));
      if (a.what) card.appendChild(prose("p", "", a.what));
      if (a.channel || a.where) card.appendChild(el("p", { class: "muted", text: [a.channel, a.where].filter(Boolean).join(" · ") }));
      root.appendChild(card);
    });
  }

  function renderPlaybook() {
    var root = $("panel-playbook");
    root.innerHTML = "";
    var run = currentRun();
    if (!run || !run.playbook_html) {
      root.appendChild(el("p", { class: "note", text: I.empty_section }));
      return;
    }
    var art = el("article", { class: "playbook-body card" });
    setHtml(art, run.playbook_html);
    root.appendChild(art);
  }

  function renderBrief() {
    var root = $("panel-brief");
    if (!root) return;
    root.innerHTML = "";
    var brief = DATA.brief || {};
    if (!(brief.sections || []).length && !brief.lede_html) {
      root.appendChild(el("p", { class: "note", text: I.no_brief }));
      return;
    }
    if (brief.lede_html) {
      var lede = el("div", { class: "card brief-section" });
      setHtml(lede, brief.lede_html);
      root.appendChild(lede);
    }
    (brief.sections || []).forEach(function (sec) {
      var card = el("section", { class: "card brief-section" + (sec.kind === "confirm" ? " confirm-card" : "") });
      card.appendChild(el("h2", { text: sec.title || "" }));
      if (sec.html) setHtml(card.appendChild(el("div", { class: "brief-body" })), sec.html);
      root.appendChild(card);
    });
  }

  function renderOverviewTable() {
    var rows = DATA.channels_overview || [];
    if (!rows.length) return null;
    var t = el("table", {});
    t.appendChild(el("thead", {}, [el("tr", {}, [
      el("th", { text: I.channel }),
      el("th", { text: I.status }),
      el("th", { text: I.theme })
    ])]));
    var tb = el("tbody", {});
    rows.forEach(function (c) {
      tb.appendChild(el("tr", {}, [
        el("td", { text: c.name }),
        el("td", {}, [channelBadge(c.status)]),
        el("td", { text: c.play || "" })
      ]));
    });
    t.appendChild(tb);
    return el("div", { class: "table-wrap" }, [t]);
  }

  function renderChannels() {
    var root = $("panel-channels");
    if (!root) return;
    root.innerHTML = "";
    var channels = DATA.channels || [];
    if (!channels.length && !(DATA.channels_overview || []).length) {
      root.appendChild(el("p", { class: "note", text: I.no_channels }));
      return;
    }
    root.appendChild(el("p", { class: "note", text: I.channels_note }));
    (DATA.channel_notes || []).forEach(function (note) {
      var card = el("section", { class: "card brief-section" });
      if (note.title) card.appendChild(el("h3", { text: note.title }));
      if (note.html) setHtml(card.appendChild(el("div", { class: "brief-body" })), note.html);
      root.appendChild(card);
    });
    var overview = renderOverviewTable();
    if (overview) {
      root.appendChild(el("h2", { text: I.channels_map }));
      root.appendChild(overview);
    }
    if (!channels.length) return;
    root.appendChild(el("h2", { text: I.channel_toc }));
    var toc = el("div", { class: "channel-toc" });
    channels.forEach(function (c) {
      var a = el("a", { class: "toc-chip", href: "#channel-" + c.id });
      a.appendChild(document.createTextNode(c.name + " "));
      a.appendChild(channelBadge(c.status));
      a.addEventListener("click", function (ev) {
        ev.preventDefault();
        var target = $("channel-" + c.id);
        if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
      });
      toc.appendChild(a);
    });
    root.appendChild(toc);
    channels.forEach(function (c) {
      var card = el("article", { class: "card channel-card", id: "channel-" + c.id });
      var head = el("h3", {});
      head.appendChild(el("span", { text: c.name }));
      head.appendChild(document.createTextNode(" "));
      head.appendChild(channelBadge(c.status));
      card.appendChild(head);
      if (c.why_html || c.why) {
        var why = el("p", {});
        why.appendChild(el("strong", { text: I.why + sep() }));
        if (c.why_html) setHtml(why.appendChild(el("span", {})), c.why_html);
        else why.appendChild(el("span", { html: inlineMd(c.why) }));
        card.appendChild(why);
      }
      if (c.intro_html) setHtml(card.appendChild(el("div", { class: "brief-body" })), c.intro_html);
      (c.sections || []).forEach(function (sec) {
        if (sec.title) card.appendChild(el("h4", { class: "subhead", text: sec.title }));
        if (sec.html) setHtml(card.appendChild(el("div", { class: "brief-body" })), sec.html);
      });
      root.appendChild(card);
    });
  }

  function renderConfirm() {
    var root = $("panel-confirm");
    if (!root) return;
    root.innerHTML = "";
    root.appendChild(el("p", { class: "note", text: I.confirm_note }));
    var pending = (DATA.channels || []).filter(function (c) { return channelKind(c.status) === "pending"; });
    if (pending.length) {
      root.appendChild(el("h2", { text: I.pending_channels }));
      var list = el("div", {});
      pending.forEach(function (c) {
        var card = el("article", { class: "card confirm-card" });
        var head = el("h3", {});
        head.appendChild(el("span", { text: c.name }));
        head.appendChild(document.createTextNode(" "));
        head.appendChild(channelBadge(c.status));
        card.appendChild(head);
        if (c.why_html || c.why) {
          var why = el("p", {});
          why.appendChild(el("strong", { text: I.why + sep() }));
          if (c.why_html) setHtml(why.appendChild(el("span", {})), c.why_html);
          else why.appendChild(el("span", { html: inlineMd(c.why) }));
          card.appendChild(why);
        }
        var jump = el("p", {});
        var a = el("a", { href: "#channel-" + c.id, text: I.jump });
        a.addEventListener("click", function (ev) {
          ev.preventDefault();
          state.tab = "channels";
          render();
          var target = $("channel-" + c.id);
          if (target) target.scrollIntoView({ behavior: "smooth", block: "start" });
        });
        jump.appendChild(a);
        card.appendChild(jump);
        list.appendChild(card);
      });
      root.appendChild(list);
    }
    var confirm = DATA.brief && DATA.brief.confirm;
    if (confirm) {
      var card = el("section", { class: "card confirm-card" });
      card.appendChild(el("h2", { text: confirm.title || I.brief_confirm }));
      if (confirm.html) setHtml(card.appendChild(el("div", { class: "brief-body" })), confirm.html);
      root.appendChild(card);
    }
    if (!pending.length && !confirm) {
      root.appendChild(el("p", { class: "muted", text: I.empty_section }));
    }
  }

  function renderFooter() {
    var run = currentRun();
    var ul = $("source-list");
    ul.innerHTML = "";
    function add(label, href) {
      if (!href) return;
      var li = el("li", {});
      li.appendChild(el("span", { text: label + sep() }));
      li.appendChild(extLink(href, href));
      ul.appendChild(li);
    }
    add(I.source_brief, DATA.brief_rel);
    add(I.source_map, DATA.map_rel);
    if (run) {
      add(I.source_playbook, run.playbook_rel);
      add(I.source_plan, run.plan_rel);
    }
    var daily = DATA.dailies[state.date];
    if (daily && daily.rel) add(I.source_daily, daily.rel);
  }

  function applyTabVisibility() {
    var vis = visibleTabs();
    ALL_TABS.forEach(function (id) {
      var btn = $("tab-" + id);
      if (btn) btn.style.display = vis.indexOf(id) >= 0 ? "" : "none";
    });
    if (vis.indexOf(state.tab) < 0) state.tab = DATA.default_tab || vis[0] || "brief";
  }

  function showTab() {
    applyTabVisibility();
    ALL_TABS.forEach(function (id) {
      var btn = $("tab-" + id);
      var panel = $("panel-" + id);
      if (btn) btn.className = (state.tab === id) ? "on" : "";
      if (panel) panel.className = "panel" + (state.tab === id ? " on" : "");
    });
  }

  function render() {
    if (!currentRun() && DATA.runs.length) state.run = DATA.runs[DATA.runs.length - 1].id;
    renderChrome();
    renderToday();
    renderWeek();
    renderOpps();
    renderDrafts();
    renderPlaybook();
    renderBrief();
    renderChannels();
    renderConfirm();
    renderFooter();
    showTab();
    writeHash();
  }

  parseHash();
  $("week-select").addEventListener("change", function () {
    state.run = this.value;
    var run = currentRun();
    var dates = runDates(run);
    if (dates.indexOf(DATA.today) >= 0) state.date = DATA.today;
    else if (dates.length) {
      var inWeek = (run.daily_dates || []).filter(function (d) { return dates.indexOf(d) >= 0; });
      state.date = inWeek.length ? inWeek[inWeek.length - 1] : dates[0];
    }
    render();
  });
  ALL_TABS.forEach(function (id) {
    var btn = $("tab-" + id);
    if (btn) btn.addEventListener("click", function () { state.tab = id; render(); });
  });
  window.addEventListener("hashchange", function () { parseHash(); render(); });
  render();
})();
