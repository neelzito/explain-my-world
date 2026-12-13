// Zoom out through time: turns the stacked views into tabs with zoom buttons and arrow keys.
(() => {
  const lab = document.querySelector(".tl-lab");
  const tabs = [...lab.querySelectorAll('[role="tab"]')];
  const panels = [...lab.querySelectorAll(".tl-level")];
  const zoomIn = lab.querySelector(".tl-in");
  const zoomOut = lab.querySelector(".tl-out");
  let index = Math.max(0, tabs.findIndex(tab => tab.dataset.level === new URLSearchParams(location.search).get("level")));

  function show(next, focus = false) {
    index = Math.max(0, Math.min(tabs.length - 1, next));
    tabs.forEach((tab, i) => {
      tab.setAttribute("aria-selected", String(i === index));
      tab.tabIndex = i === index ? 0 : -1;
    });
    panels.forEach((panel, i) => { panel.hidden = i !== index; });
    zoomOut.disabled = index === 0;
    zoomIn.disabled = index === tabs.length - 1;
    if (focus) tabs[index].focus();
    const query = index ? "?level=" + tabs[index].dataset.level : "";
    history.replaceState(null, "", location.pathname + query + location.hash);
    const language = document.querySelector(".lang-switch");
    language.href = language.pathname + query;
  }

  tabs.forEach((tab, i) => tab.addEventListener("click", () => show(i)));
  lab.querySelector('[role="tablist"]').addEventListener("keydown", event => {
    const moves = {ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1};
    if (event.key in moves) { event.preventDefault(); show(index + moves[event.key], true); }
    if (event.key === "Home") { event.preventDefault(); show(0, true); }
    if (event.key === "End") { event.preventDefault(); show(tabs.length - 1, true); }
  });
  zoomIn.addEventListener("click", () => show(index + 1));
  zoomOut.addEventListener("click", () => show(index - 1));
  // A dot on the track points at a card: highlight it briefly
  lab.addEventListener("click", event => {
    const dot = event.target.closest(".tl-dot");
    if (!dot) return;
    const card = document.querySelector(dot.getAttribute("href"));
    if (!card) return;
    card.classList.add("flash");
    setTimeout(() => card.classList.remove("flash"), 1200);
  });
  lab.querySelector(".tl-tabs").hidden = false;
  lab.querySelector(".tl-zoom").hidden = false;
  show(index);
})();
