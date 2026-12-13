"""Prehistoric giants: compare an extinct animal with a living one, to scale, and see when it lived.

Data: data/prehistoric.json, exported by the apps repository (tools/shared/export_prehistory.py) from the
shared comparison catalogue (Animal Size measurements and artwork) and content/comparisons/prehistory.json
(dates, regions and sources). Artwork lives in /assets/prehistoric/.
"""
from __future__ import annotations

import json
from datetime import datetime, timedelta
from html import escape
from pathlib import Path

DATA = Path(__file__).parent / "data"
GIANTS = json.loads((DATA / "prehistoric.json").read_text())
ANIMALS, PARTNERS = GIANTS["animals"], GIANTS["partners"]
EARTH_YEARS = 4_540_000_000
FIRST = "tyrannosaurus-rex"


def route(lang):
    return "/de/tools/urzeit/" if lang == "de" else "/en/tools/prehistoric/"


def number(n, lang, digits=0):
    text = f"{n:,.{digits}f}"
    return text.replace(",", "·").replace(".", ",").replace("·", ".") if lang == "de" else text


def ago(years, lang):
    """'68 million years ago' / 'vor 68 Millionen Jahren' for a single age in years."""
    de = lang == "de"
    if years >= 1e9:
        value, unit = years / 1e9, ("Milliarden", "billion")
    elif years >= 1e6:
        value, unit = years / 1e6, ("Millionen", "million")
    else:
        value, unit = years, None
    digits = 0 if value >= 100 or value == int(value) else (1 if value >= 10 or round(value, 1) == value else 2)
    text = number(value, lang, digits)
    if unit:
        text += f" {unit[0] if de else unit[1]}"
        if de and value == 1:
            text = text.replace("Millionen", "Million").replace("Milliarden", "Milliarde")
    return text


def span(years, lang):
    """'68–66 million years ago' / 'vor 68 bis 66 Millionen Jahren'."""
    start, end = years
    de = lang == "de"
    same_unit = (start >= 1e6) == (end >= 1e6)
    if same_unit and start >= 1e6:
        unit = ago(start, lang).split(" ", 1)[1]
        a, b = ago(start, lang).split(" ")[0], ago(end, lang).split(" ")[0]
        return f"vor {a} bis {b} {unit} Jahren" if de else f"{a}–{b} {unit} years ago"
    return f"vor {ago(start, lang)} bis {ago(end, lang)} Jahren" if de else f"{ago(start, lang)} to {ago(end, lang)} years ago"


def earth_year(years, lang):
    """When something happened if Earth's whole history were squeezed into one calendar year."""
    de = lang == "de"
    seconds = years / EARTH_YEARS * 365 * 86400
    if years == 0:
        return "Punkt Mitternacht an Silvester" if de else "at the stroke of midnight on New Year’s Eve"
    if seconds < 60:
        s = number(seconds, lang, 1 if seconds < 10 else 0)
        return f"{s} Sekunden vor Mitternacht an Silvester" if de else f"{s} seconds before midnight on New Year’s Eve"
    moment = datetime(2026, 1, 1) - timedelta(seconds=seconds)
    if seconds < 86400:
        clock = moment.strftime("%H:%M") if de else moment.strftime("%-I:%M %p").lower()
        return f"um {clock} Uhr am 31. Dezember" if de else f"at {clock} on 31 December"
    months_de = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]
    if de:
        return f"am {moment.day}. {months_de[moment.month - 1]}"
    return f"on {moment.day} {moment.strftime('%B')}"


def _public(row, lang):
    keep = {k: row[k] for k in ("image", "aspect", "anchorY", "metric", "size", "lengthCm", "heightCm", "weightKg", "shape") if k in row}
    keep["name"] = row["name"][lang]
    return keep


def payload(lang):
    animals = {}
    for key, row in ANIMALS.items():
        start, end = row["years"]
        animals[key] = {**_public(row, lang), "latin": row["latin"], "partner": row["partner"],
                        "years": row["years"], "when": span(row["years"], lang),
                        "period": row["period"][lang], "region": row["region"][lang],
                        "earthYear": earth_year((start + end) / 2, lang), "sources": row["sources"]}
    partners = {key: _public(row, lang) for key, row in PARTNERS.items()}
    return {"animals": animals, "partners": partners}


def card(lang):
    de = lang == "de"
    return f'''  <a class="tool-card" href="{route(lang)}">
    <div class="tool-art"><img src="/assets/prehistoric/tyrannosaurus-rex.webp" alt=""><img src="/assets/prehistoric/african-bush-elephant.webp" alt=""></div>
    <span class="kicker">{"Urzeit" if de else "Prehistory"}</span>
    <h2>{"War Argentinosaurus länger als ein Blauwal?" if de else "Was Argentinosaurus longer than a blue whale?"}</h2>
    <p>{"Vergleiche zehn Urzeit-Riesen mit Tieren von heute, im selben Maßstab." if de else "Compare ten prehistoric giants with animals alive today, to scale."}</p>
    <span class="gold">{"Urzeit-Riesen vergleichen" if de else "Compare prehistoric giants"} →</span>
  </a>'''


def render(lang):
    de = lang == "de"
    def t(en, german):
        return german if de else en
    data = payload(lang)
    first = data["animals"][FIRST]
    partner = data["partners"][first["partner"]]
    animal_options = "".join(f'<option value="{k}"{" selected" if k == FIRST else ""}>{escape(v["name"])}</option>'
                             for k, v in sorted(data["animals"].items(), key=lambda kv: -kv[1]["years"][0]))
    partner_options = "".join(f'<option value="{k}"{" selected" if k == first["partner"] else ""}>{escape(v["name"])}</option>'
                              for k, v in data["partners"].items())
    sources = "".join(
        f'<li><strong>{escape(a["name"])}</strong> · {escape(a["when"])} · '
        + " · ".join(f'<a href="{escape(s["url"])}">{escape(s["label"])}</a>' for s in a["sources"]) + "</li>"
        for a in sorted(data["animals"].values(), key=lambda a: -a["years"][0]))
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", r"<")
    # Names and regions are slotted in as-is, so keep the sentence free of articles and cases.
    fallback = (f"{first['name']} · {first['when']} · {first['region']}. "
                + t(f"Compared with: {partner['name']}.", f"Im Vergleich mit: {partner['name']}."))
    return f'''<section class="night giant-lab">
      <div class="wrap">
        <a href="/{lang}/tools/">← {t("All tools", "Alle Werkzeuge")}</a>
        <h1>{t("How big were the prehistoric giants?", "Wie groß waren die Urzeit-Riesen?")}</h1>
        <p>{t("Put a giant from the past next to an animal alive today. Fossils only tell us so much, so sizes are estimates.", "Stell einen Riesen aus der Urzeit neben ein Tier von heute. Fossilien verraten nicht alles, deshalb sind die Größen Schätzungen.")}</p>
        <div class="giant-controls" hidden>
          <label>{t("Prehistoric animal", "Urzeit-Tier")}<select id="giant-animal">{animal_options}</select></label>
          <label>{t("Next to", "Daneben")}<select id="giant-partner">{partner_options}</select></label>
          <button type="button" class="giant-next">{t("Surprise me", "Überrasch mich")}</button>
        </div>
        <div class="giant-stage" role="img" aria-label="{escape(fallback)}">
          <div class="giant-ground"></div>
          <noscript><img class="giant-static" src="/assets/prehistoric/{first['image']}" alt=""></noscript>
        </div>
        <div class="giant-basis" role="group" aria-label="{t("Size estimate", "Größenschätzung")}" hidden>
          <button type="button" data-basis="0" aria-pressed="false">{t("Smallest estimate", "Kleinste Schätzung")}</button>
          <button type="button" data-basis="0.5" aria-pressed="true">{t("Middle", "Mitte")}</button>
          <button type="button" data-basis="1" aria-pressed="false">{t("Largest estimate", "Größte Schätzung")}</button>
        </div>
        <p class="giant-caption">{escape(fallback)}</p>
        <div class="giant-facts" hidden></div>
        <div class="giant-quiz" hidden>
          <h2></h2><div class="giant-options"></div>
          <div class="giant-answer" role="status"></div>
        </div>
        <div class="giant-time" hidden>
          <h2>{t("When did it live?", "Wann lebte es?")}</h2>
          <div class="giant-strip"><ol></ol></div>
          <p class="giant-year"></p>
          <a class="textlink" href="{"/de/tools/zeitreise/" if de else "/en/tools/timeline/"}">{t("Zoom out through all of Earth’s history", "Durch die ganze Erdgeschichte zoomen")} →</a>
        </div>
      </div>
    </section>
    <div class="wrap-narrow lab-notes">
      <details><summary>{t("Where the numbers come from", "Woher die Zahlen kommen")}</summary>
      <p>{t("Sizes and artwork come from Animal Size. Ranges show the smallest and largest estimates for adults. Living animals are shown at a typical adult male size. Dates and places link to museums and research.", "Größen und Bilder stammen von Animal Size (englischsprachig). Die Spannen zeigen die kleinste und größte Schätzung für erwachsene Tiere. Heutige Tiere sind in typischer Größe eines erwachsenen Männchens gezeigt. Die Links zu Zeit und Ort führen zu Museen und Forschung, meist auf Englisch.")}</p>
      <ul>{sources}</ul></details>
      <a class="textlink" href="https://animalsize.com/?a=tyrannosaurus-rex,african-bush-elephant">{t("Compare more animals on Animal Size", "Mehr Tiere bei Animal Size vergleichen (Englisch)")} ↗</a>
    </div>
    <script type="application/json" id="giant-data">{blob}</script>'''
