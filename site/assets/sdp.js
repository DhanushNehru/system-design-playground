/* Progress tracking and index filtering for System Design Playground.
   Progress is stored in the visitor's browser only (localStorage). */
(function () {
  var KEY = "sdp-progress-v1";
  var TOTAL = 50;

  function getProgress() {
    try {
      var v = JSON.parse(localStorage.getItem(KEY));
      return Array.isArray(v) ? v : [];
    } catch (e) {
      return [];
    }
  }

  function setProgress(v) {
    try {
      localStorage.setItem(KEY, JSON.stringify(v));
    } catch (e) { /* private mode: progress just won't persist */ }
  }

  function updateSummary() {
    var el = document.getElementById("sdp-progress-summary");
    if (!el) return;
    var n = getProgress().length;
    el.textContent = n
      ? "Your progress: " + n + " of " + TOTAL + " concepts done (saved in this browser)"
      : "Your progress: open a concept and tick \u201cMark as done\u201d to track it here.";
  }

  function markDoneRows() {
    var p = getProgress();
    document.querySelectorAll("#sdp-table tbody tr").forEach(function (tr) {
      if (p.indexOf(tr.dataset.concept) >= 0) {
        var cell = tr.querySelector(".sdp-done-cell");
        if (cell) cell.textContent = "\u2713";
      }
    });
  }

  function initCheckbox() {
    var cb = document.getElementById("sdp-done");
    if (!cb) return;
    var id = cb.dataset.concept;
    cb.checked = getProgress().indexOf(id) >= 0;
    cb.addEventListener("change", function () {
      var p = getProgress();
      var i = p.indexOf(id);
      if (cb.checked && i < 0) p.push(id);
      if (!cb.checked && i >= 0) p.splice(i, 1);
      setProgress(p);
      updateSummary();
    });
  }

  function initFilters() {
    var bar = document.querySelector(".sdp-filters");
    if (!bar) return;
    bar.addEventListener("click", function (e) {
      var btn = e.target.closest("button");
      if (!btn) return;
      bar.querySelectorAll("button").forEach(function (b) {
        b.classList.toggle("active", b === btn);
      });
      var f = btn.dataset.filter;
      document.querySelectorAll("#sdp-table tbody tr").forEach(function (tr) {
        var show = f === "all" || tr.dataset.level === f || (f === "demo" && tr.dataset.demo === "yes");
        tr.style.display = show ? "" : "none";
      });
    });
  }

  function init() {
    initCheckbox();
    initFilters();
    updateSummary();
    markDoneRows();
  }


  /* In-browser demo runner (Pyodide, loaded from a CDN on first use). */
  var PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.26.4/full/";
  var pyodidePromise = null;

  function loadPyodideOnce() {
    if (pyodidePromise) return pyodidePromise;
    pyodidePromise = new Promise(function (resolve, reject) {
      var s = document.createElement("script");
      s.src = PYODIDE_URL + "pyodide.js";
      s.onload = function () {
        window.loadPyodide({ indexURL: PYODIDE_URL }).then(resolve, reject);
      };
      s.onerror = function () { reject(new Error("Could not load Pyodide. Check your connection.")); };
      document.head.appendChild(s);
    }).catch(function (e) { pyodidePromise = null; throw e; });
    return pyodidePromise;
  }

  document.addEventListener("click", function (e) {
    var btn = e.target.closest && e.target.closest(".sdp-run-btn");
    if (!btn) return;
    var box = btn.closest(".sdp-run");
    var out = box.querySelector(".sdp-run-out");
    var pre = box.previousElementSibling;
    while (pre && !(pre.classList && pre.classList.contains("highlight"))) pre = pre.previousElementSibling;
    if (!pre) return;
    var code = pre.querySelector("code").textContent;
    var label = btn.innerHTML;
    btn.disabled = true;
    btn.textContent = "Running...";
    out.hidden = false;
    out.classList.remove("sdp-err");
    out.textContent = "Loading Python...";
    loadPyodideOnce().then(function (py) {
      var text = "";
      py.setStdout({ batched: function (line) { text += line + "\n"; } });
      py.setStderr({ batched: function (line) { text += line + "\n"; } });
      var g = py.globals.get("dict")();
      g.set("__name__", "__main__");
      try {
        py.runPython(code, { globals: g });
        out.textContent = text || "(no output)";
      } finally {
        g.destroy();
      }
    }).catch(function (err) {
      out.classList.add("sdp-err");
      out.textContent = String(err && err.message ? err.message : err);
    }).then(function () {
      btn.disabled = false;
      btn.innerHTML = label;
    });
  });

  if (typeof document$ !== "undefined" && document$.subscribe) {
    document$.subscribe(init); /* MkDocs Material instant navigation */
  } else {
    document.addEventListener("DOMContentLoaded", init);
  }
})();
