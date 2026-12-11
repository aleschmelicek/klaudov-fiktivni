/* Kvíz „Znáte Vysočinu?“ – losuje otázky z kviz-data.js, míchá odpovědi,
   počítá body a pamatuje si nejlepší výsledek v tomto prohlížeči. */
(function () {
  "use strict";
  /* Kontrola dat: otázku s chybou vynecháme a napíšeme proč do konzole (F12). */
  function problem(item) {
    if (!item || typeof item.q !== "string" || !item.q.trim()) return "chybí text otázky";
    if (!Array.isArray(item.a) || item.a.length !== 4) return "nemá přesně 4 možnosti";
    for (var i = 0; i < item.a.length; i++) {
      if (typeof item.a[i] !== "string" || !item.a[i].trim()) return "některá možnost je prázdná";
      if (item.a.indexOf(item.a[i]) !== i) return "dvě možnosti jsou stejné";
    }
    if (typeof item.ok !== "string") return "chybí správná odpověď (ok)";
    if (item.a.indexOf(item.ok) === -1) return "správná odpověď (ok) není mezi možnostmi";
    if (!item.info) return "chybí vysvětlení (info)";
    return "";
  }
  var all = (window.KVIZ_OTAZKY || []).filter(function (item, n) {
    var p = problem(item);
    if (p && window.console) console.warn("Kvíz: otázka č. " + (n + 1) + " vynechána – " + p + ".", item);
    return !p;
  });
  var root = document.getElementById("kviz");
  if (!root || !all.length) return;

  var $ = function (sel) { return root.querySelector(sel); };
  var screens = {
    start: $('[data-screen="start"]'),
    question: $('[data-screen="question"]'),
    result: $('[data-screen="result"]')
  };
  var BEST_KEY = "klaudov-kviz-rekord";
  var round = [], idx = 0, score = 0, answered = false;

  function shuffle(arr) {
    var a = arr.slice();
    for (var i = a.length - 1; i > 0; i--) {
      var j = Math.floor(Math.random() * (i + 1));
      var t = a[i]; a[i] = a[j]; a[j] = t;
    }
    return a;
  }

  function getBest() {
    try { return JSON.parse(localStorage.getItem(BEST_KEY)) || null; } catch (e) { return null; }
  }
  function saveBest(pct, text) {
    try { localStorage.setItem(BEST_KEY, JSON.stringify({ pct: pct, text: text })); } catch (e) { /* nevadí */ }
  }

  function show(name) {
    Object.keys(screens).forEach(function (k) { screens[k].hidden = k !== name; });
  }

  function plural(n, one, few, many) {
    return n === 1 ? one : (n >= 2 && n <= 4 ? few : many);
  }

  function renderStart() {
    $("[data-total]").textContent = all.length;
    var best = getBest(), el = $("[data-best]");
    if (best) { el.textContent = "Váš dosavadní rekord: " + best.text; el.hidden = false; }
    show("start");
  }

  function start(count) {
    round = shuffle(all).slice(0, Math.min(count, all.length));
    idx = 0; score = 0;
    show("question");
    renderQuestion();
  }

  function renderQuestion() {
    var item = round[idx];
    answered = false;
    $("[data-counter]").textContent = "Otázka " + (idx + 1) + " z " + round.length;
    $("[data-score]").textContent = "Body: " + score;
    $("[data-bar]").style.width = (idx / round.length * 100) + "%";
    var qEl = $("[data-question]");
    qEl.textContent = item.q;

    var box = $("[data-answers]");
    box.innerHTML = "";
    shuffle(item.a.map(function (text) { return { text: text, correct: text === item.ok }; }))
      .forEach(function (opt, i) {
        var b = document.createElement("button");
        b.type = "button";
        b.className = "quiz-answer";
        b.innerHTML = '<span class="quiz-letter">' + "ABCD".charAt(i) + "</span>";
        b.appendChild(document.createTextNode(opt.text));
        b.dataset.correct = opt.correct ? "1" : "0";
        b.addEventListener("click", function () { choose(b); });
        box.appendChild(b);
      });

    $("[data-feedback]").hidden = true;
    $("[data-next]").hidden = true;
    qEl.focus({ preventScroll: true });
    if (idx > 0) screens.question.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  function choose(btn) {
    if (answered) return;
    answered = true;
    var item = round[idx];
    var ok = btn.dataset.correct === "1";
    if (ok) score++;

    Array.prototype.forEach.call($("[data-answers]").children, function (b) {
      b.disabled = true;
      if (b.dataset.correct === "1") b.classList.add("is-correct");
    });
    if (!ok) btn.classList.add("is-wrong");

    $("[data-score]").textContent = "Body: " + score;
    $("[data-bar]").style.width = ((idx + 1) / round.length * 100) + "%";
    var verdict = $("[data-verdict]");
    verdict.textContent = ok ? "Správně!" : "Bohužel. Správně je: " + item.a[0];
    verdict.className = "quiz-verdict " + (ok ? "ok" : "bad");
    $("[data-info]").textContent = item.info;
    var src = $("[data-src]");
    src.textContent = item.src[0];
    src.href = item.src[1];
    $("[data-feedback]").hidden = false;

    var next = $("[data-next]");
    next.textContent = idx + 1 < round.length ? "Další otázka" : "Zobrazit výsledek";
    next.hidden = false;
    next.focus({ preventScroll: true });
  }

  function finish() {
    var n = round.length, pct = Math.round(score / n * 100);
    $("[data-result-score]").textContent = score + " / " + n;
    var title, text;
    if (pct === 100) { title = "Rodilý Vysočiňák!"; text = "Bez jediné chyby. Klaudov by vás hned zvolil kronikářem."; }
    else if (pct >= 80) { title = "Výborně!"; text = "Vysočinu znáte opravdu dobře. Na náves Klaudova byste trefili i potmě."; }
    else if (pct >= 50) { title = "Slušný výkon"; text = "Základy máte. Pár výletů na Vysočinu a příště to bude za plný počet."; }
    else { title = "Je co objevovat"; text = "Vysočina vás ještě překvapí. Zkuste to znovu – otázky se pokaždé losují jinak."; }
    $("[data-result-title]").textContent = title;
    $("[data-result-text]").textContent = text;

    var best = getBest(), bestEl = $("[data-result-best]");
    var label = score + " " + plural(score, "bod", "body", "bodů") + " z " + n + " (" + pct + " %)";
    if (!best || pct > best.pct) {
      saveBest(pct, label);
      bestEl.textContent = best ? "Nový rekord! Předchozí byl " + best.text + "." : "Tohle je váš první výsledek – zkuste ho překonat.";
    } else {
      bestEl.textContent = "Váš rekord: " + best.text;
    }
    show("result");
    screens.result.focus({ preventScroll: true });
    screens.result.scrollIntoView({ behavior: "smooth", block: "start" });
  }

  root.querySelectorAll("[data-start]").forEach(function (b) {
    b.addEventListener("click", function () { start(parseInt(b.dataset.start, 10)); });
  });
  $("[data-next]").addEventListener("click", function () {
    idx++;
    if (idx < round.length) renderQuestion(); else finish();
  });
  $("[data-again]").addEventListener("click", renderStart);

  renderStart();
})();
