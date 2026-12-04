/* Klaudov – drobné funkce webu (menu, tmavý režim, kalendář) */
(function () {
  "use strict";
  var root = document.documentElement;

  /* ---- Tmavý / světlý režim ---- */
  var themeBtn = document.querySelector(".theme-toggle");
  function setTheme(theme) {
    root.setAttribute("data-theme", theme);
    if (themeBtn) {
      themeBtn.setAttribute("aria-label", theme === "dark" ? "Přepnout na světlý režim" : "Přepnout na tmavý režim");
    }
  }
  setTheme(root.getAttribute("data-theme") || "light");
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      setTheme(next);
      try { localStorage.setItem("klaudov-theme", next); } catch (e) { /* prohlížeč nedovolí uložit – nevadí */ }
    });
  }

  /* ---- Menu na mobilu ---- */
  var navBtn = document.querySelector(".nav-toggle");
  var nav = document.getElementById("menu");
  if (navBtn && nav) {
    navBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("is-open");
      navBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  /* ---- Kalendář: proběhlé akce označit, nejbližší ukázat na úvodu ---- */
  var today = new Date();
  today.setHours(0, 0, 0, 0);
  var events = document.querySelectorAll(".event[data-date]");
  var firstUpcoming = null;
  events.forEach(function (ev) {
    var d = new Date(ev.getAttribute("data-date") + "T00:00:00");
    if (d < today) {
      ev.classList.add("is-past");
      var h = ev.querySelector("h3");
      if (h && !h.querySelector(".badge")) {
        var b = document.createElement("span");
        b.className = "badge";
        b.textContent = "Proběhlo";
        h.appendChild(b);
      }
    } else if (!firstUpcoming) {
      firstUpcoming = ev;
    }
  });

  /* Na úvodní stránce se ukáže jen nejbližší akce */
  var nextBox = document.querySelector("[data-next-event]");
  if (nextBox && events.length) {
    events.forEach(function (ev) { ev.hidden = ev !== (firstUpcoming || events[events.length - 1]); });
  }

  /* ---- Plánek: klik na číslo ukáže kartu místa ---- */
  var card = document.querySelector(".place-card");
  var pins = document.querySelectorAll(".pin");
  if (card && pins.length) {
    var cardImg = card.querySelector("img");
    var cardTitle = card.querySelector("h2");
    var cardText = card.querySelector("p");

    var selectPlace = function (id, scroll) {
      var src = document.getElementById("misto-" + id);
      if (!src) return;
      var srcImg = src.querySelector("img");
      cardImg.src = srcImg.currentSrc || srcImg.src;
      cardImg.alt = "";
      cardTitle.textContent = src.querySelector("h3").textContent.replace(/^\d+/, "").trim();
      cardText.textContent = src.querySelector("p").textContent;
      card.hidden = false;
      pins.forEach(function (p) { p.classList.toggle("is-active", p.getAttribute("data-place") === id); });
      /* Na mobilu je karta pod plánkem – posunout k ní */
      if (scroll && window.innerWidth < 960) {
        card.scrollIntoView({ behavior: "smooth", block: "nearest" });
      }
    };

    pins.forEach(function (p) {
      p.addEventListener("click", function (e) {
        e.preventDefault();
        selectPlace(p.getAttribute("data-place"), true);
      });
    });
    selectPlace(pins[0].getAttribute("data-place"), false);
  }

  /* ---- Kontaktní formulář: jen ukázka, nic neodesílá ---- */
  var form = document.getElementById("kontakt-form");
  var thanks = document.getElementById("kontakt-dekujeme");
  if (form && thanks) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var name = form.elements.jmeno.value.trim().split(/\s+/)[0];
      thanks.querySelector("[data-name]").textContent = name ? ", " + name : "";
      form.hidden = true;
      thanks.hidden = false;
      thanks.focus();
    });
    thanks.querySelector("[data-again]").addEventListener("click", function () {
      form.reset();
      thanks.hidden = true;
      form.hidden = false;
      form.elements.jmeno.focus();
    });
  }

  /* ---- Galerie: prohlížení přes celou obrazovku ----
     Mobil: přejetí prstem = další/předchozí, dva prsty nebo dvojité
     ťuknutí = přiblížení, stažení dolů = zavření, ťuknutí = skrýt lišty.
     Počítač: šipky, klávesnice, Esc, dvojklik = přiblížení. */
  var links = Array.prototype.slice.call(document.querySelectorAll(".gallery a"));
  if (!links.length) return;

  var ICON = {
    close: '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    prev: '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>',
    next: '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>'
  };
  var touchDevice = window.matchMedia && matchMedia("(pointer: coarse)").matches;

  var lb = document.createElement("div");
  lb.className = "lightbox";
  lb.hidden = true;
  lb.setAttribute("role", "dialog");
  lb.setAttribute("aria-modal", "true");
  lb.setAttribute("aria-label", "Prohlížení fotografií");
  lb.innerHTML =
    '<div class="lb-stage"><img class="lb-img" alt="" draggable="false"></div>' +
    '<div class="lb-top lb-ui"><span class="lb-count" aria-live="polite"></span>' +
    '<button class="lb-btn lb-close" type="button" aria-label="Zavřít">' + ICON.close + '</button></div>' +
    '<button class="lb-btn lb-prev lb-ui" type="button" aria-label="Předchozí fotka">' + ICON.prev + '</button>' +
    '<button class="lb-btn lb-next lb-ui" type="button" aria-label="Další fotka">' + ICON.next + '</button>' +
    '<p class="lb-caption lb-ui"><span class="lb-text"></span>' +
    (touchDevice ? '<span class="lb-hint">Přejeďte prstem · dvěma prsty přiblížíte · stažením dolů zavřete</span>' : '') +
    '</p>';
  document.body.appendChild(lb);

  var stage = lb.querySelector(".lb-stage");
  var img = lb.querySelector(".lb-img");
  var capText = lb.querySelector(".lb-text");
  var hint = lb.querySelector(".lb-hint");
  var countEl = lb.querySelector(".lb-count");
  var closeBtn = lb.querySelector(".lb-close");
  var current = 0, scale = 1, tx = 0, ty = 0, sliding = false, lastFocus = null, hintShown = 0;

  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }

  function apply(animate) {
    img.style.transition = animate ? "transform .25s ease" : "none";
    img.style.transform = "translate(" + tx + "px," + ty + "px) scale(" + scale + ")";
  }
  function resetZoom(animate) { scale = 1; tx = 0; ty = 0; apply(animate); }

  /* Přiblíženou fotku nepustit mimo obrazovku */
  function clampPan(animate) {
    var W = stage.clientWidth, H = stage.clientHeight;
    tx = clamp(tx, W - W * scale, 0);
    ty = clamp(ty, H - H * scale, 0);
    apply(animate);
  }

  function setPhoto(i) {
    current = (i + links.length) % links.length;
    var a = links[current];
    img.src = a.getAttribute("href");
    img.alt = a.querySelector("img").alt;
    capText.textContent = a.getAttribute("data-caption") || "";
    countEl.textContent = (current + 1) + " / " + links.length;
    [current - 1, current + 1].forEach(function (j) {
      new Image().src = links[(j + links.length) % links.length].getAttribute("href");
    });
  }

  /* Plynulý přechod na další / předchozí fotku */
  function go(dir) {
    if (sliding) return;
    sliding = true;
    var W = stage.clientWidth;
    scale = 1; ty = 0; tx = -dir * W; apply(true);
    setTimeout(function () {
      setPhoto(current + dir);
      tx = dir * W; apply(false);
      void img.offsetWidth;
      tx = 0; apply(true);
      setTimeout(function () { sliding = false; }, 260);
    }, 200);
    if (hint && ++hintShown > 1) hint.remove();
  }

  function setUI(show) { lb.classList.toggle("ui-hidden", !show); }

  function open(i) {
    lastFocus = document.activeElement;
    setPhoto(i);
    resetZoom(false);
    setUI(true);
    lb.style.background = "";
    lb.hidden = false;
    document.body.classList.add("lb-lock");
    try { history.pushState({ klaudovFoto: true }, ""); } catch (e) {}
    /* Na mobilu opravdu přes celou obrazovku (bez lišty prohlížeče) */
    if (touchDevice && lb.requestFullscreen) {
      lb.requestFullscreen({ navigationUI: "hide" }).catch(function () {});
    }
    closeBtn.focus({ preventScroll: true });
  }

  function close(fromHistory) {
    if (lb.hidden) return;
    lb.hidden = true;
    document.body.classList.remove("lb-lock");
    img.removeAttribute("src");
    if (document.fullscreenElement && document.exitFullscreen) {
      document.exitFullscreen().catch(function () {});
    }
    if (!fromHistory && history.state && history.state.klaudovFoto) history.back();
    if (lastFocus) lastFocus.focus({ preventScroll: true });
  }

  /* Tlačítko / gesto Zpět na telefonu zavře fotku, ne celou stránku */
  window.addEventListener("popstate", function () { close(true); });
  /* Po otočení telefonu nebo změně celé obrazovky vrátit fotku do základu */
  window.addEventListener("resize", function () { if (!lb.hidden) resetZoom(false); });

  links.forEach(function (a, i) {
    a.addEventListener("click", function (e) { e.preventDefault(); open(i); });
  });
  closeBtn.addEventListener("click", function () { close(false); });
  lb.querySelector(".lb-prev").addEventListener("click", function () { go(-1); });
  lb.querySelector(".lb-next").addEventListener("click", function () { go(1); });

  document.addEventListener("keydown", function (e) {
    if (lb.hidden) return;
    if (e.key === "Escape") close(false);
    else if (e.key === "ArrowLeft") go(-1);
    else if (e.key === "ArrowRight") go(1);
    else if (e.key === "Tab") {
      var f = Array.prototype.filter.call(lb.querySelectorAll("button"), function (b) { return b.offsetParent !== null; });
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  /* ---- Gesta (prst i myš) ---- */
  var pts = {}, nPts = 0, start = null, pinch = null, mode = null, lastTap = 0, tapTimer = null;

  function pointList() { return Object.keys(pts).map(function (k) { return pts[k]; }); }
  function local(x, y) { var r = stage.getBoundingClientRect(); return { x: x - r.left, y: y - r.top }; }
  function beginSingle(p) { start = { x: p.x, y: p.y, tx: tx, ty: ty, t: Date.now() }; mode = null; }

  stage.addEventListener("pointerdown", function (e) {
    if (sliding) return;
    try { stage.setPointerCapture(e.pointerId); } catch (err) {}
    pts[e.pointerId] = local(e.clientX, e.clientY);
    nPts = Object.keys(pts).length;
    if (nPts === 1) {
      beginSingle(pts[e.pointerId]);
    } else if (nPts === 2) {
      var l = pointList(), a = l[0], b = l[1];
      pinch = {
        d: Math.hypot(a.x - b.x, a.y - b.y) || 1,
        mx: (a.x + b.x) / 2, my: (a.y + b.y) / 2,
        s: scale, tx: tx, ty: ty
      };
      mode = "pinch";
    }
  });

  stage.addEventListener("pointermove", function (e) {
    if (!(e.pointerId in pts)) return;
    pts[e.pointerId] = local(e.clientX, e.clientY);

    if (mode === "pinch" && nPts >= 2) {
      var l = pointList(), a = l[0], b = l[1];
      var d = Math.hypot(a.x - b.x, a.y - b.y);
      var mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2;
      var s = clamp(pinch.s * d / pinch.d, 0.8, 5);
      /* bod pod prsty zůstává pod prsty */
      var lx = (pinch.mx - pinch.tx) / pinch.s, ly = (pinch.my - pinch.ty) / pinch.s;
      scale = s; tx = mx - lx * s; ty = my - ly * s;
      apply(false);
      return;
    }
    if (nPts !== 1 || !start) return;
    var p = pts[e.pointerId], dx = p.x - start.x, dy = p.y - start.y;

    if (scale > 1.01) {                       /* posun přiblížené fotky */
      mode = "pan"; tx = start.tx + dx; ty = start.ty + dy; apply(false);
      return;
    }
    if (!mode && (Math.abs(dx) > 8 || Math.abs(dy) > 8)) {
      mode = Math.abs(dx) > Math.abs(dy) ? "swipe" : (dy > 0 ? "down" : "none");
    }
    if (mode === "swipe") { tx = dx; apply(false); }
    else if (mode === "down") {
      ty = Math.max(0, dy); apply(false);
      lb.style.background = "rgba(0,0,0," + clamp(1 - ty / 500, 0.3, 1) + ")";
    }
  });

  function endPointer(e) {
    if (!(e.pointerId in pts)) return;
    var p = pts[e.pointerId];
    delete pts[e.pointerId];
    nPts = Object.keys(pts).length;

    if (mode === "pinch") {
      if (nPts === 1) { beginSingle(pointList()[0]); mode = "after-pinch"; }
      if (nPts === 0) { if (scale < 1.01) resetZoom(true); else clampPan(true); mode = null; }
      return;
    }
    if (nPts > 0 || !start) return;
    var dx = p.x - start.x, dy = p.y - start.y;

    if (mode === "swipe") {
      if (dx < -60) go(1);
      else if (dx > 60) go(-1);
      else { tx = 0; apply(true); }
    } else if (mode === "down") {
      if (dy > 110) close(false);
      else { ty = 0; apply(true); lb.style.background = ""; }
    } else if (mode === "pan" || mode === "after-pinch") {
      if (scale < 1.01) resetZoom(true); else clampPan(true);
    } else if (!mode && e.type === "pointerup") {
      handleTap(p);
    }
    start = null; mode = null;
  }
  stage.addEventListener("pointerup", endPointer);
  stage.addEventListener("pointercancel", endPointer);

  /* Ťuknutí = schovat/ukázat lišty, dvojité ťuknutí = přiblížit/oddálit */
  function handleTap(p) {
    var now = Date.now();
    if (now - lastTap < 300) {
      clearTimeout(tapTimer); lastTap = 0;
      if (scale > 1.01) { resetZoom(true); }
      else { scale = 2.5; tx = p.x - p.x * scale; ty = p.y - p.y * scale; clampPan(true); }
    } else {
      lastTap = now;
      tapTimer = setTimeout(function () { setUI(lb.classList.contains("ui-hidden")); }, 300);
    }
  }

  /* Kolečko myši na počítači přibližuje */
  stage.addEventListener("wheel", function (e) {
    e.preventDefault();
    var p = local(e.clientX, e.clientY);
    var s = clamp(scale * (e.deltaY < 0 ? 1.15 : 1 / 1.15), 1, 5);
    var lx = (p.x - tx) / scale, ly = (p.y - ty) / scale;
    scale = s; tx = p.x - lx * s; ty = p.y - ly * s;
    if (scale <= 1.01) resetZoom(false); else clampPan(false);
  }, { passive: false });
})();
