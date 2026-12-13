"""Zoom out through time: Earth's history in seven nested views, from 4.54 billion years to the last 500.

Every view is a straight (linear) timeline ending today. Each lists the events that first become visible
at that zoom; its track also shows the older ones it contains. The page works without JavaScript (all
views are stacked); timeline.js turns them into tabs.

Data: data/timeline.json (events and sources) plus the ten animals in data/prehistoric.json.
"""
from __future__ import annotations

import json
from datetime import date
from html import escape
from pathlib import Path

from . import prehistory, worlds

DATA = Path(__file__).parent / "data"
TIMELINE = json.loads((DATA / "timeline.json").read_text())
EARTH = TIMELINE["earth"]
THIS_YEAR = date.today().year


def route(lang):
    return "/de/tools/zeitreise/" if lang == "de" else "/en/tools/timeline/"


def years_ago(event):
    if "ago" in event:
        return event["ago"]
    year = event["year"]
    return THIS_YEAR - year - (1 if year < 0 else 0)  # there is no year 0


def when(event, lang):
    de = lang == "de"
    ago = years_ago(event)
    if ago == 0:
        return "Heute" if de else "Today"
    if "year" in event:
        year = event["year"]
        label = (f"um {-year} v. Chr." if de else f"about {-year} BCE") if year < 0 else str(year)
        return f"{label} · " + (f"vor {prehistory.number(ago, lang)} Jahren" if de else f"{prehistory.number(ago, lang)} years ago")
    text = prehistory.ago(ago, lang)
    prefix = "vor etwa " if de and ago >= 1000 else ("vor " if de else ("about " if ago >= 1000 else ""))
    return f"{prefix}{text} Jahren" if de else f"{prefix}{text} years ago"


def events(lang):
    rows = []
    for e in TIMELINE["events"]:
        rows.append({**e, "ago": years_ago(e), "when": when(e, lang)})
    for key, animal in prehistory.ANIMALS.items():
        start, end = animal["years"]
        rows.append({
            "id": key, "ago": (start + end) / 2, "range": [start, end], "image": animal["image"],
            "title": animal["name"], "when": prehistory.span(animal["years"], lang),
            "text": {"en": f'{animal["period"]["en"]} · {animal["region"]["en"]}',
                     "de": f'{animal["period"]["de"]} · {animal["region"]["de"]}'},
            "tool": f"{prehistory.route(lang)}?a={key}&b={animal['partner']}",
            "sources": animal["sources"],
        })
    return sorted(rows, key=lambda r: -r["ago"])


def share(span, lang):
    """How much of Earth's history a view covers, as readable text."""
    percent = span / EARTH * 100
    digits = 0 if percent >= 1 else max(1, -int(f"{percent:e}".split("e")[1]))
    value = prehistory.number(round(percent, digits), lang, digits)
    if percent >= 99.9:
        return "Die ganze Erdgeschichte" if lang == "de" else "All of Earth’s history"
    return (f"Die letzten {value} % der Erdgeschichte" if lang == "de"
            else f"The last {value}% of Earth’s history")


def card(lang):
    de = lang == "de"
    return f'''  <a class="tool-card" href="{route(lang)}">
    <div class="tool-art tool-art-clock" aria-hidden="true"><span>🌍</span><span>🦕</span><span>🧒</span><span>🌕</span></div>
    <span class="kicker">{"Zeitreise" if de else "Timeline"}</span>
    <h2>{"Wäre die Erdgeschichte ein Jahr lang: Wann kämen wir Menschen?" if de else "If Earth’s history were one year, when would humans arrive?"}</h2>
    <p>{"Zoome von 4,54 Milliarden Jahren bis zu den letzten 500 Jahren." if de else "Zoom from 4.54 billion years down to the last 500."}</p>
    <span class="gold">{"Zeitreise starten" if de else "Start zooming"} →</span>
  </a>'''


def render(lang):
    de = lang == "de"
    def t(en, german):
        return german if de else en
    levels = TIMELINE["levels"]
    rows = events(lang)
    tabs, sections = [], []
    for i, level in enumerate(levels):
        span = level["span"]
        smaller = levels[i + 1]["span"] if i + 1 < len(levels) else -1
        inside = [r for r in rows if r["ago"] <= span]
        own = [r for r in inside if r["ago"] > smaller]
        dots, lanes = [], []
        for r in inside:
            left = 100 * (1 - r["ago"] / span)
            title = escape(r["title"][lang] if isinstance(r["title"], dict) else r["title"])
            mine = r in own
            if "range" in r and r["range"][0] <= span:
                a, b = (100 * (1 - y / span) for y in r["range"])
                if b - a > 0.6:
                    dots.append(f'<span class="tl-range{" own" if mine else ""}" style="left:{a:.3f}%;width:{b - a:.3f}%"></span>')
            if not mine:
                # Shown in full in a closer view; here it only shows how squeezed recent time is.
                dots.append(f'<span class="tl-tick" style="left:{left:.3f}%"></span>')
                continue
            # Dots closer than 2% would overlap: stack them in lanes.
            lane = next((i for i, last in enumerate(lanes) if left - last >= 2), len(lanes))
            if lane == len(lanes):
                lanes.append(left)
            lanes[lane] = left
            dots.append(f'<a class="tl-dot" href="#ev-{level["id"]}-{r["id"]}" style="left:{left:.3f}%;bottom:{lane * 16 - 7}px" '
                        f'title="{title}"><span class="sr">{title}</span></a>')
        items = []
        for r in own:
            title = r["title"][lang] if isinstance(r["title"], dict) else r["title"]
            art = (f'<img src="/assets/prehistoric/{r["image"]}" alt="" loading="lazy">' if "image" in r
                   else f'<span class="tl-icon" aria-hidden="true">{r.get("icon", "•")}</span>')
            links = []
            if "tool" in r:
                links.append(f'<a href="{escape(r["tool"])}">{t("Compare its size", "Größe vergleichen")} →</a>')
            if "link" in r:
                links.append(f'<a href="{escape(r["link"][lang])}">{t("Read the story", "Zur Geschichte")} →</a>')
            if r.get("app"):
                links.append(f'<a href="{worlds.route(r["app"], lang)}">{t("Explore in", "Entdecken in")} {worlds.name(r["app"], lang)} →</a>')
            sources = " · ".join(f'<a href="{escape(s["url"])}">{escape(s["label"])}</a>' for s in r.get("sources", []))
            earth_year = prehistory.earth_year(r["ago"], lang)
            items.append(f'''<li class="tl-event" id="ev-{level["id"]}-{r["id"]}">
            {art}<div><p class="tl-when">{escape(r["when"])}</p><h3>{escape(title)}</h3><p>{escape(r["text"][lang])}</p>
            <p class="tl-year">{t("On Earth’s one-year calendar:", "Im Erdgeschichte-Kalender:")} <strong>{escape(earth_year)}</strong></p>
            {f'<p class="tl-links">{" ".join(links)}</p>' if links else ""}
            {f'<p class="tl-sources">{t("Source", "Quelle")}: {sources}</p>' if sources else ""}</div></li>''')
        window = max(0.4, 100 * span / EARTH)
        start_label = prehistory.ago(span, lang)
        tabs.append(f'<button type="button" role="tab" id="tab-{level["id"]}" aria-controls="lvl-{level["id"]}" '
                    f'aria-selected="{"true" if i == 0 else "false"}" data-level="{level["id"]}">{escape(level["title"][lang])}</button>')
        sections.append(f'''<section class="tl-level" id="lvl-{level["id"]}" role="tabpanel" aria-labelledby="tab-{level["id"]}" data-level="{level["id"]}">
          <h2>{escape(level["title"][lang])}</h2>
          <div class="tl-ribbon"><span style="width:{window:.3f}%"></span></div>
          <p class="tl-share">{share(span, lang)}</p>
          <div class="tl-track" style="height:{34 + 16 * max(0, len(lanes) - 1)}px">{"".join(dots)}</div>
          <div class="tl-axis" aria-hidden="true"><span>{t(f"{start_label} years ago", f"vor {start_label} Jahren")}</span><span>{t("today", "heute")}</span></div>
          <ol class="tl-events">{"".join(items)}</ol>
        </section>''')
    return f'''<section class="night tl-lab">
      <div class="wrap">
        <a href="/{lang}/tools/">← {t("All tools", "Alle Werkzeuge")}</a>
        <h1>{t("Zoom out through time", "Zeitreise durch die Erdgeschichte")}</h1>
        <p>{t("Earth is 4.54 billion years old. Squeeze all of that into one calendar year, and see when everything happened.", "Die Erde ist 4,54 Milliarden Jahre alt. Quetsch das alles in ein Kalenderjahr und sieh nach, wann was passiert ist.")}</p>
        <div class="tl-tabs" role="tablist" aria-label="{t("Zoom level", "Zoomstufe")}" hidden>{"".join(tabs)}</div>
        <div class="tl-zoom" hidden>
          <button type="button" class="tl-out">− {t("Zoom out", "Herauszoomen")}</button>
          <button type="button" class="tl-in">+ {t("Zoom in", "Hineinzoomen")}</button>
        </div>
        {"".join(sections)}
      </div>
    </section>
    <div class="wrap-narrow lab-notes">
      <details><summary>{t("How the one-year calendar works", "So funktioniert der Erdgeschichte-Kalender")}</summary>
      <p>{t("Earth formed at the first moment of 1 January and today is the stroke of midnight on New Year’s Eve. One day stands for about 12.4 million years, one second for about 144 years. Dates for prehistoric animals use the middle of the time they lived.", "Die Erde entsteht im ersten Moment des 1. Januar, heute ist Punkt Mitternacht an Silvester. Ein Tag steht für etwa 12,4 Millionen Jahre, eine Sekunde für etwa 144 Jahre. Bei Urzeit-Tieren zählt die Mitte ihrer Lebenszeit.")}</p></details>
      <a class="textlink" href="{prehistory.route(lang)}">{t("Compare prehistoric giants with animals today", "Urzeit-Riesen mit heutigen Tieren vergleichen")} →</a>
    </div>'''
