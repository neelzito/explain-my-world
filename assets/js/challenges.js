// Pick a challenge by local calendar day. The four main cards also work without JS.
(() => {
  const panel = document.querySelector(".daily");
  const cards = [...document.querySelectorAll(".tool-card")];
  const de = document.documentElement.lang === "de";
  const dog = "https://dogsizecomparison.com/" + (de ? "de/" : "");
  const activities = cards.map(card => ({
    title: card.querySelector("h2").textContent,
    site: card.querySelector(".kicker").textContent,
    url: card.href
  }));
  function extra(card, url, en, german) {
    activities.push({site: activities[card].site, title: de ? german : en, url});
  }
  extra(0, "https://animalsize.com/?guess=1&a=giraffe,african-bush-elephant",
    "Which weighs more, a giraffe or an elephant?", "Wer wiegt mehr, Giraffe oder Elefant?");
  extra(1, dog + "?guess=1#b=beagle:m,labrador-retriever:m",
    "How tall is a Labrador next to a Beagle?", "Wie groß ist ein Labrador neben einem Beagle?");
  extra(2, "https://animalsize.com/speed/?guess=1&a=ostrich,african-lion",
    "Can an ostrich outrun a lion?", "Ist ein Strauß schneller als ein Löwe?");
  extra(0, "https://animalsize.com/?guess=1&a=blue-whale&ref=sedan",
    "How many cars long is a blue whale?", "Wie viele Autos ist ein Blauwal lang?");
  const now = new Date();
  const day = Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()) / 86400000;
  const today = day % activities.length;
  let index = today;
  function show() {
    const activity = activities[index];
    panel.querySelector("small").textContent = (index === today
      ? (de ? "Aufgabe des Tages" : "Today’s challenge")
      : (de ? "Neue Aufgabe" : "Surprise challenge")) + " · " + activity.site;
    panel.querySelector("a").textContent = activity.title + " ↗";
    panel.querySelector("a").href = activity.url;
  }
  panel.querySelector("button").addEventListener("click", () => {
    index = (index + 1 + Math.floor(Math.random() * (activities.length - 1))) % activities.length;
    show();
  });
  show();
  panel.hidden = false;
})();
