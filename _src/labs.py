"""Learning activities shared by the tools directory, app pages and teacher pages."""
from html import escape
import json
from pathlib import Path
from . import worlds
from .classroom import LEVELS, lessons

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
    def t(en, de):
        return de if lang == "de" else en
    links = {a["id"]: a["urls"][lang] for a in json.loads((Path(__file__).parent / "data/comparisons.json").read_text())}
    rows = []
    for i, lesson in enumerate(lessons(lang), 1):
        key = lesson.key
        url = lesson.url if lesson.url.startswith(("/", "https://")) else links[lesson.url]
        label = t("Try online", "Online ausprobieren")
        if lang == "de" and lesson.english_only:
            label += " (Englisch)"
        lo, hi = lesson.ages
        age = t(f"Ages {lo}–{hi}", f"{lo}–{hi} Jahre")
        title = escape(lesson.title)
        rows.append(f'''<article class="lesson" id="sheet-{key}" data-min="{lo}" data-max="{hi}" data-level="{lesson.level}">
          <img width="108" height="90" src="/assets/{lesson.image}" alt="">
          <div class="lesson-body">
            <p class="lesson-meta">{age} · {LEVELS[lang][lesson.level]} · {lesson.minutes} min</p>
            <h3>{title}</h3><p>{escape(lesson.aim)}</p>
            <div class="lesson-links">
              <a href="/output/pdf/{key}-{lang}.pdf">{t("Worksheet", "Arbeitsblatt")}<span class="sr-only"> · {title}</span> · PDF ↓</a>
              <a href="{escape(url)}">{label}<span class="sr-only"> · {title}</span> →</a>
            </div>
            <details><summary>{t("Teaching notes", "Für den Unterricht")}<span class="sr-only"> · {title}</span></summary>
              <p><strong>{t("Materials", "Material")}</strong> · {escape(lesson.prep)}</p>
              <p><strong>{t("Follow-up", "Weiterdenken")}</strong> · {escape(lesson.follow_up)}</p>
              <a href="/output/pdf/explorers-{lang}.pdf#page={9+(i-1)//4}">{t("Answer key", "Lösungen")} · {t("page", "Seite")} {9+(i-1)//4} →</a>
            </details>
          </div>
        </article>''')
    return f'''<section class="cream classroom" id="worksheets"><div class="wrap collection">
      <span class="kicker">{t("Free to print · Ages 5–10", "Kostenlos zum Ausdrucken · 5–10 Jahre")}</span>
      <h2>{t("Choose an investigation", "Wählt einen Forschungsauftrag")}</h2>
      <p>{t("Each activity works offline. Children can draw, write or explain their ideas aloud. Print pages 1–8 for learners and keep pages 9–10 for the answers.", "Alle Aufgaben funktionieren ohne Bildschirm. Kinder können zeichnen, schreiben oder erzählen. Druckt die Seiten 1–8 für die Kinder aus. Auf den Seiten 9–10 stehen die Lösungen.")}</p>
      <a class="gold" href="/output/pdf/explorers-{lang}.pdf">{t("Full pack with answers", "Alle Blätter mit Lösungen")} · PDF ↓</a>
      <div class="lesson-filters" hidden>
        <label>{t("Age", "Alter")} <select id="lesson-age"><option value="">{t("All ages", "Alle")}</option>
          {''.join(f'<option>{a}</option>' for a in range(5, 11))}</select></label>
        <label>{t("Difficulty", "Schwierigkeit")} <select id="lesson-level"><option value="">{t("All levels", "Alle")}</option>
          {''.join(f'<option value="{i}">{label}</option>' for i,label in enumerate(LEVELS[lang]))}</select></label>
        <button type="button">{t("Reset", "Zurücksetzen")}</button>
        <span role="status"></span>
      </div>
      <div class="lesson-grid">{''.join(rows)}</div>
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
