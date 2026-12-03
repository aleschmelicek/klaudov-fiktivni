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
})();
