(function () {
  "use strict";
  var mods = ["profile", "channels", "opportunities", "plan"];

  function checkedId(name) {
    var nodes = document.querySelectorAll('input[name="' + name + '"]');
    for (var i = 0; i < nodes.length; i++) if (nodes[i].checked) return nodes[i].id;
    return "";
  }

  function currentRun() {
    var sel = document.getElementById("week-select");
    if (sel && sel.value) return sel.value;
    var panel = document.querySelector('.run-panel[data-mod="plan"]:not([hidden]), .run-panel[data-mod="opportunities"]:not([hidden])');
    return panel ? panel.getAttribute("data-run") || "" : "";
  }

  function panel(mod, run) {
    if (mod === "channels") return document.getElementById("view-channels");
    if (mod === "profile") return document.getElementById("view-profile");
    var sel = '.run-panel[data-mod="' + mod + '"]';
    if (run) sel += '[data-run="' + run + '"]';
    return document.querySelector(sel);
  }

  function currentHash() {
    var mod = (checkedId("mod") || "mod-profile").replace(/^mod-/, "") || "profile";
    var run = currentRun();
    var sub = "";
    if (mod === "channels") sub = checkedId("ch");
    if (mod === "opportunities") sub = checkedId(run ? "opp-" + run : "opp");
    if (mod === "plan") sub = checkedId(run ? "day-" + run : "day");
    var hash = "#" + mod;
    if (run && (mod === "opportunities" || mod === "plan")) hash += "/" + run;
    if (sub) hash += "/" + sub;
    return hash;
  }

  function applyRun(run) {
    if (!run) return;
    document.querySelectorAll(".run-panel").forEach(function (el) {
      el.hidden = el.getAttribute("data-run") !== run;
    });
    var sel = document.getElementById("week-select");
    if (sel && sel.value !== run) sel.value = run;
  }

  function applyHash() {
    var raw = (location.hash || "#profile").replace(/^#/, "");
    var parts = raw.split("/").filter(Boolean);
    var mod = parts[0] || "profile";
    if (mods.indexOf(mod) < 0) mod = "profile";
    var run = currentRun();
    var sub = "";
    if (mod === "channels") {
      sub = parts[1] || "";
    } else if (mod === "opportunities" || mod === "plan") {
      if (parts.length >= 3) {
        run = parts[1];
        sub = parts.slice(2).join("/");
      } else if (parts.length === 2) {
        if (document.querySelector('.run-panel[data-run="' + parts[1] + '"]')) run = parts[1];
        else sub = parts[1];
      }
    }
    applyRun(run);
    var modEl = document.getElementById("mod-" + mod);
    if (modEl) modEl.checked = true;
    if (sub) {
      var el = document.getElementById(sub);
      if (el) el.checked = true;
    }
  }

  function activateDetails(root, attr, selectedId) {
    if (!root) return;
    root.querySelectorAll("[" + attr + "]").forEach(function (el) {
      el.classList.toggle("is-active", !!selectedId && el.getAttribute(attr) === selectedId);
    });
    root.querySelectorAll(".list label").forEach(function (lab) {
      lab.classList.toggle("is-active", !!selectedId && lab.getAttribute("for") === selectedId);
    });
  }

  function applyView() {
    var modId = checkedId("mod") || "mod-profile";
    var mod = modId.replace(/^mod-/, "") || "profile";
    var run = currentRun();
    document.querySelectorAll(".mod").forEach(function (el) {
      var elMod = el.getAttribute("data-mod") || (el.id || "").replace(/^view-/, "");
      var on = elMod === mod && !el.hidden;
      el.classList.toggle("is-active", on);
    });
    activateDetails(document.getElementById("view-channels"), "data-ch-detail", checkedId("ch"));
    activateDetails(panel("opportunities", run), "data-opp-detail", checkedId(run ? "opp-" + run : "opp"));
    activateDetails(panel("plan", run), "data-day-detail", checkedId(run ? "day-" + run : "day"));
  }

  function syncHash() {
    var next = currentHash();
    if (location.hash !== next) {
      if (history.replaceState) history.replaceState(null, "", next);
      else location.hash = next;
    }
  }

  document.addEventListener("change", function (ev) {
    var t = ev.target;
    if (!t) return;
    if (t.id === "week-select") {
      applyRun(t.value);
      applyView();
      syncHash();
      return;
    }
    if (!t.name) return;
    if (t.name === "mod" || t.name === "ch" || t.name.indexOf("opp") === 0 || t.name.indexOf("day") === 0) {
      applyView();
      syncHash();
    }
  });
  window.addEventListener("hashchange", function () { applyHash(); applyView(); });
  document.addEventListener("DOMContentLoaded", function () { applyHash(); applyView(); });

  window.copyFrom = function (id, btn) {
    var el = document.getElementById(id);
    if (!el) return;
    var text = el.getAttribute("data-copy") || el.textContent || "";
    var copied = (btn && btn.getAttribute("data-copied")) || "Copied";
    function done() {
      if (!btn) return;
      var label = btn.querySelector(".copy-label") || btn;
      var prev = btn.getAttribute("data-label") || label.textContent;
      btn.setAttribute("data-label", prev);
      label.textContent = copied;
      setTimeout(function () { label.textContent = prev; }, 1500);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done).catch(function () { window.prompt("", text); });
    } else {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "readonly");
      ta.style.position = "fixed";
      ta.style.left = "-9999px";
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand("copy"); done(); } catch (e) { window.prompt("", text); }
      document.body.removeChild(ta);
    }
  };
})();
