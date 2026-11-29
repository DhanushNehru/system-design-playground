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

  if (typeof document$ !== "undefined" && document$.subscribe) {
    document$.subscribe(init); /* MkDocs Material instant navigation */
  } else {
    document.addEventListener("DOMContentLoaded", init);
  }
})();
