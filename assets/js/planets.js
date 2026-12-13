(() => {
  const lab = document.querySelector(".planet-lab");
  const de = document.documentElement.lang === "de";
  const t = (en, german) => de ? german : en;
  const [first, second] = lab.querySelectorAll("select");
  const quiz = lab.querySelector(".planet-quiz");
  const answer = quiz.querySelector(".planet-answer");
  const choices = quiz.querySelector(".planet-options");
  const count = quiz.querySelector(".planet-count");
  const discs = [...lab.querySelectorAll(".planet-stage > div")];
  const planets = [...first.options].map(option => ({
    id: option.value, name: option.textContent, km: Number(option.dataset.km)
  }));
  const number = n => n.toLocaleString(de ? "de" : "en", {maximumFractionDigits: 2});
  const image = planet => "/assets/planets/" + planet.id + ".png";
  const pair = new URLSearchParams(location.search).get("pair")?.split(",");
  if (pair?.length === 2 && pair[0] !== pair[1] && pair.every(id => planets.some(p => p.id === id))) {
    [first.value, second.value] = pair;
  }

  function render() {
    const selected = [first, second].map((select, i) => {
      const other = i ? first : second;
      for (const option of select.options) option.disabled = option.value === other.value;
      return planets[select.selectedIndex];
    });
    const [small, big] = [...selected].sort((a, b) => a.km - b.km);
    const ratio = big.km / small.km;
    const nearest = Math.round(ratio);
    discs.forEach((disc, i) => {
      disc.querySelector("img").src = image(selected[i]);
      disc.style.setProperty("--size", selected[i].km / big.km);
      disc.dataset.name = selected[i].name;
      disc.querySelector(".count-row")?.remove();
    });
    const query = "?pair=" + selected.map(p => p.id).join(",");
    history.replaceState(null, "", location.pathname + query);
    const language = document.querySelector(".lang-switch");
    language.href = language.pathname + query;
    lab.querySelector(".planet-caption").textContent = t(
      "Diameters to scale. Rings and distances are not shown.",
      "Durchmesser im selben Maßstab. Ringe und Abstände sind ausgeblendet.");
    quiz.querySelector("h2").textContent = t(
      "How many times does the diameter of " + small.name + " fit across " + big.name + "?",
      "Wie oft passt der Durchmesser von " + small.name + " in den von " + big.name + "?");
    answer.textContent = "";
    choices.replaceChildren();
    count.textContent = t("Show me the row", "Zeig mir die Reihe");
    count.setAttribute("aria-pressed", "false");
    let row;
    function reveal(guess) {
      if (!row) {
        row = document.createElement("div");
        row.className = "count-row";
        for (let i = 0; i < Math.ceil(ratio); i++) {
          const tile = document.createElement("img");
          tile.alt = "";
          tile.src = image(small);
          tile.style.width = (100 / ratio) + "%";
          row.append(tile);
        }
        discs[selected.indexOf(big)].append(row);
      }
      row.hidden = false;
      count.setAttribute("aria-pressed", "true");
      count.textContent = t("Hide the row", "Reihe ausblenden");
      const feedback = guess === nearest ? t("You got it! ", "Richtig! ") : "";
      const result = t("The diameter of " + big.name + " is about " + number(ratio) + " times that of " + small.name + ".",
        "Der Durchmesser von " + big.name + " ist etwa " + number(ratio) + "-mal so groß wie der von " + small.name + ".");
      answer.textContent = feedback + result + " " + selected.map(p => p.name + " · " + number(p.km) + " km").join("  /  ");
      for (const button of choices.children) {
        button.setAttribute("aria-pressed", String(Number(button.value) === guess));
        button.classList.toggle("correct", Number(button.value) === nearest);
      }
    }
    const candidates = nearest < 3 ? [1, 2, 3] : [Math.round(nearest / 2), nearest, Math.round(nearest * 1.65)];
    for (const n of candidates) {
      const button = document.createElement("button");
      button.type = "button";
      button.value = n;
      button.textContent = "≈ " + n + "×";
      button.setAttribute("aria-pressed", "false");
      button.addEventListener("click", () => reveal(n));
      choices.append(button);
    }
    count.onclick = () => {
      if (!row) return reveal(null);
      row.hidden = !row.hidden;
      count.setAttribute("aria-pressed", String(!row.hidden));
      count.textContent = row.hidden ? t("Show me the row", "Zeig mir die Reihe") : t("Hide the row", "Reihe ausblenden");
    };
  }
  for (const select of [first, second]) select.addEventListener("change", render);
  lab.querySelector(".planet-next").addEventListener("click", () => {
    const pairs = planets.flatMap((p, i) => planets.slice(i + 1).map(q => [p.id, q.id]))
      .filter(ids => !(ids.includes(first.value) && ids.includes(second.value)));
    [first.value, second.value] = pairs[Math.floor(Math.random() * pairs.length)];
    render();
  });
  render();
  lab.querySelector(".planet-controls").hidden = false;
  quiz.hidden = false;
})();
