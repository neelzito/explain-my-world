#!/usr/bin/env python3
"""Generate the website's Atlas pages from the Atlas app's content.

Run:  python3 _src/tools/make_atlas.py   (then python3 build.py)

Reads the canonical app content (content/atlas/*.json) from the apps repository,
by default the sibling folder "Explain my World Apps" (override with EMW_APPS_DIR).

Writes:
  _src/pages/en/explore/atlas/...   and   _src/pages/de/entdecken/atlas/...
      page sources (front matter + body) that build.py wraps in the site layout.
      These folders are fully generated: never edit them by hand.
  assets/atlas/world.svg
      the base world map, shared (and cached) by every locator map.

Rules this follows (see CONTENT_STRATEGY.md):
  * Teaser, not copy: each page ends with a way into the app.
  * Map policy "as it is on the ground": neutral notes from _src/data/atlas_policy.json.
  * Only countries with hand-written content get their own page ("featured"); the
    others are listed in the continent tables, so the site has no thin pages.
"""
from __future__ import annotations

import html
import json
import os
import pathlib
import re
import shutil
import unicodedata

# Presets use Animal Size IDs. Keep the question specific to the continent.
ANIMAL_PRESETS = {
    "africa": ("giraffe,african-bush-elephant", "Which is taller, a giraffe or an elephant?", "Wer ist größer, Giraffe oder Elefant?"),
    "asia": ("giant-panda,asian-elephant", "How big is a panda next to an elephant?", "Wie groß ist ein Panda neben einem Elefanten?"),
    "europe": ("red-fox,eurasian-lynx", "Is a lynx taller than a fox?", "Ist ein Luchs größer als ein Fuchs?"),
    "north-america": ("american-bison,moose", "Which is heavier, a bison or a moose?", "Wer ist schwerer, Bison oder Elch?"),
    "south-america": ("capybara,jaguar", "How big is a capybara next to a jaguar?", "Wie groß ist ein Wasserschwein neben einem Jaguar?"),
    "oceania": ("red-kangaroo,southern-cassowary", "Which is taller, a kangaroo or a cassowary?", "Wer ist größer, Känguru oder Kasuar?"),
    "antarctica": ("emperor-penguin,gentoo-penguin", "Which penguin stands taller?", "Welcher Pinguin ist größer?"),
}


def animal_link(cid, lang):
    animals, en, de = ANIMAL_PRESETS[cid]
    label = "Animal Size · Englisch" if lang == "de" else "Animal Size"
    return (f'<a class="next-link" href="https://animalsize.com/?a={animals}">'
            f'<span><small>{label}</small><strong>{de if lang == "de" else en}</strong></span>'
            '<span aria-hidden="true">↗</span></a>')


ROOT = pathlib.Path(__file__).resolve().parents[2]
APPS = pathlib.Path(os.environ.get("EMW_APPS_DIR", ROOT.parent / "Explain my World Apps"))
CONTENT = APPS / "content" / "atlas"
POLICY = json.loads((ROOT / "_src/data/atlas_policy.json").read_text(encoding="utf-8"))
APPDATA = json.loads((ROOT / "_src/data/apps.json").read_text(encoding="utf-8"))["atlas"]

LANGS = ("en", "de")
BASE = {"en": "/en/explore/atlas/", "de": "/de/entdecken/atlas/"}
OUT = {"en": ROOT / "_src/pages/en/explore/atlas", "de": ROOT / "_src/pages/de/entdecken/atlas"}
MAP_W, MAP_H = 1000.0, 1000.0 / 1.971655

T = {
    "en": {
        "atlas": "Atlas", "explore": "Explore", "eyebrow": "Explore · From the Atlas app",
        "hub_title": "World Atlas for curious kids",
        "hub_lead": "Seven continents, more than 200 countries and territories, famous sights and the stories behind them.",
        "hub_desc": "A kid-friendly world atlas: continents, countries, capitals, famous sights and fun facts, from the Explain my World: Atlas app.",
        "continents": "The seven continents", "featured": "Countries to explore", "all": "All countries and territories",
        "sights": "Famous sights", "where": "Where in the world?", "zoom_country": "Close up", "zoom_continent": "Continent", "zoom_world": "World",
        "zoom_out": "Zoom out", "facts": "Fact File", "capital": "Capital", "population": "Population", "area": "Area",
        "languages": "Languages", "currency": "Currency", "history": "A short history", "funfacts": "Did you know?",
        "country": "Country or territory", "sources": "Sources & last checked", "last_checked": "Last checked",
        "note": "Good to know", "meanwhile": "Meanwhile in the world", "countries_n": "{n} countries and territories",
        "more_in": "More in {c}", "back_to": "Back to {c}", "back_hub": "All continents",
        "cta_title": "Explore the whole world in the app", "cta_text": "The Atlas app adds an interactive map, read-aloud narration, quizzes and passport stamps. No ads, no tracking, works offline.",
        "cta_button": "Explore the Atlas app",
        "million": "million", "billion": "billion", "about": "about", "today": "Today", "people": "people",
        "map_alt": "Map highlighting {x}", "map_policy": "Map shows borders as they are on the ground today. Disputed areas are not marked as belonging to any side.",
        "people_short": "people",
    },
    "de": {
        "atlas": "Weltatlas", "explore": "Entdecken", "eyebrow": "Entdecken · Aus der Weltatlas-App",
        "hub_title": "Weltatlas für neugierige Kinder",
        "hub_lead": "Sieben Kontinente, mehr als 200 Länder und Gebiete, berühmte Sehenswürdigkeiten und die Geschichten dahinter.",
        "hub_desc": "Ein kindgerechter Weltatlas: Kontinente, Länder, Hauptstädte, berühmte Sehenswürdigkeiten und spannende Fakten, aus der App Explain my World: Weltatlas.",
        "continents": "Die sieben Kontinente", "featured": "Länder zum Entdecken", "all": "Alle Länder und Gebiete",
        "sights": "Berühmte Sehenswürdigkeiten", "where": "Wo auf der Welt?", "zoom_country": "Nah dran", "zoom_continent": "Kontinent", "zoom_world": "Welt",
        "zoom_out": "Herauszoomen", "facts": "Steckbrief", "capital": "Hauptstadt", "population": "Einwohner", "area": "Fläche",
        "languages": "Sprachen", "currency": "Währung", "history": "Kurze Geschichte", "funfacts": "Wusstest du schon?",
        "country": "Land oder Gebiet", "sources": "Quellen & letzte Prüfung", "last_checked": "Zuletzt geprüft",
        "note": "Gut zu wissen", "meanwhile": "Währenddessen in der Welt", "countries_n": "{n} Länder und Gebiete",
        "more_in": "Mehr aus {c}", "back_to": "Zurück zu {c}", "back_hub": "Alle Kontinente",
        "cta_title": "Die ganze Welt in der App entdecken", "cta_text": "Die Weltatlas-App bietet eine interaktive Karte, Vorlesestimme, Quizze und Reisepass-Stempel. Ohne Werbung, ohne Tracking, funktioniert offline.",
        "cta_button": "Weltatlas-App entdecken",
        "million": "Millionen", "billion": "Milliarden", "about": "etwa", "today": "Heute", "people": "Menschen",
        "map_alt": "Karte mit hervorgehobenem Gebiet: {x}", "map_policy": "Die Karte zeigt Grenzen so, wie sie heute vor Ort verlaufen. Umstrittene Gebiete werden keiner Seite zugeordnet.",
        "people_short": "Einw.",
    },
}
MONTHS = {
    "en": "January February March April May June July August September October November December".split(),
    "de": "Januar Februar März April Mai Juni Juli August September Oktober November Dezember".split(),
}


# ------------------------------------------------------------------ helpers
def load(name: str):
    return json.loads((CONTENT / name).read_text(encoding="utf-8"))


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def slugify(s: str) -> str:
    s = s.replace("ä", "ae").replace("ö", "oe").replace("ü", "ue").replace("Ä", "Ae").replace("Ö", "Oe").replace("Ü", "Ue").replace("ß", "ss")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def fmt_int(n: float, lang: str) -> str:
    return f"{n:,.0f}".replace(",", "." if lang == "de" else ",")


def fmt_pop(n: int, lang: str) -> str:
    t = T[lang]
    if n >= 1e9:
        v = f"{n / 1e9:.2f}".rstrip("0").rstrip(".")
        unit = t["billion"]
    elif n >= 1e6:
        v = f"{n / 1e6:.1f}".rstrip("0").rstrip(".")
        unit = t["million"]
    else:
        return fmt_int(round(n, -2) if n > 10000 else n, lang)
    if lang == "de":
        v = v.replace(".", ",")
    return f"{v} {unit}"


def fmt_date(iso: str, lang: str) -> str:
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d} {MONTHS['en'][m - 1]} {y}" if lang == "en" else f"{d}. {MONTHS['de'][m - 1]} {y}"


def apply_overrides(c: dict) -> dict:
    o = POLICY["overrides"].get(c["id"])
    if o:
        c = {**c, **{k: v for k, v in o.items() if not k.startswith("_")}}
    return c


def note_html(cid: str, lang: str) -> str:
    n = POLICY["notes"].get(cid)
    if not n:
        return ""
    extra = "" if cid in POLICY["noNeedForSeeDifferently"] else " " + POLICY["seeDifferently"][lang]
    return (f'<div class="changed atlas-note"><span class="mod-label">ⓘ {T[lang]["note"]}</span>'
            f'<p>{esc(n[lang])}{esc(extra)}</p></div>')


# ------------------------------------------------------------------ map
def rings(region: dict):
    for ring in region["polygons"]:
        yield ring


def path_d(region: dict) -> str:
    out = []
    for ring in rings(region):
        pts = " ".join(f"{x * MAP_W:.1f},{y * MAP_W:.1f}" for x, y in ring)
        out.append(f"M{pts}Z")
    return "".join(out)


def bbox(regions: list[dict]):
    xs, ys = [], []
    for r in regions:
        for ring in rings(r):
            for x, y in ring:
                xs.append(x * MAP_W)
                ys.append(y * MAP_W)
    return min(xs), min(ys), max(xs), max(ys)


def main_bbox(region: dict):
    """Bounding box of the largest ring, so far-away islands don't zoom the map out."""
    best = max(rings(region), key=len)
    xs = [x * MAP_W for x, _ in best]
    ys = [y * MAP_W for _, y in best]
    return min(xs), min(ys), max(xs), max(ys)


def view(b, pad=0.35, min_w=110.0):
    x0, y0, x1, y1 = b
    w, h = max(x1 - x0, 1), max(y1 - y0, 1)
    w2, h2 = w * (1 + 2 * pad), h * (1 + 2 * pad)
    w2 = max(w2, min_w, h2 * 1.6)
    h2 = max(h2, w2 / 1.6)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    vx = min(max(cx - w2 / 2, 0), MAP_W - min(w2, MAP_W))
    vy = min(max(cy - h2 / 2, 0), MAP_H - min(h2, MAP_H))
    return vx, vy, min(w2, MAP_W), min(h2, MAP_H)


def locator(highlight: list[dict], vb, label: str, stroke_scale: float = 1.0) -> str:
    vx, vy, vw, vh = vb
    sw = max(vw / 900, 0.12) * stroke_scale
    paths = "".join(f'<path d="{path_d(r)}"/>' for r in highlight)
    return (f'<svg class="atlas-map" viewBox="{vx:.1f} {vy:.1f} {vw:.1f} {vh:.1f}" role="img" aria-label="{esc(label)}">'
            f'<image href="/assets/atlas/world.svg" x="0" y="0" width="{MAP_W:.0f}" height="{MAP_H:.1f}"/>'
            f'<g class="atlas-hl" stroke-width="{sw:.2f}">{paths}</g></svg>')


def write_world_svg(regions: list[dict]) -> None:
    d = "".join(f'<path d="{path_d(r)}"/>' for r in regions)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {MAP_W:.0f} {MAP_H:.1f}">'
           f'<rect width="{MAP_W:.0f}" height="{MAP_H:.1f}" fill="#dfeaf2"/>'
           f'<g fill="#e9e3d3" stroke="#b9b2a2" stroke-width="0.35" stroke-linejoin="round">{d}</g></svg>')
    out = ROOT / "assets/atlas"
    out.mkdir(parents=True, exist_ok=True)
    (out / "world.svg").write_text(svg, encoding="utf-8")


def continent_map(continents, regions_by_cont, base_href: dict, lang: str) -> str:
    """Clickable world map: each continent links to its page."""
    groups = []
    for c in continents:
        regs = regions_by_cont.get(c["id"], [])
        d = "".join(path_d(r) for r in regs)
        name = c["name"][lang]
        groups.append(f'<a href="{base_href[c["id"]]}" aria-label="{esc(name)}"><path class="cont" style="--c:{c["accentColor"]}" d="{d}"><title>{esc(name)}</title></path></a>')
    return (f'<svg class="atlas-world" viewBox="0 0 {MAP_W:.0f} {MAP_H:.1f}" role="img" aria-label="{esc(T[lang]["continents"])}">'
            f'<rect width="{MAP_W:.0f}" height="{MAP_H:.1f}" class="sea"/>{"".join(groups)}</svg>')


# ------------------------------------------------------------------ page pieces
def front(title: str, desc: str, alt: str) -> str:
    return f"---\ntitle: {title}\ndescription: {desc}\nalt: {alt}\npillar: knowledge\nbodyclass: article atlas\n---\n"


def cta(lang: str) -> str:
    t = T[lang]
    url = f'/{lang}/apps/{APPDATA["slug"][lang]}/'
    btn = f'<a class="btn btn-primary" href="{url}">{t["cta_button"]} →</a>'
    return (f'<aside class="app-cta"><img class="app-cta-icon" src="/assets/worlds/atlas-160.webp" alt="">'
            f'<div><small>{esc(APPDATA["name"][lang])} · {esc(APPDATA["devices"][lang])}</small>'
            f'<h2>{t["cta_title"]}</h2><p>{t["cta_text"]}</p>{btn}</div></aside>')


def sight_card(s: dict, lang: str) -> str:
    ctx = s.get("context", {})
    where = ctx.get("where", {}).get(lang, "")
    when = ctx.get("when", {}).get(lang, "")
    mw = ctx.get("meanwhile", {}).get(lang, "")
    mw_html = f'<p class="sight-mw"><span>🌍 {T[lang]["meanwhile"]}:</span> {esc(mw)}</p>' if mw else ""
    chips = "".join(f'<span class="ctx-chip">{x}</span>' for x in ([f"📍 {esc(where)}"] if where else []) + ([f"🗓 {esc(when)}"] if when else []))
    return (f'<article class="sight"><div class="sight-emoji" aria-hidden="true">{s.get("emoji", "📍")}</div>'
            f'<div><h3>{esc(s["title"][lang])}</h3><p class="sight-sub">{esc(s.get("subtitle", {}).get(lang, ""))}</p>'
            f'<div class="sight-chips">{chips}</div><p>{esc(s.get("summary", {}).get(lang, ""))}</p>{mw_html}</div></article>')


def sources_block(items: list[dict], last: str | None, lang: str) -> str:
    t = T[lang]
    li = "".join(f'<li><a href="{esc(s["url"])}">{esc(s["label"])}</a></li>' if s.get("url") else f'<li>{esc(s["label"])}</li>' for s in items)
    checked = f'<p class="checked"><strong>{t["last_checked"]}:</strong> {fmt_date(last, lang)}</p>' if last else ""
    return f'<details class="sources"><summary>{t["sources"]}</summary><ol>{li}</ol>{checked}</details>'


COMPARE = {"en": "/en/tools/countries/", "de": "/de/tools/laender/"}


def compare_link(lang, code=None, area=None, name=None):
    url = COMPARE[lang]
    if code:
        url += f"?pair={code},{'CH' if code == 'DE' else 'DE'}"
    label = "Flächen vergleichen" if lang == "de" else "Compare areas"
    if area is not None:
        return f'<a href="{url}" aria-label="{label} · {esc(name)} · {area} km²">{area} km²</a>'
    return f'<a class="textlink" href="{url}">{label} →</a>'


def export_comparisons(countries, cont_url, ctry_url):
    data = {}
    for c in countries:
        code = c["id"]
        if code in data or c["areaKm2"] <= 0:
            raise ValueError(f"Check area or identifier for {code}")
        data[code] = {
            "km": c["areaKm2"], "centre": c["center"],
            **{lang: {"name": c["name"][lang], "url": ctry_url[lang].get(code, cont_url[lang][c["continentId"]] + "#area-" + code)}
               for lang in LANGS}
        }
    (ROOT / "_src/data/countries.json").write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


# ------------------------------------------------------------------ build
def main() -> None:
    if not CONTENT.exists():
        raise SystemExit(f"Atlas content not found at {CONTENT} (set EMW_APPS_DIR)")
    countries = [apply_overrides(c) for c in load("countries.json")]
    continents = load("continents.json")
    regions = load("world_map.json")["regions"]
    sights = []
    for f in sorted((CONTENT / "sights").glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        sights += data if isinstance(data, list) else next(v for v in data.values() if isinstance(v, list))

    region_by_id = {r["id"]: r for r in regions}
    regions_by_cont: dict[str, list] = {}
    for r in regions:
        regions_by_cont.setdefault(r["continentId"], []).append(r)
    by_cont: dict[str, list] = {}
    for c in countries:
        by_cont.setdefault(c["continentId"], []).append(c)
    featured = [c for c in countries if c.get("featured")]

    # slugs and URLs
    cont_slug = {lang: {c["id"]: slugify(c["name"][lang]) for c in continents} for lang in LANGS}
    cont_url = {lang: {cid: f"{BASE[lang]}{s}/" for cid, s in cont_slug[lang].items()} for lang in LANGS}
    ctry_url = {lang: {c["id"]: f"{cont_url[lang][c['continentId']]}{slugify(c['name'][lang])}/" for c in featured} for lang in LANGS}
    other = {"en": "de", "de": "en"}

    for lang in LANGS:
        shutil.rmtree(OUT[lang], ignore_errors=True)
    write_world_svg(regions)
    export_comparisons(countries, cont_url, ctry_url)

    pages = 0
    for lang in LANGS:
        t = T[lang]
        cont_name = {c["id"]: c["name"][lang] for c in continents}

        # ---------------- hub
        cards = "".join(
            f'<a class="story is-knowledge cont-card" href="{cont_url[lang][c["id"]]}" style="--c:{c["accentColor"]}">'
            f'<div class="story-body"><h3>{esc(c["name"][lang])}</h3><p>{esc(c["tagline"][lang])}</p>'
            f'<span class="when">{t["countries_n"].format(n=len(by_cont.get(c["id"], [])))}</span></div></a>'
            for c in continents)
        feat = "".join(
            f'<li><a href="{ctry_url[lang][c["id"]]}"><span aria-hidden="true">{c.get("flagEmoji", "")}</span> {esc(c["name"][lang])}</a></li>'
            for c in sorted(featured, key=lambda c: c["name"][lang]))
        body = f"""
<header class="pillar-hero">
  <div class="wrap">
    <span class="eyebrow"><span class="dot"></span>{t["eyebrow"]}</span>
    <h1>{t["hub_title"]}</h1>
    <p class="lead">{t["hub_lead"]}</p>
  </div>
</header>
<section class="section">
  <div class="wrap">
    <figure class="figure atlas-world-fig">{continent_map(continents, regions_by_cont, cont_url[lang], lang)}
      <figcaption>{t["map_policy"]}</figcaption></figure>
    <p>{compare_link(lang)}</p>
    <h2>{t["continents"]}</h2>
    <div class="stories">{cards}</div>
    <h2 style="margin-top:48px">{t["featured"]}</h2>
    <ul class="module-chips atlas-chips">{feat}</ul>
    <div style="margin-top:48px">{cta(lang)}</div>
  </div>
</section>
"""
        (OUT[lang]).mkdir(parents=True, exist_ok=True)
        (OUT[lang] / "index.html").write_text(front(t["hub_title"], t["hub_desc"], BASE[other[lang]]) + body, encoding="utf-8")
        pages += 1

        # ---------------- continents
        for c in continents:
            cid = c["id"]
            members = sorted(by_cont.get(cid, []), key=lambda x: x["name"][lang])
            regs = regions_by_cont.get(cid, [])
            vb = view(bbox([r for r in regs if r["id"] != "AQ"]) if cid != "antarctica" else bbox(regs), pad=0.05)
            if cid in ("oceania", "north-america", "asia", "europe"):
                # these span the date line or far-flung islands: frame the main land masses
                mains = [main_bbox(r) for r in regs if r["id"] in {x["id"] for x in members if x.get("featured")} or r["id"] in ("RU", "US", "CA", "AU", "CN")]
                if mains:
                    vb = view((min(b[0] for b in mains), min(b[1] for b in mains), max(b[2] for b in mains), max(b[3] for b in mains)), pad=0.12)
            mp = locator(regs, vb, t["map_alt"].format(x=c["name"][lang]), 0.8)
            rows = []
            notes = []
            for m in members:
                nm = esc(m["name"][lang])
                if m["id"] in ctry_url[lang]:
                    nm = f'<a href="{ctry_url[lang][m["id"]]}">{nm}</a>'
                mark = ""
                if m["id"] in POLICY["notes"]:
                    mark = f' <sup><a href="#note-{m["id"]}" aria-label="{t["note"]}">ⓘ</a></sup>'
                    extra = "" if m["id"] in POLICY["noNeedForSeeDifferently"] else " " + POLICY["seeDifferently"][lang]
                    notes.append(f'<li id="note-{m["id"]}"><strong>{esc(m["name"][lang])}:</strong> {esc(POLICY["notes"][m["id"]][lang])}{esc(extra)}</li>')
                rows.append(f'<tr id="area-{m["id"]}"><td><span aria-hidden="true">{m.get("flagEmoji", "")}</span> {nm}{mark}</td><td>{esc(m["capital"][lang])}</td>'
                            f'<td class="num">{fmt_pop(m["population"], lang)}</td><td class="num">{compare_link(lang, m["id"], fmt_int(m["areaKm2"], lang), m["name"][lang])}</td></tr>')
            notes_html = f'<div class="changed atlas-note"><span class="mod-label">ⓘ {t["note"]}</span><ul>{"".join(notes)}</ul></div>' if notes else ""
            feat_cards = "".join(
                f'<a class="story is-knowledge" href="{ctry_url[lang][m["id"]]}"><div class="story-body"><div class="tag-row"><span class="tag">{m.get("flagEmoji", "")} {esc(m["capital"][lang])}</span></div>'
                f'<h3>{esc(m["name"][lang])}</h3><p>{esc(m["summary"][lang])}</p></div></a>'
                for m in members if m.get("featured"))
            csights = [s for s in sights if s["continentId"] == cid][:6]
            sights_html = f'<h2>{t["sights"]}</h2><div class="sights">{"".join(sight_card(s, lang) for s in csights)}</div>' if csights else ""
            body = f"""
<div class="context-bar" aria-label="{t["where"]}">
  <div class="wrap context-inner">
    <span class="ctx-chip">📍 {esc(c["name"][lang])}</span>
    <span class="ctx-chip">🗺 {t["countries_n"].format(n=len(members))}</span>
    <a class="ctx-zoom" href="{BASE[lang]}"><span class="lbl">{t["back_hub"]}</span> ↑</a>
  </div>
</div>
<header class="wrap article-hero">
  <span class="eyebrow"><span class="dot"></span>{t["eyebrow"]}</span>
  <h1>{esc(c["name"][lang])}</h1>
  <p class="lead">{esc(c["tagline"][lang])}</p>
</header>
<div class="wrap dossier-body">
  <figure class="figure">{mp}<figcaption>{t["map_policy"]}</figcaption></figure>
  {f'<h2>{t["featured"]}</h2><div class="stories">{feat_cards}</div>' if feat_cards else ""}
  {sights_html}
  {animal_link(cid, lang)}
  <h2>{t["all"]}</h2>
  <div class="table-wrap"><table class="atlas-table"><thead><tr><th>{t["country"]}</th><th>{t["capital"]}</th><th class="num">{t["population"]}</th><th class="num">{t["area"]}</th></tr></thead>
  <tbody>{"".join(rows)}</tbody></table></div>
  {notes_html}
  <div style="margin-top:40px">{cta(lang)}</div>
</div>
"""
            title = c["name"][lang] + (": " + t["atlas"])
            desc = f'{c["tagline"][lang]}. ' + t["countries_n"].format(n=len(members)) + "."
            p = OUT[lang] / cont_slug[lang][cid]
            p.mkdir(parents=True, exist_ok=True)
            (p / "index.html").write_text(front(title, desc, cont_url[other[lang]][cid]) + body, encoding="utf-8")
            pages += 1

        # ---------------- featured countries
        for c in featured:
            cid = c["id"]
            reg = region_by_id.get(cid)
            cont = next(x for x in continents if x["id"] == c["continentId"])
            name = c["name"][lang]
            maps = []
            if reg:
                maps.append(("country", t["zoom_country"], locator([reg], view(main_bbox(reg)), t["map_alt"].format(x=name))))
                cregs = regions_by_cont.get(c["continentId"], [])
                cvb = view(bbox([r for r in cregs if r["id"] not in ("RU", "AQ")] or cregs), pad=0.05) if c["continentId"] != "antarctica" else view(bbox(cregs), pad=0.05)
                if c["continentId"] in ("oceania", "north-america", "asia"):
                    cvb = view(main_bbox(reg), pad=1.6)
                maps.append(("continent", t["zoom_continent"], locator([reg], cvb, t["map_alt"].format(x=name), 1.4)))
                maps.append(("world", t["zoom_world"], locator([reg], (0, 0, MAP_W, MAP_H), t["map_alt"].format(x=name), 2.2)))
            tabs = "".join(f'<button type="button" data-view="{k}" aria-pressed="{"true" if i == 0 else "false"}">{lab}</button>' for i, (k, lab, _) in enumerate(maps))
            views = "".join(f'<div data-chart-view="{k}"{" hidden" if i else ""}>{svg}</div>' for i, (k, _, svg) in enumerate(maps))
            hist = "".join(f'<li><time>{esc(h["year"] if h["year"] != "Today" else t["today"])}</time><div class="ev"><strong>{esc(h["text"][lang])}</strong></div></li>' for h in c.get("history", []))
            facts = "".join(f"<li>{esc(f[lang])}</li>" for f in c.get("funFacts", []))
            csights = [s for s in sights if s.get("countryId") == cid]
            same = [x for x in featured if x["continentId"] == c["continentId"] and x["id"] != cid]
            more = "".join(f'<li><a href="{ctry_url[lang][x["id"]]}"><span aria-hidden="true">{x.get("flagEmoji", "")}</span> {esc(x["name"][lang])}</a></li>' for x in same)
            body = f"""
<div class="context-bar" aria-label="{t["where"]}">
  <div class="wrap context-inner">
    <span class="ctx-chip">📍 {esc(cont["name"][lang])}</span>
    <span class="ctx-chip">🏛 {t["capital"]}: {esc(c["capital"][lang])}</span>
    <span class="ctx-chip era">👥 {fmt_pop(c["population"], lang)}</span>
    <a class="ctx-zoom" href="#where"><svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="7" cy="7" r="5" fill="none" stroke="currentColor" stroke-width="2"/><line x1="11" y1="11" x2="15" y2="15" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><line x1="5" y1="7" x2="9" y2="7" stroke="currentColor" stroke-width="2"/></svg><span class="lbl">{t["zoom_out"]}</span></a>
  </div>
</div>
<article>
  <header class="wrap article-hero">
    <span class="eyebrow"><span class="dot"></span>{t["eyebrow"]} · <a href="{cont_url[lang][cont["id"]]}">{esc(cont["name"][lang])}</a></span>
    <h1><span aria-hidden="true">{c.get("flagEmoji", "")}</span> {esc(name)}</h1>
    <p class="lead">{esc(c["summary"][lang])}</p>
  </header>
  <div class="wrap article-grid">
    <div class="article-body">
      <figure class="figure" id="where">
        <div class="chart-tabs" data-chart-tabs role="group" aria-label="{t["zoom_out"]}">{tabs}</div>
        {views}
        <figcaption>{t["map_policy"]}</figcaption>
      </figure>
      {note_html(cid, lang)}
      {f'<h2>{t["history"]}</h2><ol class="timeline">{hist}</ol>' if hist else ""}
      {f'<h2>{t["funfacts"]}</h2><ul class="funfacts">{facts}</ul>' if facts else ""}
      {f'<h2>{t["sights"]}</h2><div class="sights">{"".join(sight_card(s, lang) for s in csights)}</div>' if csights else ""}
      {cta(lang)}
      {sources_block(c.get("sources", []), c.get("lastChecked"), lang)}
      {f'<h2>{t["more_in"].format(c=esc(cont["name"][lang]))}</h2><ul class="module-chips atlas-chips">{more}</ul>' if more else ""}
    </div>
    <aside>
      <div class="factfile">
        <span class="mod-label">{t["facts"]}</span>
        <h3>{esc(name)}</h3>
        <dl>
          <dt>{t["capital"]}</dt><dd>{esc(c["capital"][lang])}</dd>
          <dt>{t["population"]}</dt><dd>{fmt_pop(c["population"], lang)}</dd>
          <dt>{t["area"]}</dt><dd>{fmt_int(c["areaKm2"], lang)} km²</dd>
          <dt>{t["languages"]}</dt><dd>{esc(c["languages"][lang])}</dd>
          <dt>{t["currency"]}</dt><dd>{esc(c["currency"][lang])}</dd>
        </dl>
        {compare_link(lang, c["id"])}
      </div>
    </aside>
  </div>
</article>
"""
            title = f"{name}: {t['atlas']}"
            desc = c["summary"][lang]
            p = OUT[lang] / cont_slug[lang][c["continentId"]] / slugify(name)
            p.mkdir(parents=True, exist_ok=True)
            (p / "index.html").write_text(front(title, desc, ctry_url[other[lang]][cid]) + body, encoding="utf-8")
            pages += 1

    print(f"Atlas: wrote {pages} page sources ({len(featured)} featured countries, {len(continents)} continents) and assets/atlas/world.svg")


if __name__ == "__main__":
    main()
