// kssp-apps site: theme toggle, mobile menu, header border, reveal on scroll, app filter, contact form.
(function () {
  var root = document.documentElement;

  // Theme: follows the device until the visitor picks one; the pick is kept on this device only.
  var toggle = document.getElementById("theme");
  function current() {
    return root.dataset.theme || (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
  }
  function label() {
    if (toggle) toggle.setAttribute("aria-label", current() === "dark" ? "Switch to light mode" : "Switch to dark mode");
  }
  if (toggle) {
    label();
    toggle.addEventListener("click", function () {
      var next = current() === "dark" ? "light" : "dark";
      root.dataset.theme = next;
      try { localStorage.setItem("theme", next); } catch (e) {}
      label();
    });
  }

  // Mobile menu
  var menu = document.getElementById("menu"), nav = document.getElementById("nav");
  if (menu && nav) {
    menu.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menu.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.addEventListener("click", function (e) {
      if (e.target.tagName === "A") { nav.classList.remove("open"); menu.setAttribute("aria-expanded", "false"); }
    });
  }

  // Header gets a hairline once the page scrolls
  var top = document.querySelector(".top");
  function onScroll() { if (top) top.classList.toggle("scrolled", scrollY > 8); }
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // Reveal sections as they scroll into view
  var items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    items.forEach(function (el) { io.observe(el); });
  } else items.forEach(function (el) { el.classList.add("in"); });

  // Count-up for the hero numbers
  document.querySelectorAll("[data-count]").forEach(function (el) {
    var end = Number(el.dataset.count), start = performance.now();
    if (matchMedia("(prefers-reduced-motion: reduce)").matches || !end) { el.textContent = end; return; }
    (function step(now) {
      var t = Math.min(1, (now - start) / 900);
      el.textContent = Math.round(end * (1 - Math.pow(1 - t, 3)));
      if (t < 1) requestAnimationFrame(step);
    })(start);
  });

  // App filter by platform
  var chips = document.querySelectorAll(".chip[data-filter]");
  chips.forEach(function (chip) {
    chip.addEventListener("click", function () {
      var f = chip.dataset.filter;
      chips.forEach(function (c) { c.setAttribute("aria-pressed", c === chip ? "true" : "false"); });
      document.querySelectorAll(".app").forEach(function (app) {
        app.hidden = f !== "all" && (" " + app.dataset.platforms + " ").indexOf(" " + f + " ") < 0;
      });
      var shown = document.querySelectorAll(".app:not([hidden])").length;
      var status = document.getElementById("filter-status");
      if (status) status.textContent = shown + (shown === 1 ? " app" : " apps") + " shown";
    });
  });

  // Contact: builds an email in the visitor's own mail app. Nothing is sent from this site.
  var form = document.getElementById("mail-form");
  if (form) {
    var topicFromUrl = new URLSearchParams(location.search).get("app");
    if (topicFromUrl && form.app) {
      for (var i = 0; i < form.app.options.length; i++) if (form.app.options[i].value === topicFromUrl) form.app.selectedIndex = i;
    }
    form.addEventListener("input", function () { document.getElementById("mail-err").textContent = ""; });
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var msg = form.message.value.trim();
      if (msg.length < 5) { document.getElementById("mail-err").textContent = "Write a short message first."; form.message.focus(); return; }
      var subject = "[" + form.app.value + "] " + form.topic.value;
      location.href = "mailto:kssp.apps@gmail.com?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(msg);
    });
  }

  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();
})();
