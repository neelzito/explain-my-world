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

  // Chart view toggles (e.g. "7 million years" / "last million years")
  document.querySelectorAll("[data-chart-tabs]").forEach((group) => {
    const fig = group.closest("figure");
    const buttons = [...group.querySelectorAll("button")];
    buttons.forEach((b) =>
      b.addEventListener("click", () => {
        buttons.forEach((x) => x.setAttribute("aria-pressed", String(x === b)));
        fig.querySelectorAll("[data-chart-view]").forEach((v) => (v.hidden = v.dataset.chartView !== b.dataset.view));
      })
    );
  });

  // Scroll-aware context bar: sections with data-ctx-* update the chips
  const ctxSections = [...document.querySelectorAll("[data-ctx-when]")];
  if (ctxSections.length && "IntersectionObserver" in window) {
    const chips = {
      where: document.querySelector('[data-ctx="where"]'),
      when: document.querySelector('[data-ctx="when"]'),
      era: document.querySelector('[data-ctx="era"]'),
    };
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (!e.isIntersecting) return;
          const s = e.target.dataset;
          if (chips.where && s.ctxWhere) chips.where.textContent = "📍 " + s.ctxWhere;
          if (chips.when && s.ctxWhen) chips.when.textContent = "🗓 " + s.ctxWhen;
          if (chips.era && s.ctxEra) chips.era.textContent = s.ctxEra;
        });
      },
      { rootMargin: "-45% 0px -50% 0px" }
    );
    ctxSections.forEach((s) => io.observe(s));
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

// Keep the navigation and full-size screenshot links usable without scripts.
const menu = document.querySelector(".site-nav");
if (menu) {
  menu.classList.add("enhanced");
  const button = menu.querySelector("button");
  document.addEventListener("keydown", event => {
    if (event.key === "Escape" && menu.classList.contains("open")) {
      button.click();
      button.focus();
    }
  });
  document.addEventListener("click", event => {
    if (menu.classList.contains("open") && !menu.contains(event.target)) button.click();
  });
}

const viewer = document.querySelector(".viewer");
if (viewer && viewer.showModal) {
  const links = [...document.querySelectorAll(".shots a")];
  const image = viewer.querySelector("img");
  let current = 0;
  function show(index) {
    current = (index + links.length) % links.length;
    const link = links[current];
    image.src = link.href;
    image.alt = link.querySelector("img").alt;
    viewer.querySelector("span").textContent = (current + 1) + " / " + links.length + " · " + image.alt;
  }
  links.forEach((link, index) => link.addEventListener("click", event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    event.preventDefault();
    show(index);
    viewer.showModal();
  }));
  viewer.querySelector("[data-close]").onclick = () => viewer.close();
  viewer.querySelectorAll("[data-step]").forEach(button => {
    button.onclick = () => show(current + Number(button.dataset.step));
  });
  viewer.addEventListener("keydown", event => {
    if (event.key === "ArrowRight") show(current + 1);
    if (event.key === "ArrowLeft") show(current - 1);
  });
}

// Inline journey trailer reels: custom play overlay + pause siblings on playback.
const reelVideos = [...document.querySelectorAll(".reel-frame video")];
reelVideos.forEach(video => {
  const frame = video.closest(".reel-frame");
  const playBtn = frame && frame.querySelector("[data-reel-play]");
  if (playBtn) {
    playBtn.addEventListener("click", () => {
      video.play().catch(() => {});
    });
  }
  video.addEventListener("play", () => {
    frame && frame.classList.add("playing");
    reelVideos.forEach(other => {
      if (other !== video && !other.paused) other.pause();
    });
  });
  video.addEventListener("pause", () => frame && frame.classList.remove("playing"));
  video.addEventListener("ended", () => frame && frame.classList.remove("playing"));
});

// Modal trailer viewer on Polar Explorers fact-file cards.
const reelDialog = document.querySelector(".reel-viewer");
if (reelDialog && reelDialog.showModal) {
  const dlgVideo = reelDialog.querySelector("video");
  const dlgTitle = reelDialog.querySelector(".reel-viewer-title");
  document.querySelectorAll("[data-reel-src]").forEach(trigger => {
    trigger.addEventListener("click", event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
      event.preventDefault();
      const src = trigger.getAttribute("data-reel-src");
      const poster = trigger.getAttribute("data-reel-poster") || "";
      const title = trigger.getAttribute("data-reel-title") || "";
      if (dlgVideo.getAttribute("src") !== src) {
        dlgVideo.setAttribute("src", src);
      }
      if (poster) dlgVideo.setAttribute("poster", poster);
      if (dlgTitle) dlgTitle.textContent = title;
      reelDialog.showModal();
      dlgVideo.currentTime = 0;
      dlgVideo.play().catch(() => {});
    });
  });
  const closeBtn = reelDialog.querySelector("[data-close]");
  if (closeBtn) closeBtn.addEventListener("click", () => reelDialog.close());
  reelDialog.addEventListener("click", event => {
    if (event.target === reelDialog) reelDialog.close();
  });
  reelDialog.addEventListener("close", () => {
    dlgVideo.pause();
  });
}
