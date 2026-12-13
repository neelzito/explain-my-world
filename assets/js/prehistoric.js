// Prehistoric giants: an extinct animal next to a living one, to scale, plus when it lived.
// Sizes follow Animal Size: length and wingspan set the artwork's width, total height its height,
// and shoulder height its height divided by anchorY (where the shoulder sits in the picture).
(() => {
  const lab = document.querySelector(".giant-lab");
  const data = JSON.parse(document.getElementById("giant-data").textContent);
  const de = document.documentElement.lang === "de";
  const t = (en, german) => de ? german : en;
  const animalSelect = document.getElementById("giant-animal");
  const partnerSelect = document.getElementById("giant-partner");
  const stage = lab.querySelector(".giant-stage");
  const caption = lab.querySelector(".giant-caption");
  const facts = lab.querySelector(".giant-facts");
  const quiz = lab.querySelector(".giant-quiz");
  const time = lab.querySelector(".giant-time");
  const basisButtons = [...lab.querySelectorAll(".giant-basis button")];
  let basis = 0.5;

  const fmt = (n, digits = 1) => n.toLocaleString(de ? "de" : "en", {maximumFractionDigits: digits});
  const metres = cm => cm >= 100 ? fmt(cm / 100) + " m" : fmt(cm, 0) + " cm";
  const kilos = kg => kg >= 1000 ? fmt(kg / 1000) + " t" : fmt(kg, 0) + " kg";
  const range = (pair, unit) => Math.abs(pair[1] - pair[0]) < 1e-6 ? unit(pair[0]) : unit(pair[0]) + "–" + unit(pair[1]);
  const lerp = (pair, f) => pair[0] + (pair[1] - pair[0]) * f;
  const metricName = {
    length: t("length", "Länge"), wingspan: t("wingspan", "Spannweite"),
    totalHeight: t("height", "Höhe"), shoulderHeight: t("shoulder height", "Schulterhöhe")
  };

  // The human and the bus are drawn shapes; everything else is Animal Size artwork.
  const SHAPES = {
    human: {aspect: 0.32, svg: '<svg viewBox="0 0 32 100" aria-hidden="true"><circle cx="16" cy="9" r="8"/><path d="M6 21h20l3 36h-6l-2 41h-5V62h-2v36h-5l-2-41H3z"/></svg>'},
    "school-bus": {aspect: 3.75, svg: '<svg viewBox="0 0 375 100" aria-hidden="true"><rect x="2" y="8" width="371" height="74" rx="10"/><g fill="#0b1c32aa"><rect x="22" y="20" width="44" height="26" rx="3"/><rect x="78" y="20" width="44" height="26" rx="3"/><rect x="134" y="20" width="44" height="26" rx="3"/><rect x="190" y="20" width="44" height="26" rx="3"/><rect x="246" y="20" width="44" height="26" rx="3"/><rect x="310" y="20" width="44" height="40" rx="3"/></g><circle cx="80" cy="84" r="15" fill="#0b1c32"/><circle cx="300" cy="84" r="15" fill="#0b1c32"/></svg>'}
  };

  function dims(item, value) {
    const aspect = item.shape ? SHAPES[item.shape].aspect : item.aspect;
    if (item.metric === "length" || item.metric === "wingspan") return {w: value, h: value / aspect};
    const h = item.metric === "shoulderHeight" ? value / (item.anchorY || 1) : value;
    return {w: h * aspect, h};
  }

  function figure(item, cls) {
    const el = document.createElement("div");
    el.className = "giant-figure " + cls;
    el.innerHTML = item.shape ? SHAPES[item.shape].svg : `<img src="/assets/prehistoric/${item.image}" alt="">`;
    return el;
  }

  function place(el, box, left, unit) {
    el.style.left = left * unit + "px";
    el.style.width = box.w * unit + "px";
    el.style.height = box.h * unit + "px";
  }

  function draw() {
    const animal = data.animals[animalSelect.value];
    const partner = data.partners[partnerSelect.value];
    stage.querySelectorAll(".giant-figure, .giant-label").forEach(el => el.remove());
    const largest = dims(animal, animal.size[1]);
    const shown = dims(animal, lerp(animal.size, basis));
    const other = dims(partner, lerp(partner.size, 0.5));
    const gap = 0.08 * (largest.w + other.w);
    // Keep the scale fixed at the largest estimate, so switching estimates visibly grows and shrinks.
    const width = stage.clientWidth * 0.94, height = stage.clientHeight * 0.82;
    const unit = Math.min(width / (largest.w + gap + other.w), height / Math.max(largest.h, other.h));
    const offset = (stage.clientWidth - (largest.w + gap + other.w) * unit) / 2 / unit;
    if (basis < 1) {
      const ghost = figure(animal, "ghost");
      place(ghost, largest, offset, unit);
      stage.append(ghost);
    }
    const a = figure(animal, "animal");
    place(a, shown, offset + (largest.w - shown.w) / 2, unit);
    const b = figure(partner, "partner" + (partner.shape ? " shape" : ""));
    place(b, other, offset + largest.w + gap, unit);
    stage.append(a, b);
    for (const [item, box, left, value] of [[animal, largest, offset, lerp(animal.size, basis)], [partner, other, offset + largest.w + gap, lerp(partner.size, 0.5)]]) {
      const label = document.createElement("span");
      label.className = "giant-label";
      label.textContent = item.name + " · " + metres(value);
      label.style.left = (left + box.w / 2) * unit + "px";
      stage.append(label);
    }
    // Tiny partners next to a giant: point them out
    b.classList.toggle("tiny", other.h * unit < 18);
  }

  function describe(animal, partner) {
    const sizeLine = (item, estimate) => {
      const parts = [];
      if (item.lengthCm) parts.push(t("Length", "Länge") + " " + range(item.lengthCm, metres));
      if (item.heightCm) parts.push(t("Height", "Höhe") + " " + range(item.heightCm, metres));
      if (item.metric === "wingspan") parts.push(metricName.wingspan + " " + range(item.size, metres));
      if (item.weightKg) parts.push(t("Weight", "Gewicht") + " " + range(item.weightKg, kilos));
      return `<p><strong>${item.name}</strong>${estimate ? ` <span class="giant-tag">${t("estimate", "Schätzung")}</span>` : ""}<br>${parts.join(" · ")}</p>`;
    };
    facts.innerHTML = sizeLine(animal, true) + sizeLine(partner, false);
    const shown = lerp(animal.size, basis);
    caption.textContent = t(
      `${animal.name}: ${metricName[animal.metric]} ${metres(shown)}. ${partner.name}: ${metricName[partner.metric]} ${metres(lerp(partner.size, 0.5))}. Same scale.`,
      `${animal.name}: ${metricName[animal.metric]} ${metres(shown)}. ${partner.name}: ${metricName[partner.metric]} ${metres(lerp(partner.size, 0.5))}. Gleicher Maßstab.`);
    stage.setAttribute("aria-label", caption.textContent);
  }

  function ask(animal, partner) {
    const h2 = quiz.querySelector("h2");
    const options = quiz.querySelector(".giant-options");
    const answer = quiz.querySelector(".giant-answer");
    options.replaceChildren();
    answer.textContent = "";
    if (!animal.weightKg || !partner.weightKg) { quiz.hidden = true; return; }
    quiz.hidden = false;
    const a = lerp(animal.weightKg, 0.5), b = lerp(partner.weightKg, 0.5);
    const [heavy, light, ratio] = a >= b ? [animal, partner, a / b] : [partner, animal, b / a];
    // Names are slotted in as labels, so the sentence avoids articles, plurals and cases.
    h2.textContent = t(`How many times does the weight of ${light.name} fit into the weight of ${heavy.name}?`,
                       `Wie oft passt das Gewicht von ${light.name} in das von ${heavy.name}?`);
    const nearest = Math.max(1, Math.round(ratio));
    const choices = nearest < 3 ? [1, 2, 3] : [...new Set([Math.max(1, Math.round(nearest / 3)), nearest, Math.round(nearest * 3)])];
    for (const n of choices) {
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = "≈ " + fmt(n, 0);
      button.setAttribute("aria-pressed", "false");
      button.addEventListener("click", () => {
        for (const other of options.children) {
          other.setAttribute("aria-pressed", String(other === button));
          other.classList.toggle("correct", other.textContent === "≈ " + fmt(nearest, 0));
        }
        const times = fmt(ratio, ratio < 10 ? 1 : 0);
        answer.textContent = (n === nearest ? t("You got it! ", "Richtig! ") : "") + t(
          `Middle estimates: ${heavy.name} ${kilos(Math.max(a, b))}, ${light.name} ${kilos(Math.min(a, b))}. That’s about ${times} times the weight.`,
          `Mittlere Schätzungen: ${heavy.name} ${kilos(Math.max(a, b))}, ${light.name} ${kilos(Math.min(a, b))}. Das ist etwa das ${times}-Fache.`);
      });
      options.append(button);
    }
  }

  // Log scale from 100 million years ago (left) to 1,000 years ago (right)
  const OLDEST = 1e8, NEWEST = 1e3;
  const x = years => 100 * (Math.log10(OLDEST) - Math.log10(Math.max(NEWEST, Math.min(OLDEST, years)))) / (Math.log10(OLDEST) - Math.log10(NEWEST));
  function strip(current) {
    const list = time.querySelector("ol");
    list.replaceChildren();
    const rows = Object.entries(data.animals).sort((p, q) => q[1].years[0] - p[1].years[0]);
    for (const [key, animal] of rows) {
      const li = document.createElement("li");
      li.className = key === current ? "current" : "";
      const left = x(animal.years[0]), right = x(animal.years[1]);
      li.innerHTML = `<span class="bar" style="left:${left}%;width:${Math.max(0.8, right - left)}%"></span><button type="button" class="${100 - right > left ? "after" : ""}" style="left:${100 - right > left ? right : left}%">${animal.name}</button>`;
      li.querySelector("button").addEventListener("click", () => { animalSelect.value = key; partnerSelect.value = animal.partner; update(); });
      list.append(li);
    }
    const marks = [[66e6, t("Asteroid", "Asteroid")], [3e5, t("Our species", "Unsere Art")]];
    const ticks = [[1e8, t("100 million years ago", "vor 100 Mio. Jahren")], [1e7, t("10 million", "10 Mio.")], [1e6, t("1 million", "1 Mio.")], [1e5, "100.000".replace(".", de ? "." : ",")], [1e4, de ? "10.000" : "10,000"], [1e3, t("1,000 years ago", "vor 1.000 Jahren")]];
    const axis = document.createElement("li");
    axis.className = "axis";
    axis.innerHTML = ticks.map(([y, label]) => `<span style="left:${x(y)}%">${label}</span>`).join("")
      + marks.map(([y, label]) => `<em style="left:${x(y)}%">${label}</em>`).join("");
    list.append(axis);
    // Keep long names inside the strip on narrow screens
    const width = list.clientWidth;
    for (const button of list.querySelectorAll("button")) {
      const box = button.getBoundingClientRect(), edge = list.getBoundingClientRect().left;
      const start = box.left - edge;
      if (start < 0 || start + box.width > width) {
        button.style.transform = "none";
        button.style.left = Math.max(0, Math.min(width - box.width, start)) + "px";
      }
    }
    const animal = data.animals[current];
    time.querySelector(".giant-year").innerHTML = `<strong>${animal.name}</strong> · ${animal.when} · ${animal.period} · ${animal.region}<br>`
      + t(`If Earth’s whole history were one year, it lived ${animal.earthYear}.`,
          `Wäre die ganze Erdgeschichte ein Jahr lang, hätte es ${animal.earthYear} gelebt.`)
      + ` <span class="giant-note">${t("Each step to the right is ten times closer to today.", "Jeder Schritt nach rechts ist zehnmal näher an heute.")}</span>`;
  }

  function update() {
    const animal = data.animals[animalSelect.value];
    const partner = data.partners[partnerSelect.value];
    draw();
    describe(animal, partner);
    ask(animal, partner);
    strip(animalSelect.value);
    const query = `?a=${animalSelect.value}&b=${partnerSelect.value}`;
    history.replaceState(null, "", location.pathname + query);
    const language = document.querySelector(".lang-switch");
    language.href = language.pathname + query;
  }

  const params = new URLSearchParams(location.search);
  if (data.animals[params.get("a")]) {
    animalSelect.value = params.get("a");
    partnerSelect.value = data.partners[params.get("b")] ? params.get("b") : data.animals[params.get("a")].partner;
  }
  animalSelect.addEventListener("change", () => { partnerSelect.value = data.animals[animalSelect.value].partner; update(); });
  partnerSelect.addEventListener("change", update);
  for (const button of basisButtons) {
    button.addEventListener("click", () => {
      basis = Number(button.dataset.basis);
      basisButtons.forEach(other => other.setAttribute("aria-pressed", String(other === button)));
      draw();
      describe(data.animals[animalSelect.value], data.partners[partnerSelect.value]);
    });
  }
  lab.querySelector(".giant-next").addEventListener("click", () => {
    const keys = Object.keys(data.animals).filter(key => key !== animalSelect.value);
    animalSelect.value = keys[Math.floor(Math.random() * keys.length)];
    partnerSelect.value = data.animals[animalSelect.value].partner;
    update();
  });
  new ResizeObserver(draw).observe(stage);
  let stripWidth = 0;
  new ResizeObserver(([entry]) => { const w = Math.round(entry.contentRect.width); if (w !== stripWidth) { stripWidth = w; strip(animalSelect.value); } }).observe(time);
  for (const el of [lab.querySelector(".giant-controls"), lab.querySelector(".giant-basis"), facts, time]) el.hidden = false;
  update();
})();
