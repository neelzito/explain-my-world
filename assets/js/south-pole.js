(() => {
  const dataEl = document.getElementById("south-pole-data");
  const live = document.querySelector(".sp-live");
  if (!dataEl || !live) return;
  const spec = JSON.parse(dataEl.textContent);
  const de = spec.lang === "de";
  const NS = "http://www.w3.org/2000/svg";

  const parseDate = (iso) => new Date(iso + "T12:00:00Z").getTime();
  const DAY = 86400000;
  const fmtDate = new Intl.DateTimeFormat(de ? "de-DE" : "en-GB", {
    day: "numeric",
    month: "long",
    year: "numeric",
    timeZone: "UTC",
  });

  const prep = (team) =>
    team.waypoints.map((w) => ({ ...w, t: parseDate(w.date) }));
  const primary = prep(spec.primary);
  const rival = prep(spec.rival);

  const startT = Math.min(primary[0].t, rival[0].t);
  const endT = Math.max(primary[primary.length - 1].t, rival[rival.length - 1].t);
  const totalDays = Math.round((endT - startT) / DAY);

  const el = (tag, attrs = {}, text) => {
    const node = document.createElementNS(NS, tag);
    for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, String(v));
    if (text != null) node.textContent = text;
    return node;
  };

  const interp = (pts, t) => {
    if (t < pts[0].t) return { phase: "waiting", lat: pts[0].lat, xy: pts[0].xy, doneAt: null };
    const last = pts[pts.length - 1];
    if (t > last.t) return { phase: "finished", lat: last.lat, xy: last.xy, doneAt: last.t };
    for (let i = 0; i < pts.length - 1; i++) {
      const a = pts[i], b = pts[i + 1];
      if (t >= a.t && t <= b.t) {
        const f = b.t > a.t ? (t - a.t) / (b.t - a.t) : 1;
        return {
          phase: "traveling",
          lat: a.lat + (b.lat - a.lat) * f,
          xy: [a.xy[0] + (b.xy[0] - a.xy[0]) * f, a.xy[1] + (b.xy[1] - a.xy[1]) * f],
          doneAt: null,
        };
      }
    }
    return { phase: "traveling", lat: last.lat, xy: last.xy, doneAt: null };
  };

  const latestEvent = (pts, t) => {
    let best = null;
    for (const p of pts) {
      if (p.t <= t && p.kind !== "via" && p.label) best = p.label[spec.lang] || p.label.en;
    }
    return best || "";
  };

  const travelledXY = (pts, t) => {
    if (t < pts[0].t) return [];
    const out = [pts[0].xy];
    for (let i = 0; i < pts.length - 1; i++) {
      const a = pts[i], b = pts[i + 1];
      if (b.t <= t) {
        out.push(b.xy);
      } else {
        const f = b.t > a.t ? (t - a.t) / (b.t - a.t) : 1;
        out.push([a.xy[0] + (b.xy[0] - a.xy[0]) * f, a.xy[1] + (b.xy[1] - a.xy[1]) * f]);
        break;
      }
    }
    return out;
  };

  // --- Map SVG setup (520x420) ---
  const mapSvg = live.querySelector(".sp-map");
  const MW = 520, MH = 420;
  const mapScale = Math.min(MW / 0.86, MH / 1.12);
  const mapPt = ([x, y]) => [MW / 2 + x * mapScale, MH * 0.855 + y * mapScale];
  const polyD = (pts, close) =>
    pts.map((p, i) => `${i ? "L" : "M"}${p[0].toFixed(1)},${p[1].toFixed(1)}`).join(" ") + (close ? " Z" : "");

  // Land masses & Ross Ice Shelf
  for (const ring of spec.land) {
    mapSvg.appendChild(el("path", {
      d: polyD(ring.map(mapPt), true),
      fill: "#f7f5ed",
      stroke: "#8ca3b0",
      "stroke-width": 1,
    }));
  }
  for (const ring of spec.ice) {
    mapSvg.appendChild(el("path", {
      d: polyD(ring.map(mapPt), true),
      fill: "#ffffff",
      "fill-opacity": 0.94,
      stroke: "#9ab0bd",
      "stroke-width": 0.9,
    }));
  }

  // Concentric latitude circles (80°S and 85°S)
  const [px0, py0] = mapPt([0, 0]);
  for (const lat of [-80, -85]) {
    const r = ((90 + lat) / 15) * mapScale;
    mapSvg.appendChild(el("circle", {
      cx: px0, cy: py0, r: r.toFixed(1),
      fill: "none", stroke: "#4c728e", "stroke-opacity": 0.3,
      "stroke-dasharray": "4 4", "stroke-width": 1,
    }));
    mapSvg.appendChild(el("text", {
      x: px0, y: py0 - r - 5, "text-anchor": "middle",
      fill: "#3a5c74", "font-size": 10.5, "font-weight": 700,
      "font-family": "ui-monospace,SFMono-Regular,Menlo,monospace",
    }, `${Math.abs(lat)}°S`));
  }

  // Dashed full planned routes
  mapSvg.appendChild(el("path", {
    d: polyD(rival.map((p) => mapPt(p.xy)), false),
    fill: "none", stroke: "#2b5f9e", "stroke-opacity": 0.3,
    "stroke-width": 2.2, "stroke-dasharray": "4 4", "stroke-linecap": "round",
  }));
  mapSvg.appendChild(el("path", {
    d: polyD(primary.map((p) => mapPt(p.xy)), false),
    fill: "none", stroke: "#5f7d24", "stroke-opacity": 0.3,
    "stroke-width": 2.2, "stroke-dasharray": "4 4", "stroke-linecap": "round",
  }));

  // Dynamic travelled paths
  const rivalPathEl = el("path", {
    fill: "none", stroke: "#2b5f9e", "stroke-width": 3.5, "stroke-linecap": "round", "stroke-linejoin": "round",
  });
  const primaryPathEl = el("path", {
    fill: "none", stroke: "#5f7d24", "stroke-width": 3.5, "stroke-linecap": "round", "stroke-linejoin": "round",
  });
  mapSvg.appendChild(rivalPathEl);
  mapSvg.appendChild(primaryPathEl);

  // Landmarks
  for (const lm of spec.landmarks) {
    const [lx, ly] = mapPt(lm.xy);
    const isLeft = lm.lon > 0;
    mapSvg.appendChild(el("circle", { cx: lx, cy: ly, r: 3.5, fill: "#10293e", stroke: "#fff", "stroke-width": 1.2 }));
    const dy = lm.id === "lm-one-ton" ? 4 : (lm.id === "lm-cape-evans" || lm.id === "lm-framheim" ? -9 : 3);
    mapSvg.appendChild(el("text", {
      x: lx + (isLeft ? -8 : 8),
      y: ly + dy,
      "text-anchor": isLeft ? "end" : "start",
      fill: "#10293e",
      "font-size": 11,
      "font-weight": 800,
      "font-family": "Nunito,system-ui,sans-serif",
      stroke: "#ffffff",
      "stroke-width": 3,
      "paint-order": "stroke",
    }, lm.label[spec.lang] || lm.label.en));
  }

  // South Pole marker
  mapSvg.appendChild(el("circle", { cx: px0, cy: py0, r: 6.5, fill: "#ffcf77", stroke: "#10293e", "stroke-width": 1.8 }));
  mapSvg.appendChild(el("text", {
    x: px0, y: py0 + 20, "text-anchor": "middle",
    fill: "#10293e", "font-size": 12, "font-weight": 900, "font-family": "Nunito,system-ui,sans-serif",
    stroke: "#fff", "stroke-width": 3, "paint-order": "stroke",
  }, de ? "90°S · Südpol" : "90°S · South Pole"));

  // Moving badges
  const makeBadge = (letter, fill) => {
    const g = el("g");
    g.appendChild(el("circle", { r: 15, fill, "fill-opacity": 0.24 }));
    g.appendChild(el("circle", { r: 10, fill, stroke: "#fff", "stroke-width": 2 }));
    g.appendChild(el("text", {
      y: 3.8, "text-anchor": "middle", fill: "#fff",
      "font-size": 11, "font-weight": 900, "font-family": "Nunito,system-ui,sans-serif",
    }, letter));
    mapSvg.appendChild(g);
    return g;
  };
  const rivalBadge = makeBadge("S", "#2b5f9e");
  const primaryBadge = makeBadge("A", "#5f7d24");

  // --- Race Chart SVG setup (520x340) ---
  const chartSvg = live.querySelector(".sp-chart");
  const CW = 520, CH = 340;
  const plot = { l: 48, r: 16, t: 18, b: 36 };
  const pw = CW - plot.l - plot.r;
  const ph = CH - plot.t - plot.b;
  const maxLat = -76.8, minLat = -90.6;
  const cx = (t) => plot.l + ((t - startT) / (endT - startT)) * pw;
  const cy = (lat) => plot.t + ((maxLat - lat) / (maxLat - minLat)) * ph;

  for (const lat of [-78, -80, -82, -85, -88, -90]) {
    const y = cy(lat);
    const pole = lat === -90;
    chartSvg.appendChild(el("line", {
      x1: plot.l, x2: plot.l + pw, y1: y, y2: y,
      stroke: pole ? "#ffcf77" : "#ffffff",
      "stroke-opacity": pole ? 0.7 : 0.12,
      "stroke-dasharray": pole ? "4 4" : "",
      "stroke-width": 1,
    }));
    chartSvg.appendChild(el("text", {
      x: plot.l - 7, y: y + 3.5, "text-anchor": "end",
      fill: pole ? "#ffcf77" : "#b8ced8",
      "font-size": 11, "font-weight": pole ? 800 : 600,
      "font-family": "ui-monospace,SFMono-Regular,Menlo,monospace",
    }, `${Math.abs(lat)}°S`));
  }

  const months = [
    ["1911-11-01", "Nov"],
    ["1911-12-01", de ? "Dez" : "Dec"],
    ["1912-01-01", "Jan '12"],
    ["1912-02-01", "Feb"],
    ["1912-03-01", de ? "Mär" : "Mar"],
  ];
  for (const [iso, lbl] of months) {
    const x = cx(parseDate(iso));
    chartSvg.appendChild(el("line", {
      x1: x, x2: x, y1: plot.t, y2: plot.t + ph,
      stroke: "#ffffff", "stroke-opacity": 0.07, "stroke-width": 1,
    }));
    chartSvg.appendChild(el("text", {
      x, y: CH - 12, "text-anchor": "middle",
      fill: "#d1e2ea", "font-size": 11.5, "font-weight": 700,
      "font-family": "Nunito,system-ui,sans-serif",
    }, lbl));
  }

  chartSvg.appendChild(el("path", {
    d: polyD(rival.map((p) => [cx(p.t), cy(p.lat)]), false),
    fill: "none", stroke: "#6db0f7", "stroke-width": 3, "stroke-linecap": "round", "stroke-linejoin": "round",
  }));
  chartSvg.appendChild(el("path", {
    d: polyD(primary.map((p) => [cx(p.t), cy(p.lat)]), false),
    fill: "none", stroke: "#9ad14b", "stroke-width": 3, "stroke-linecap": "round", "stroke-linejoin": "round",
  }));

  // "34 days apart" callout at 90°S
  const amPoleT = parseDate("1911-12-14");
  const scPoleT = parseDate("1912-01-17");
  chartSvg.appendChild(el("text", {
    x: (cx(amPoleT) + cx(scPoleT)) / 2, y: cy(-90) - 10, "text-anchor": "middle",
    fill: "#ffcf77", "font-size": 11, "font-weight": 800, "font-family": "Nunito,system-ui,sans-serif",
  }, de ? "34 Tage Abstand" : "34 days apart"));

  const cursorLine = el("line", {
    y1: plot.t, y2: plot.t + ph,
    stroke: "#ffcf77", "stroke-width": 1.6, "stroke-dasharray": "3 3",
  });
  chartSvg.appendChild(cursorLine);

  const chartDotS = el("circle", { r: 6.5, fill: "#6db0f7", stroke: "#091729", "stroke-width": 2 });
  const chartDotA = el("circle", { r: 6.5, fill: "#9ad14b", stroke: "#091729", "stroke-width": 2 });
  chartSvg.appendChild(chartDotS);
  chartSvg.appendChild(chartDotA);

  // Controls & state
  const slider = live.querySelector(".sp-slider");
  slider.max = String(totalDays);
  const playBtn = live.querySelector(".sp-play");
  const dateEl = live.querySelector(".sp-date");
  const dayEl = live.querySelector(".sp-day");
  const statA = live.querySelector(".sp-stat-a");
  const evA = live.querySelector(".sp-ev-a");
  const statS = live.querySelector(".sp-stat-s");
  const evS = live.querySelector(".sp-ev-s");
  const chips = [...live.querySelectorAll(".sp-chip")];

  let day = Math.round((amPoleT - startT) / DAY);
  let timer = null;

  const stopPlay = () => {
    if (timer) { clearInterval(timer); timer = null; }
    playBtn.textContent = "▶";
    playBtn.setAttribute("aria-label", de ? "Rennen abspielen" : "Play race");
  };

  const formatStatus = (state, isPrimary) => {
    if (state.phase === "waiting") return de ? "Im Basislager" : "At base camp";
    if (state.phase === "finished") {
      const ds = fmtDate.format(new Date(state.doneAt));
      return isPrimary
        ? (de ? `Sicher zurück (${ds})` : `Back safely (${ds})`)
        : (de ? `Letztes Lager (${ds})` : `Final camp (${ds})`);
    }
    const km = Math.round((90 + state.lat) * 111.2);
    if (km <= 5) return de ? "Am Südpol · 90°S!" : "At 90°S · South Pole!";
    const latStr = Math.abs(state.lat).toFixed(1).replace(".", de ? "," : ".");
    return de ? `${latStr}°S · ${km} km bis zum Pol` : `${latStr}°S · ${km} km to Pole`;
  };

  const render = () => {
    const t = startT + day * DAY;
    slider.value = String(day);
    dateEl.textContent = fmtDate.format(new Date(t));
    dayEl.textContent = de
      ? `Tag ${day + 1} von ${totalDays + 1}`
      : `Day ${day + 1} of ${totalDays + 1}`;

    const stA = interp(primary, t);
    const stS = interp(rival, t);
    statA.textContent = formatStatus(stA, true);
    evA.textContent = latestEvent(primary, t);
    statS.textContent = formatStatus(stS, false);
    evS.textContent = latestEvent(rival, t);

    const pPath = travelledXY(primary, t).map(mapPt);
    const rPath = travelledXY(rival, t).map(mapPt);
    primaryPathEl.setAttribute("d", pPath.length >= 2 ? polyD(pPath, false) : "");
    rivalPathEl.setAttribute("d", rPath.length >= 2 ? polyD(rPath, false) : "");

    const [ax, ay] = mapPt(stA.xy);
    const [sx, sy] = mapPt(stS.xy);
    primaryBadge.setAttribute("transform", `translate(${ax.toFixed(1)},${ay.toFixed(1)})`);
    rivalBadge.setAttribute("transform", `translate(${sx.toFixed(1)},${sy.toFixed(1)})`);

    const x = cx(t);
    cursorLine.setAttribute("x1", x.toFixed(1));
    cursorLine.setAttribute("x2", x.toFixed(1));

    const showDot = (dot, st) => {
      if (st.phase === "traveling") {
        dot.style.display = "";
        dot.setAttribute("cx", x.toFixed(1));
        dot.setAttribute("cy", cy(st.lat).toFixed(1));
      } else {
        dot.style.display = "none";
      }
    };
    showDot(chartDotA, stA);
    showDot(chartDotS, stS);

    for (const c of chips) {
      const cd = Math.round((parseDate(c.dataset.date) - startT) / DAY);
      c.setAttribute("aria-pressed", Math.abs(cd - day) <= 1 ? "true" : "false");
    }
  };

  slider.addEventListener("input", () => {
    stopPlay();
    day = Number(slider.value);
    render();
  });

  playBtn.addEventListener("click", () => {
    if (timer) { stopPlay(); return; }
    if (day >= totalDays) day = 0;
    playBtn.textContent = "❚❚";
    playBtn.setAttribute("aria-label", de ? "Pause" : "Pause race");
    timer = setInterval(() => {
      if (day >= totalDays) { stopPlay(); return; }
      day += 1;
      render();
    }, 75);
  });

  for (const c of chips) {
    c.addEventListener("click", () => {
      stopPlay();
      day = Math.round((parseDate(c.dataset.date) - startT) / DAY);
      render();
    });
  }

  // Drag / click directly on the race chart to scrub
  let dragging = false;
  const scrubChart = (clientX) => {
    const rect = chartSvg.getBoundingClientRect();
    const svgX = ((clientX - rect.left) / rect.width) * CW;
    const frac = Math.max(0, Math.min(1, (svgX - plot.l) / pw));
    day = Math.round(frac * totalDays);
    render();
  };
  chartSvg.addEventListener("pointerdown", (e) => {
    dragging = true;
    stopPlay();
    chartSvg.setPointerCapture(e.pointerId);
    scrubChart(e.clientX);
  });
  chartSvg.addEventListener("pointermove", (e) => {
    if (dragging) scrubChart(e.clientX);
  });
  chartSvg.addEventListener("pointerup", () => { dragging = false; });
  chartSvg.addEventListener("pointercancel", () => { dragging = false; });

  live.hidden = false;
  render();
})();
