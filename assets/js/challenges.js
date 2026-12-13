// Pick a challenge by local calendar day. The main cards also work without JS.
(() => {
  const panel = document.querySelector(".daily");
  const cards = [...document.querySelectorAll(".tool-card")];
  const de = document.documentElement.lang === "de";
  const activities = cards.map(card => ({
    title: card.querySelector("h2").textContent,
    site: card.querySelector(".kicker").textContent,
    url: card.href
  }));
  const extras = document.getElementById("more-challenges").content;
  for (const link of extras.querySelectorAll("a")) {
    activities.push({site: link.dataset.site, title: link.textContent, url: link.href});
  }
  const now = new Date();
  const day = Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 86400000;
  const today = day % activities.length;
  let index = today;
  function show() {
    const activity = activities[index];
    panel.querySelector("small").textContent = (index === today
      ? (de ? "Aufgabe des Tages" : "Today’s challenge")
      : (de ? "Neue Aufgabe" : "Surprise challenge")) + " · " + activity.site;
    panel.querySelector("a").textContent = activity.title + (new URL(activity.url).origin === location.origin ? " →" : " ↗");
    panel.querySelector("a").href = activity.url;
  }
  panel.querySelector("button").addEventListener("click", () => {
    index = (index + 1 + Math.floor(Math.random() * (activities.length - 1))) % activities.length;
    show();
  });
  show();
  panel.hidden = false;
})();
