"""Bilingual Atlas area comparison, built from the same snapshot as the country pages."""
from html import escape
from math import sqrt
import json
from pathlib import Path

DATA = Path(__file__).parent / "data"
PLACES = json.loads((DATA / "countries.json").read_text())
OUTLINES = json.loads((DATA / "outlines.json").read_text())
POLICY = json.loads((DATA / "atlas_policy.json").read_text())
PAIR = ("DE", "CH")


def route(lang):
    return "/de/tools/laender/" if lang == "de" else "/en/tools/countries/"


def outline(code, color):
    shape = OUTLINES[code]
    primary = OUTLINES[PAIR[0]]
    factor = sqrt(PLACES[code]["km"] * primary["area"] / (PLACES[PAIR[0]]["km"] * shape["area"]))
    return (f'<svg aria-hidden="true" viewBox="0 0 {shape["w"]} {shape["h"]}" '
            f'height="{shape["h"]*factor/10:.2f}%" width="{shape["w"]*factor/20:.2f}%"><path fill-rule="evenodd" fill="{color}" d="{shape["d"]}"/></svg>')


def card(lang):
    de = lang == "de"
    return f'''  <a class="tool-card" href="{route(lang)}">
    <div class="tool-art">{outline("DE","#107970")}{outline("CH","#cc592f")}</div>
    <span class="kicker">Atlas</span>
    <h2>{"Wie oft passt die Fläche der Schweiz in die von Deutschland?" if de else "How many Switzerlands make one Germany?"}</h2>
    <p>{"Vergleiche zwei Länder im gleichen Flächenmaßstab." if de else "Compare two countries at the same area scale."}</p>
    <span class="gold">{"Länder vergleichen" if de else "Compare countries"} →</span>
  </a>'''


def render(lang):
    de = lang == "de"
    def t(en, german):
        return german if de else en
    places = {}
    for code, place in PLACES.items():
        note_id = "UA" if code == "RU" else code
        note = POLICY["notes"].get(note_id, {}).get(lang, "")
        if note and note_id not in POLICY["noNeedForSeeDifferently"]:
            note += " " + POLICY["seeDifferently"][lang]
        places[code] = {**place[lang], "km": place["km"], "shape": OUTLINES[code], "note": note,
                        "disputed": code in {"CN", "CN-TW", "IN", "PK", "MA", "EH", "PS", "IL", "XK", "RS", "CY", "SO", "UA", "RU", "FK", "AR"}}
    first, second = (places[code] for code in PAIR)
    ratio = f'{first["km"]/second["km"]:.2f}'
    fallback = t(f'Germany covers {first["km"]:,} km² and Switzerland covers {second["km"]:,} km². Germany has about {ratio} times the area. Enable JavaScript to choose another pair.',
                 f'Deutschland hat {first["km"]:,} km² und die Schweiz {second["km"]:,} km². Deutschland hat etwa die {ratio.replace(".", ",")}-fache Fläche. Aktiviere JavaScript für weitere Vergleiche.')
    if de:
        for place in (first, second):
            value = f'{place["km"]:,}'
            fallback = fallback.replace(value, value.replace(",", "."))
    data = json.dumps(places, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    atlas = t("/en/explore/atlas/", "/de/entdecken/atlas/")
    examples = []
    for a,b in (PAIR, ("KE","MG"), ("GL","AU"), ("JP","GB"), ("BR","IN"), ("SG","MC")):
        examples.append(f'<a href="?pair={a},{b}">{escape(places[a]["name"])} + {escape(places[b]["name"])}</a>')
    return f'''<section class="night geo">
  <div class="wrap">
    <a class="geo-back" href="/{lang}/tools/">← {t("All tools","Alle Werkzeuge")}</a>
    <h1>{t("Country size comparison","Ländergrößen vergleichen")}</h1>
    <p>{t("Choose two places. How many times does the smaller area fit into the larger one?", "Wähle zwei Orte. Wie oft passt die kleinere Fläche in die größere?")}</p>
    <div class="geo-live" hidden>
      <div class="geo-controls">
        <label>{t("First place","Erster Ort")}<select></select></label>
        <button type="button" class="geo-swap" aria-label="{t("Swap places","Orte tauschen")}">⇄</button>
        <label>{t("Second place","Zweiter Ort")}<select></select></label>
      </div>
      <div class="geo-stage">
        <svg role="img" aria-labelledby="area-description" viewBox="0 0 820 310">
          <title id="area-description"></title>
          <path fill="#79decc"></path><path fill="#ffcf77"></path>
        </svg>
        <div class="geo-labels"><div></div><div></div></div>
      </div>
      <div class="geo-modes">
        <button type="button" class="geo-over" aria-pressed="false">{t("Overlap","Übereinander")}</button>
        <button type="button" class="geo-squares" aria-pressed="false">{t("Show squares","Quadrate")}</button>
        <button type="button" class="geo-next">{t("Surprise me","Zufallspaar")}</button>
        <button type="button" class="geo-copy" hidden>{t("Copy link","Link kopieren")}</button>
      </div>
      <p class="geo-caption"></p><p class="geo-message" role="status"></p>
      <div class="geo-quiz">
        <h2>{t("Estimate the area ratio","Schätze das Flächenverhältnis")}</h2>
        <div class="geo-options"></div><p role="status"></p>
      </div>
      <div class="geo-notes"></div>
    </div>
    <noscript><p>{fallback}</p></noscript>
  </div>
</section>
<section class="cream geo-guide"><div class="wrap-narrow">
  <h2>{t("Try another pair","Weitere Vergleiche")}</h2>
  <div class="geo-pairs">{"".join(examples)}</div>
  <h2>{t("Why squares?","Warum Quadrate?")}</h2>
  <p>{t("A square twice as wide is also twice as tall. That gives it four times the area. Switch to squares to see how much space each place covers without the twists and turns of a coastline.", "Ein doppelt so breites Quadrat ist auch doppelt so hoch. Es hat also die vierfache Fläche. Mit Quadraten kannst du die Flächen ohne die vielen Buchten und Kurven einer Küste vergleichen.")}</p>
  <details><summary>{t("About the maps and numbers","Zu den Karten und Zahlen")}</summary>
    <p>{t("Areas in square kilometres come from the Explain my World Atlas. We resize each simplified map outline so its filled area represents that figure. Shapes and borders are approximate. Islands may be omitted. A dashed outline flags a boundary question. Read the note below the comparison.", "Die Flächen in Quadratkilometern stammen aus dem Explain my World Atlas. Wir skalieren jeden vereinfachten Umriss so, dass seine gefüllte Fläche diesem Wert entspricht. Formen und Grenzen sind angenähert. Inseln können fehlen. Ein gestrichelter Umriss weist auf eine Grenzfrage hin. Lies dazu den Hinweis unter dem Vergleich.")}</p>
    <p>{t("Map outlines adapted from", "Umrisse nach")} <a href="https://www.naturalearthdata.com/downloads/50m-cultural-vectors/50m-admin-0-details/">Natural Earth</a> · 1:50 000 000 {t("and", "und")} 1:10 000 000.</p>
    <p>{t("Ratios use the listed areas, including rounding in the source data. They compare surface area, not how many copies of one outline fit inside another. Open either place in the Atlas for more context.", "Wir rechnen mit den Flächenangaben aus dem Atlas, einschließlich möglicher Rundungen. Wir vergleichen die Fläche. Wie viele Umrisse tatsächlich ineinanderpassen, ist eine andere Frage. Mehr zu den Orten findest du im Atlas.")}</p>
  </details>
  <a class="gold" href="{atlas}">{t("Explore the world Atlas","Zum Weltatlas")} →</a>
</div></section>
<script id="area-data" type="application/json">{data}</script>'''
