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

  /* ---- Galerie: prohlížení přes celou obrazovku ---- */
  var links = Array.prototype.slice.call(document.querySelectorAll(".gallery a"));
  if (!links.length) return;

  var ICON = {
    close: '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>',
    prev: '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg>',
    next: '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 5l7 7-7 7"/></svg>'
  };

  var lb = document.createElement("div");
  lb.className = "lightbox";
  lb.hidden = true;
  lb.setAttribute("role", "dialog");
  lb.setAttribute("aria-modal", "true");
  lb.setAttribute("aria-label", "Prohlížení fotografií");
  lb.innerHTML =
    '<div class="lb-top"><span class="lb-count" aria-live="polite"></span>' +
    '<button class="lb-btn lb-close" type="button" aria-label="Zavřít">' + ICON.close + '</button></div>' +
    '<div class="lb-stage"><img alt="">' +
    '<button class="lb-btn lb-prev" type="button" aria-label="Předchozí fotka">' + ICON.prev + '</button>' +
    '<button class="lb-btn lb-next" type="button" aria-label="Další fotka">' + ICON.next + '</button></div>' +
    '<p class="lb-caption"></p>';
  document.body.appendChild(lb);

  var lbImg = lb.querySelector(".lb-stage img");
  var lbCap = lb.querySelector(".lb-caption");
  var lbCount = lb.querySelector(".lb-count");
  var closeBtn = lb.querySelector(".lb-close");
  var current = 0;
  var lastFocus = null;

  function show(i) {
    current = (i + links.length) % links.length;
    var a = links[current];
    lbImg.src = a.getAttribute("href");
    lbImg.alt = a.querySelector("img").alt;
    lbCap.textContent = a.getAttribute("data-caption") || "";
    lbCount.textContent = (current + 1) + " / " + links.length;
    /* Přednačíst sousední fotky, aby listování bylo plynulé */
    [current - 1, current + 1].forEach(function (j) {
      var n = links[(j + links.length) % links.length];
      new Image().src = n.getAttribute("href");
    });
  }

  function open(i) {
    lastFocus = document.activeElement;
    show(i);
    lb.hidden = false;
    document.body.classList.add("lb-lock");
    requestAnimationFrame(function () { lb.classList.add("is-open"); });
    closeBtn.focus();
  }

  function close() {
    lb.classList.remove("is-open");
    lb.hidden = true;
    document.body.classList.remove("lb-lock");
    lbImg.removeAttribute("src");
    if (lastFocus) lastFocus.focus();
  }

  links.forEach(function (a, i) {
    a.addEventListener("click", function (e) {
      e.preventDefault();
      open(i);
    });
  });

  closeBtn.addEventListener("click", close);
  lb.querySelector(".lb-prev").addEventListener("click", function () { show(current - 1); });
  lb.querySelector(".lb-next").addEventListener("click", function () { show(current + 1); });

  /* Klik vedle fotky zavře prohlížení */
  lb.querySelector(".lb-stage").addEventListener("click", function (e) {
    if (e.target === this) close();
  });

  /* Klávesnice: šipky, Esc, Tab zůstává uvnitř */
  document.addEventListener("keydown", function (e) {
    if (lb.hidden) return;
    if (e.key === "Escape") close();
    else if (e.key === "ArrowLeft") show(current - 1);
    else if (e.key === "ArrowRight") show(current + 1);
    else if (e.key === "Tab") {
      var f = lb.querySelectorAll("button");
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  /* Přejetí prstem na mobilu */
  var startX = 0, startY = 0, dx = 0, tracking = false;
  lb.addEventListener("touchstart", function (e) {
    if (e.touches.length !== 1) { tracking = false; return; }
    tracking = true;
    startX = e.touches[0].clientX;
    startY = e.touches[0].clientY;
    dx = 0;
    lbImg.style.transition = "none";
  }, { passive: true });

  lb.addEventListener("touchmove", function (e) {
    if (!tracking) return;
    dx = e.touches[0].clientX - startX;
    var dy = e.touches[0].clientY - startY;
    if (Math.abs(dx) > Math.abs(dy)) {
      lbImg.style.transform = "translateX(" + dx + "px)";
    }
  }, { passive: true });

  lb.addEventListener("touchend", function () {
    if (!tracking) return;
    tracking = false;
    lbImg.style.transition = "";
    lbImg.style.transform = "";
    if (dx < -50) show(current + 1);
    else if (dx > 50) show(current - 1);
  });
})();
