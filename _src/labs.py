"""Learning activities shared by the tools directory, app pages and teacher pages."""
from html import escape
import json
from pathlib import Path
from . import worlds

PLANETS = json.loads((Path(__file__).parent / "data/labs.json").read_text())["planets"]


def route(lang):
    return "/de/tools/planeten/" if lang == "de" else "/en/tools/planets/"


def teachers(lang):
    return "/de/eltern-lehrkraefte/" if lang == "de" else "/en/parents-teachers/"


def card(lang):
    de = lang == "de"
    return f'''  <a class="tool-card" href="{route(lang)}">
    <div class="tool-art"><img src="/assets/planets/earth.png" style="width:16%" alt=""><img src="/assets/planets/jupiter.png" alt=""></div>
    <span class="kicker">{worlds.name("space", lang)}</span>
    <h2>{"Wie viele Erden passen nebeneinander über Jupiter?" if de else "How many Earths fit across Jupiter?"}</h2>
    <p>{"Wähle zwei Planeten. Schätze zuerst und miss dann mit einer Reihe kleiner Planeten nach." if de else "Pick two planets. Make a guess, then measure one with a row of the other."}</p>
    <span class="gold">{"Planeten vergleichen" if de else "Compare planets"} →</span>
  </a>'''


def sheets(lang):
    de = lang == "de"
    tasks = [
        ("whale", "blue-whale", "How long is a whale?", "Wie lang ist ein Wal?", "Measure with buses and cars.", "Mit Bussen und Autos messen.", "whale-bus"),
        ("dogs", "great-dane", "Up to my shoulder", "Bis zur Schulter", "Compare heights on one scale.", "Schulterhöhen am Maßstab ablesen.", "dog-heights"),
        ("giants", "tyrannosaurus-rex", "Weighing a dinosaur", "Wie schwer war ein Dino?", "Read and compare weight ranges.", "Gewichtsspannen vergleichen.", "dinosaur-elephant"),
        ("planets", "jupiter", "A ruler made of Earths", "Die Erde als Lineal", "Measure a planet across its centre.", "Den Durchmesser eines Planeten messen.", None),
    ]
    links = {a["id"]: a["urls"][lang] for a in json.loads((Path(__file__).parent / "data/comparisons.json").read_text())}
    rows = []
    for key, image, en, german, tip, hinweis, task in tasks:
        src = "/assets/planets/jupiter.png" if not task else f"/assets/tools/{image}.webp"
        url = escape(links[task]) if task else route(lang)
        if key == "dogs":
            url = links[task].split("?")[0] + "#b=chihuahua:m,beagle:m,great-dane:m"
        label = ("Online ausprobieren" if de else "Try online") + (" (Englisch)" if de and key in ("whale", "giants") else "")
        rows.append(f'''<article class="listing" id="sheet-{key}">
          <img width="80" height="80" style="object-fit:contain" src="{src}" alt="">
          <div><h3>{german if de else en}</h3><p>{hinweis if de else tip}</p>
          <a href="{url}">{label} →</a></div>
          <a class="gold" href="/output/pdf/{key}-{lang}.pdf">{"Arbeitsblatt" if de else "Worksheet"} · PDF ↓</a></article>''')
    return f'''<section class="cream" id="worksheets"><div class="wrap collection">
      <span class="kicker">{"Zum Ausdrucken · 10 Minuten pro Aufgabe" if de else "Print and play · 10 minutes each"}</span>
      <h2>{"Vier Arbeitsblätter für neugierige Kinder" if de else "Four investigations to print"}</h2>
      <p>{"Ihr braucht einen Stift und einen Papierstreifen. Die Kinder können zeichnen, schreiben oder ihre Antwort zeigen. Im Paket stehen die Lösungen auf Seite 5." if de else "Bring a pencil and a strip of paper. Children can draw, write or point to show their answers. The pack includes a teacher’s key on page 5."}</p>
      <a class="gold" href="/output/pdf/explorers-{lang}.pdf">{"Alle Blätter mit Lösungen" if de else "Full pack with answers"} · PDF ↓</a>
      {''.join(rows)}
    </div></section>'''


def planet_lab(lang):
    de = lang == "de"
    def t(en, german):
        return german if de else en
    def select(label, selected):
        options = "".join(f'<option value="{key}" data-km="{p["km"]}"{" selected" if key == selected else ""}>{escape(p["name"][lang])}</option>'
                          for key, p in PLANETS.items())
        return f'<label>{label}<select>{options}</select></label>'
    rows = "".join(f'<li><a href="{escape(p["source"])}">{p["name"][lang]}</a> · {format(p["km"], ",").replace(",", "." if de else ",")} km</li>' for p in PLANETS.values())
    return f'''<section class="night planet-lab">
      <div class="wrap">
        <a href="/{lang}/tools/">← {t("All tools","Alle Werkzeuge")}</a>
        <h1>{t("How big are the planets?", "Wie groß sind die Planeten?")}</h1>
        <p>{t("Compare the distance across each planet through its centre. That’s its diameter.", "Vergleiche die Strecke von Rand zu Rand durch die Mitte. Das ist der Durchmesser.")}</p>
        <div class="planet-controls" hidden>
          {select(t("First planet","Erster Planet"),"earth")}
          {select(t("Second planet","Zweiter Planet"),"jupiter")}
          <button type="button" class="planet-next">{t("Surprise me","Überrasch mich")}</button>
        </div>
        <div class="planet-stage" aria-hidden="true">
          <div><img src="/assets/planets/earth.png" alt=""></div>
          <div><img src="/assets/planets/jupiter.png" alt=""></div>
        </div>
        <p class="planet-caption">{t("Earth and Jupiter · Diameters to scale. Rings and distances are not shown.", "Erde und Jupiter · Durchmesser im selben Maßstab. Ringe und Abstände sind ausgeblendet.")}</p>
        <div class="planet-quiz" hidden>
          <h2></h2><div class="planet-options"></div>
          <div class="planet-answer" role="status"></div>
          <button type="button" class="planet-count">{t("Show me the row", "Zeig mir die Reihe")}</button>
        </div>
      </div>
    </section>
    <div class="wrap-narrow lab-notes">
      <details><summary>{t("All eight diameters and further reading","Alle acht Durchmesser und mehr zum Nachlesen")}</summary>
      <p>{t("Rounded mean diameters from Explain my World Space. Follow each link to NASA for more about that planet.", "Gerundete mittlere Durchmesser aus Explain my World Weltraum. Die Links führen zu den englischen Planetenseiten der NASA.")}</p><ul>{rows}</ul></details>
      <a class="textlink" href="/output/pdf/planets-{lang}.pdf">{t("Print the planet worksheet","Planeten-Arbeitsblatt ausdrucken")} · PDF ↓</a>
    </div>
    <section class="cream"><div class="wrap spread">
      <div><span class="kicker">{worlds.name("space",lang)}</span>
      <h2>{t("What’s under those clouds?", "Was steckt unter den Wolken?")}</h2>
      <p>{t("Find Saturn in the Space app and look inside. Which layer would you reach first?", "Suche Saturn in der Weltraum-App und schau hinein. Welche Schicht erreichst du zuerst?")}</p>
      <a class="textlink" href="{worlds.route('space', lang)}">{t("Explore the Space app","Die Weltraum-App entdecken")} →</a></div>
      <img class="postcard" src="/assets/worlds/planet-card-560.webp" alt="{t('Inside Saturn','Saturn im Querschnitt')}" loading="lazy">
    </div></section>'''
