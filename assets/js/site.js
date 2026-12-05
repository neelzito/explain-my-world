// Explain my World: small progressive enhancements. The site works without JS.
(() => {
  // Footer year
  document.querySelectorAll("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));

  // Remember the reader's language choice (used by the root language gateway)
  const lang = document.documentElement.lang;
  try { localStorage.setItem("eml-lang", lang); } catch (_) {}
  document.querySelectorAll(".lang-switch").forEach((a) =>
    a.addEventListener("click", () => {
      try { localStorage.setItem("eml-lang", a.dataset.lang); } catch (_) {}
    })
  );

  // Mobile navigation
  const nav = document.querySelector(".site-nav");
  const toggle = nav && nav.querySelector(".nav-toggle");
  if (toggle) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
    });
  }

  // Zoom-out dialog: the "always give context" module
  const dialog = document.getElementById("zoom");
  if (dialog && typeof dialog.showModal === "function") {
    document.querySelectorAll("[data-open-zoom]").forEach((btn) =>
      btn.addEventListener("click", () => {
        const level = btn.getAttribute("data-open-zoom");
        if (level) select(level);
        dialog.showModal();
      })
    );
    dialog.querySelector(".zoom-close").addEventListener("click", () => dialog.close());
    dialog.addEventListener("click", (e) => { if (e.target === dialog) dialog.close(); });

    const tabs = [...dialog.querySelectorAll('[role="tab"]')];
    const marker = dialog.querySelector(".zoom-scale .bar i");
    const scaleFrom = dialog.querySelector(".zoom-scale .from");
    const scaleTo = dialog.querySelector(".zoom-scale .to");

    function select(id) {
      tabs.forEach((t) => {
        const on = t.dataset.level === id;
        t.setAttribute("aria-selected", String(on));
        t.tabIndex = on ? 0 : -1;
        const panel = document.getElementById(t.getAttribute("aria-controls"));
        panel.hidden = !on;
        if (on) {
          marker.style.left = (parseFloat(panel.dataset.here) * 100) + "%";
          scaleFrom.textContent = panel.dataset.from;
          scaleTo.textContent = panel.dataset.to;
        }
      });
    }
    tabs.forEach((t, i) => {
      t.addEventListener("click", () => select(t.dataset.level));
      t.addEventListener("keydown", (e) => {
        if (e.key !== "ArrowRight" && e.key !== "ArrowLeft") return;
        const next = tabs[(i + (e.key === "ArrowRight" ? 1 : tabs.length - 1)) % tabs.length];
        select(next.dataset.level);
        next.focus();
      });
    });
    if (tabs[0]) select(tabs[0].dataset.level);
  }
})();
