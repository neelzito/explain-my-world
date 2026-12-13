(() => {
  const lang = document.documentElement.lang;
  const t = (en, de) => lang === "de" ? de : en;
  const data = JSON.parse(document.getElementById("area-data").textContent);
  const codes = Object.keys(data).sort((a,b) => data[a].name.localeCompare(data[b].name, lang));
  const root = document.querySelector(".geo-live");
  const find = selector => root.querySelector(selector);
  const controls = [...root.querySelectorAll("select")];
  const paths = [...root.querySelectorAll(".geo-stage path")];
  const labels = [...root.querySelectorAll(".geo-labels div")];
  const overlay = find(".geo-over");
  const squares = find(".geo-squares");
  const message = find(".geo-message");
  const choices = find(".geo-options");
  const answer = find(".geo-quiz p");
  const language = document.querySelector(".lang-switch");
  const params = new URLSearchParams(location.search);
  const pair = params.get("pair")?.toUpperCase().split(",");
  let overlap = params.get("overlap") === "1";
  let squareMode = params.get("squares") === "1";
  const number = n => n.toLocaleString(lang, {maximumFractionDigits: 2});
  const ratioText = n => n.toLocaleString(lang, {maximumSignificantDigits: 3});
  const square = {area: 1, w: 1, h: 1, d: "M0 0H1V1H0Z"};
  const current = () => controls.map(select => data[select.value]);

  function draw() {
    const places = current();
    const blocks = squareMode;
    squares.setAttribute("aria-pressed", String(blocks));
    overlay.setAttribute("aria-pressed", String(overlap));
    const query = new URLSearchParams({pair: controls.map(s => s.value).join(",")});
    if (overlap) query.set("overlap","1");
    if (squareMode) query.set("squares","1");
    const suffix = "?" + query.toString().replace("%2C", ",");
    history.replaceState(null, "", location.pathname + suffix);
    language.href = language.pathname + suffix;
    message.textContent = "";

    // A linear scale of sqrt(km² / polygon area) gives both paths the same area scale.
    const shapes = places.map(place => blocks ? square : place.shape);
    const scales = shapes.map((shape,i) => Math.sqrt(places[i].km / shape.area));
    const fit = Math.min(...shapes.map((shape,i) =>
      Math.min((overlap ? 770 : 365) / shape.w, 278 / shape.h) / scales[i]));
    const smaller = places[0].km < places[1].km ? 0 : 1;
    const tiny = shapes.some((shape,i) => Math.max(shape.w,shape.h) * scales[i] * fit < 3);
    shapes.forEach((shape,i) => {
      const x = overlap ? 410 : 205 + 410*i;
      paths[i].setAttribute("d", shape.d);
      paths[i].setAttribute("transform", `translate(${x} 155) scale(${fit*scales[i]}) translate(${-shape.w/2} ${-shape.h/2})`);
      paths[i].setAttribute("fill-opacity", overlap && i === smaller ? ".84" : "1");
      const dashed = !blocks && places[i].disputed;
      paths[i].setAttribute("stroke", dashed ? "#fff" : "none");
      paths[i].setAttribute("stroke-dasharray", dashed ? "5 4" : "none");
    });
    // Paint the smaller shape last so a larger shape cannot conceal it.
    paths[smaller].parentNode.append(paths[smaller]);
    find(".geo-stage").classList.toggle("overlap", overlap);
    const description = places.map(p => p.name + " · " + number(p.km) + " km²").join(" / ");
    find("title").textContent = description;
    const note = blocks ? t("Squares at the same area scale.", "Quadrate im selben Flächenmaßstab.")
      : t("Simplified outlines at the same area scale.", "Vereinfachte Umrisse im selben Flächenmaßstab.");
    find(".geo-caption").textContent = note + (tiny ? t(" The smaller place may be too small to see.", " Die kleinere Fläche ist eventuell kaum sichtbar.") : "");
  }

  function quiz() {
    const [small, big] = current().sort((a,b) => a.km-b.km);
    const ratio = big.km / small.km;
    const target = Number(ratio.toPrecision(3));
    const options = target < 2 ? [target, 2.5, 5] : [target/2, target, target*2];
    choices.replaceChildren();
    answer.textContent = "";
    // Rotate the correct position, keeping it stable for a shared pair.
    const offset = (big.km + small.km) % options.length;
    for (const n of [...options.slice(offset), ...options.slice(0,offset)]) {
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = "≈ " + ratioText(n) + "×";
      button.setAttribute("aria-pressed", "false");
      button.onclick = () => {
        for (const item of choices.children) item.setAttribute("aria-pressed", String(item === button));
        const feedback = n === target ? t("You got it! ", "Richtig! ") : t("Look again. ", "Schau noch einmal. ");
        const result = big.km === small.km
          ? t("Both have the same listed area.", "Beide Flächenangaben sind gleich.")
          : t(`${big.name} has about ${ratioText(ratio)} times the area of ${small.name}.`,
              `${big.name} hat etwa die ${ratioText(ratio)}-fache Fläche von ${small.name}.`);
        answer.textContent = feedback + result + " " + number(big.km) + " ÷ " + number(small.km) + " ≈ " + ratioText(ratio);
      };
      choices.append(button);
    }
  }

  function selectPair(ids) {
    const notes = find(".geo-notes");
    notes.replaceChildren();
    controls.forEach((select,i) => {
      select.value = ids[i];
      for (const option of select.options) option.disabled = option.value === ids[1-i];
      const place = data[ids[i]];
      const link = document.createElement("a");
      link.textContent = place.name + " ↗";
      link.href = place.url;
      const area = document.createElement("strong");
      area.textContent = number(place.km) + " km²";
      labels[i].replaceChildren(link, area);
      if (place.note) {
        const note = document.createElement("p");
        note.textContent = place.name + " · " + place.note;
        notes.append(note);
      }
    });
    draw();
    quiz();
  }
  for (const select of controls) {
    for (const code of codes) select.add(new Option(data[code].name, code));
    select.onchange = () => selectPair(controls.map(s => s.value));
  }
  find(".geo-swap").onclick = () => selectPair(controls.map(s => s.value).reverse());
  overlay.onclick = () => { overlap = !overlap; draw(); };
  squares.onclick = () => { squareMode = !squareMode; draw(); };
  find(".geo-next").onclick = () => {
    const pool = codes.filter(id => !controls.some(s => s.value === id));
    const pick = () => pool.splice(Math.floor(Math.random()*pool.length),1)[0];
    selectPair([pick(),pick()]);
  };
  const copy = find(".geo-copy");
  if (navigator.clipboard?.writeText) {
    copy.hidden = false;
    copy.onclick = async () => {
      try {
        await navigator.clipboard.writeText(location.href);
        message.textContent = t("Link copied.", "Link kopiert.");
      } catch {
        message.textContent = t("Copy the link from your address bar.", "Kopiere den Link aus der Adresszeile.");
      }
    };
  }
  selectPair(pair?.length === 2 && pair[0] !== pair[1] && pair.every(id => codes.includes(id)) ? pair : ["DE","CH"]);
  root.hidden = false;
})();
