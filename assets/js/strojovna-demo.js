/* Strojovna – UKÁZKA se smyšlenými daty.
   Nic se nikam neposílá ani nenačítá; všechna čísla vymýšlí prohlížeč. */
(function () {
  "use strict";
  var root = document.getElementById("strojovna");
  if (!root) return;
  var $ = function (s) { return root.querySelector(s); };
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;

  var st = {
    temp: 31, cpu: 7, ram: 38, lte: 4, down: 62, ping: 34,
    ads: 1180 + Math.floor(Math.random() * 300), heat: false, upHours: 77,
    hot: 0, solved: false
  };
  /* teplota za 24 h – 48 bodů, mírný den/noc */
  var spark = [];
  for (var i = 0; i < 48; i++) spark.push(30 + 3 * Math.sin(i / 7.6) + Math.random() * 3);

  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function walk(v, step, a, b) { return clamp(v + (Math.random() - 0.5) * step, a, b); }

  var LTE = ["", "slabý", "slabší", "dobrý", "velmi dobrý", "výborný"];

  function tick() {
    if (st.heat) {
      st.temp = clamp(st.temp + 3.5 + Math.random() * 2, 26, 96);
      st.cpu = clamp(st.cpu + 12 + Math.random() * 6, 0, 100);
    } else {
      st.temp = st.temp > 36 ? st.temp - 4 : walk(st.temp, 1.6, 27, 36);
      st.cpu = st.cpu > 30 ? st.cpu - 12 : walk(st.cpu, 6, 2, 22);
    }
    st.ram = walk(st.ram, 1.2, 34, 44);
    if (Math.random() < 0.15) st.lte = clamp(st.lte + (Math.random() < 0.5 ? -1 : 1), 3, 5);
    st.down = walk(st.down, 8, 38, 95);
    st.ping = Math.round(walk(st.ping, 6, 24, 60));
    if (Math.random() < 0.6) st.ads += Math.floor(Math.random() * 4);

    spark.shift(); spark.push(st.temp);
    evaluate();
    render();
  }

  /* Stejná logika jako skutečná Strojovna: problém musí chvíli trvat,
     než přijde upozornění, a po vyřešení přijde „Vyřešeno“. */
  function evaluate() {
    var level = st.temp >= 90 ? "red" : st.temp >= 80 ? "orange" : "ok";
    if (level !== "ok") {
      st.hot++;
      if (st.hot === 3) toast((level === "red" ? "🔴 " : "🟠 ") + "Teplota CPU " + Math.round(st.temp) + " °C trvá déle než chvilku.");
      if (st.temp >= 93 && st.heat) {
        st.heat = false; st.solved = true;
        $("[data-sj-hint]").textContent = "Ventilátory přidaly a zátěž opadla – teplota zase klesá.";
      }
    } else if (st.hot > 0) {
      if (st.hot >= 3) toast("✅ Vyřešeno: teplota CPU je zpět v normálu.");
      st.hot = 0;
      if (st.solved) {
        st.solved = false;
        $("[data-sj-heat]").disabled = false;
        $("[data-sj-hint]").textContent = "Hotovo. Můžete to zkusit znovu.";
      }
    }
    st.level = level;
  }

  var toastTimer;
  function toast(text) {
    var t = $("[data-sj-toast]");
    $("[data-sj-toast-text]").textContent = text;
    t.hidden = false;
    t.classList.remove("show"); void t.offsetWidth; t.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { t.hidden = true; }, 6000);
  }

  function render() {
    var now = new Date();
    $("[data-sj-time]").textContent = "Aktualizováno " + now.toLocaleTimeString("cs-CZ", { hour: "2-digit", minute: "2-digit", second: "2-digit" });
    var t = Math.round(st.temp);
    $("[data-sj-temp]").textContent = t + " °C";
    var bar = $("[data-sj-temp-bar]");
    bar.style.width = clamp((st.temp - 30) / 70 * 100, 0, 100) + "%";
    bar.className = st.level === "red" ? "red" : st.level === "orange" ? "orange" : "";
    $("[data-sj-cpu]").textContent = Math.round(st.cpu) + " %";
    $("[data-sj-ram]").textContent = (16 * st.ram / 100).toFixed(1).replace(".", ",") + " / 16 GB";
    $("[data-sj-lte]").textContent = LTE[st.lte];
    Array.prototype.forEach.call($("[data-sj-bars]").children, function (b, i) { b.className = i < st.lte ? "on" : ""; });
    $("[data-sj-down]").textContent = Math.round(st.down) + " Mb/s";
    $("[data-sj-ping]").textContent = st.ping + " ms";
    $("[data-sj-ads]").textContent = st.ads.toLocaleString("cs-CZ") + "×";
    $("[data-sj-up]").textContent = Math.floor(st.upHours / 24) + " dní " + (st.upHours % 24) + " h";

    var min = 30, max = 100;
    $("[data-sj-spark]").setAttribute("points", spark.map(function (v, i) {
      return (i / (spark.length - 1) * 240).toFixed(1) + "," + (48 - (v - min) / (max - min) * 48).toFixed(1);
    }).join(" "));

    var status = $("[data-sj-status]"), alerts = $("[data-sj-alerts]"), dot = $("[data-sj-dot]");
    status.className = "sj-tile sj-status " + (st.level || "ok");
    dot.className = "sj-dot " + (st.level || "ok");
    alerts.innerHTML = "";
    if (st.level === "red") {
      $("[data-sj-state]").textContent = "Pozor, problém";
      addAlert(alerts, "Teplota CPU " + t + " °C – kritická");
    } else if (st.level === "orange") {
      $("[data-sj-state]").textContent = "Něco se děje";
      addAlert(alerts, "Teplota CPU " + t + " °C – zvýšená");
    } else {
      $("[data-sj-state]").textContent = "Vše v pořádku";
    }
    if (st.cpu > 80) addAlert(alerts, "Vytížení CPU " + Math.round(st.cpu) + " %");
  }

  function addAlert(ul, text) {
    var li = document.createElement("li");
    li.textContent = text;
    ul.appendChild(li);
  }

  $("[data-sj-heat]").addEventListener("click", function () {
    st.heat = true;
    this.disabled = true;
    $("[data-sj-hint]").textContent = "Teplota stoupá… upozornění přijde, až problém chvíli trvá.";
  });

  render();
  setInterval(tick, reduce ? 4000 : 2000);
  setInterval(function () { st.upHours++; }, 60000);
})();
