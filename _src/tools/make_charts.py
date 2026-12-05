#!/usr/bin/env python3
"""Generate the bilingual SVG charts used in the dossiers.

Run:  python3 _src/tools/make_charts.py   (then python3 build.py)

Charts are written to _src/partials/charts/<name>-<lang>.svg. All labels live
in this file, so one chart design serves both languages (no text baked into
raster images). Colours come from CSS variables, so charts follow light/dark.
"""
from __future__ import annotations

import pathlib

OUT = pathlib.Path(__file__).resolve().parents[1] / "partials" / "charts"
OUT.mkdir(parents=True, exist_ok=True)


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def fmt_num(x: float, lang: str) -> str:
    s = f"{x:g}"
    return s.replace(".", ",") if lang == "de" else s


# ---------------------------------------------------------------- species chart
# (label_en, label_de, start_mya, end_mya, group, dashed_start_mya or None)
# group: a = early upright walkers / australopiths, p = Paranthropus, h = Homo, s = us
SPECIES = [
    ("Sahelanthropus", "Sahelanthropus", 7.2, 6.8, "a", None),
    ("Orrorin", "Orrorin", 6.1, 5.7, "a", None),
    ("Ardipithecus", "Ardipithecus", 5.8, 4.4, "a", None),
    ("Australopithecus anamensis", "Australopithecus anamensis", 4.2, 3.8, "a", None),
    ("Au. afarensis (“Lucy”)", "Au. afarensis („Lucy“)", 3.9, 2.9, "a", None),
    ("Paranthropus", "Paranthropus", 2.7, 1.2, "p", None),
    ("Early Homo / H. habilis", "Früher Homo / H. habilis", 2.8, 1.4, "h", None),
    ("Homo erectus", "Homo erectus", 2.0, 0.11, "h", None),
    ("Neanderthals", "Neandertaler", 0.4, 0.04, "h", None),
    ("Denisovans", "Denisova-Menschen", 0.3, 0.03, "h", 1.0),
    ("Homo naledi", "Homo naledi", 0.335, 0.236, "h", None),
    ("H. floresiensis (“Hobbit”)", "H. floresiensis („Hobbit“)", 0.1, 0.05, "h", 0.7),
    ("Homo luzonensis", "Homo luzonensis", 0.067, 0.05, "h", None),
    ("Homo sapiens (us)", "Homo sapiens (wir)", 0.3, 0.0, "s", None),
]
GROUP_COLOR = {"a": "var(--knowledge)", "p": "var(--muted)", "h": "var(--germany)", "s": "var(--history)"}

SPECIES_TXT = {
    "en": {
        "mya": "million years ago", "today": "today",
        "full_title": "Seven million years of the human family",
        "zoom_title": "Zoomed in: the last million years",
        "legend": [("a", "Early upright walkers"), ("p", "Paranthropus"), ("h", "Genus Homo"), ("s", "Us")],
        "dashed": "dashed = possible earlier relatives",
        "desc_full": "Bar chart of hominin species over the last seven million years. Several species often lived at the same time.",
        "desc_zoom": "Bar chart of human species in the last million years. Around 100,000 years ago several human species lived at the same time.",
    },
    "de": {
        "mya": "Millionen Jahre vor heute", "today": "heute",
        "full_title": "Sieben Millionen Jahre Menschenfamilie",
        "zoom_title": "Herangezoomt: die letzte Million Jahre",
        "legend": [("a", "Frühe Aufrechtgeher"), ("p", "Paranthropus"), ("h", "Gattung Homo"), ("s", "Wir")],
        "dashed": "gestrichelt = mögliche frühere Verwandte",
        "desc_full": "Balkendiagramm der Arten der Menschenfamilie in den letzten sieben Millionen Jahren. Oft lebten mehrere Arten gleichzeitig.",
        "desc_zoom": "Balkendiagramm der Menschenarten in der letzten Million Jahre. Vor rund 100.000 Jahren lebten mehrere Menschenarten gleichzeitig.",
    },
}


def species_chart(lang: str, max_mya: float, ticks: list[float], key: str) -> str:
    t = SPECIES_TXT[lang]
    rows = [s for s in SPECIES if s[3] < max_mya]
    W, left, right, top, row_h = 760, 210, 24, 62, 26
    H = top + len(rows) * row_h + 70
    plot_w = W - left - right

    def x(mya: float) -> float:
        return left + (max_mya - min(mya, max_mya)) / max_mya * plot_w

    title = t["full_title"] if key == "full" else t["zoom_title"]
    desc = t["desc_full"] if key == "full" else t["desc_zoom"]
    out = [
        f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="sp-{key}-t sp-{key}-d">',
        f'<title id="sp-{key}-t">{esc(title)}</title><desc id="sp-{key}-d">{esc(desc)}</desc>',
        f'<text class="c-title" x="{left}" y="24">{esc(title)}</text>',
    ]
    # legend
    lx = left
    for g, label in t["legend"]:
        out.append(f'<rect x="{lx}" y="36" width="12" height="12" rx="3" fill="{GROUP_COLOR[g]}"/>')
        out.append(f'<text class="c-small" x="{lx + 17}" y="46">{esc(label)}</text>')
        lx += 17 + len(label) * 6.6 + 18
    # grid + ticks
    base_y = top + len(rows) * row_h + 6
    for tk in ticks:
        gx = x(tk)
        out.append(f'<line class="c-grid" x1="{gx:.1f}" y1="{top - 6}" x2="{gx:.1f}" y2="{base_y}"/>')
        label = t["today"] if tk == 0 else fmt_num(tk, lang)
        out.append(f'<text class="c-tick" x="{gx:.1f}" y="{base_y + 18}" text-anchor="middle">{label}</text>')
    out.append(f'<text class="c-small" x="{left + plot_w / 2:.1f}" y="{base_y + 40}" text-anchor="middle">{esc(t["mya"])}</text>')
    # bars
    for i, (en, de, start, end, g, dashed) in enumerate(rows):
        label = en if lang == "en" else de
        cy = top + i * row_h + row_h / 2
        out.append(f'<text class="c-label{" c-us" if g == "s" else ""}" x="{left - 10}" y="{cy + 4:.1f}" text-anchor="end">{esc(label)}</text>')
        x1, x2 = x(start), x(end)
        if dashed and dashed > start:
            out.append(
                f'<line x1="{x(dashed):.1f}" y1="{cy:.1f}" x2="{x1:.1f}" y2="{cy:.1f}" stroke="{GROUP_COLOR[g]}" '
                f'stroke-width="3" stroke-dasharray="3 5" stroke-linecap="round" opacity=".7"/>'
            )
        w = max(x2 - x1, 5)
        out.append(f'<rect x="{x1:.1f}" y="{cy - 8:.1f}" width="{w:.1f}" height="16" rx="5" fill="{GROUP_COLOR[g]}"/>')
    out.append(f'<text class="c-small" x="{W - right}" y="{base_y + 40}" text-anchor="end" font-style="italic">{esc(t["dashed"])}</text>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- brain sizes
BRAINS = [  # en, de, cm3 (approximate average), colour
    ("Chimpanzee", "Schimpanse", 400, "var(--muted)"),
    ("Au. afarensis", "Au. afarensis", 450, "var(--knowledge)"),
    ("Homo habilis", "Homo habilis", 610, "var(--germany)"),
    ("Homo erectus", "Homo erectus", 900, "var(--germany)"),
    ("H. floresiensis", "H. floresiensis", 420, "var(--germany)"),
    ("Neanderthals", "Neandertaler", 1450, "var(--germany)"),
    ("Homo sapiens", "Homo sapiens", 1350, "var(--history)"),
]
BRAIN_TXT = {
    "en": {"title": "How big were their brains?", "unit": "cm³ (approximate average)",
           "desc": "Bar chart of average brain volume. Chimpanzee about 400, Lucy's species about 450, Homo habilis about 610, Homo erectus about 900, the 'Hobbit' about 420, Neanderthals about 1450 and Homo sapiens about 1350 cubic centimetres."},
    "de": {"title": "Wie groß waren ihre Gehirne?", "unit": "cm³ (ungefährer Durchschnitt)",
           "desc": "Balkendiagramm des durchschnittlichen Gehirnvolumens. Schimpanse etwa 400, Lucys Art etwa 450, Homo habilis etwa 610, Homo erectus etwa 900, der „Hobbit“ etwa 420, Neandertaler etwa 1450 und Homo sapiens etwa 1350 Kubikzentimeter."},
}


def brain_chart(lang: str) -> str:
    t = BRAIN_TXT[lang]
    W, left, top, row_h, maxv = 640, 140, 50, 34, 1600
    H = top + len(BRAINS) * row_h + 30
    plot_w = W - left - 70
    out = [
        f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="br-t br-d">',
        f'<title id="br-t">{esc(t["title"])}</title><desc id="br-d">{esc(t["desc"])}</desc>',
        f'<text class="c-title" x="{left}" y="22">{esc(t["title"])}</text>',
        f'<text class="c-small" x="{left}" y="40">{esc(t["unit"])}</text>',
    ]
    for i, (en, de, v, col) in enumerate(BRAINS):
        cy = top + i * row_h + row_h / 2
        w = v / maxv * plot_w
        label = en if lang == "en" else de
        out.append(f'<text class="c-label" x="{left - 10}" y="{cy + 5:.1f}" text-anchor="end">{esc(label)}</text>')
        out.append(f'<rect x="{left}" y="{cy - 10:.1f}" width="{w:.1f}" height="20" rx="6" fill="{col}"/>')
        num = f"{v:,}".replace(",", "." if lang == "de" else ",")
        out.append(f'<text class="c-value" x="{left + w + 8:.1f}" y="{cy + 5:.1f}">~{num}</text>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- Earth as one day
EARTH_TXT = {
    "en": {
        "title": "If Earth's 4.5-billion-year history were one day…",
        "zoom": "…the human story fits into the last 3 minutes",
        "events": [("00:00", "Earth forms"), ("~05:30", "First life"), ("22:47", "First dinosaurs"), ("23:39", "Dinosaurs die out")],
        "zevents": [("23:57:47", "First upright walkers"), ("23:59:07", "First Homo"), ("23:59:54", "Homo sapiens")],
        "desc": "Earth's history compressed into 24 hours: life appears around 5:30 in the morning, dinosaurs at 22:47, they die out at 23:39. The first upright-walking human relatives appear at 23:57:47, Homo sapiens only 6 seconds before midnight.",
    },
    "de": {
        "title": "Wäre die 4,5 Milliarden Jahre lange Erdgeschichte ein Tag …",
        "zoom": "… passt die Menschengeschichte in die letzten 3 Minuten",
        "events": [("00:00", "Die Erde entsteht"), ("~05:30", "Erstes Leben"), ("22:47", "Erste Dinosaurier"), ("23:39", "Dinosaurier sterben aus")],
        "zevents": [("23:57:47", "Erste Aufrechtgeher"), ("23:59:07", "Erster Homo"), ("23:59:54", "Homo sapiens")],
        "desc": "Die Erdgeschichte auf 24 Stunden verkürzt: Leben entsteht gegen 5:30 Uhr morgens, Dinosaurier um 22:47 Uhr, sie sterben um 23:39 Uhr aus. Die ersten aufrecht gehenden Verwandten des Menschen erscheinen um 23:57:47 Uhr, Homo sapiens erst 6 Sekunden vor Mitternacht.",
    },
}


def earth_day(lang: str) -> str:
    t = EARTH_TXT[lang]
    W, x0, x1 = 760, 30, 730
    out = [
        f'<svg class="chart" viewBox="0 0 {W} 290" role="img" aria-labelledby="ed-t ed-d">',
        f'<title id="ed-t">{esc(t["title"])}</title><desc id="ed-d">{esc(t["desc"])}</desc>',
        f'<text class="c-title" x="{x0}" y="24">{esc(t["title"])}</text>',
        f'<rect x="{x0}" y="72" width="{x1 - x0}" height="18" rx="9" fill="var(--line)"/>',
    ]
    hours = [0, 5.5, 22 + 47 / 60, 23 + 39 / 60]
    # (clock_y, label_y, anchor) per event: three above the bar, the last one below
    place = [(46, 60, "start"), (46, 60, "middle"), (46, 60, "end"), (110, 124, "end")]
    zx = x1 - 2
    # zoom wedge first, so labels draw on top of it
    out.append(f'<line x1="{zx}" y1="90" x2="{zx}" y2="134" stroke="var(--history)" stroke-width="1.5"/>')
    out.append(f'<path d="M{zx},134 L{x0},180 L{x1},180 Z" fill="var(--history-soft)" opacity=".7"/>')
    for (clock, label), h, (cy, ly, anchor) in zip(t["events"], hours, place):
        ex = x0 + (x1 - x0) * h / 24
        out.append(f'<circle cx="{ex:.1f}" cy="81" r="6" fill="var(--knowledge)" stroke="var(--paper)" stroke-width="2"/>')
        out.append(f'<text class="c-tick" x="{ex:.1f}" y="{cy}" text-anchor="{anchor}">{clock}</text>')
        out.append(f'<text class="c-small" x="{ex:.1f}" y="{ly}" text-anchor="{anchor}">{esc(label)}</text>')
    out.append(f'<rect x="{x0}" y="180" width="{x1 - x0}" height="18" rx="9" fill="var(--history-soft)" stroke="var(--history)" stroke-width="1"/>')
    out.append(f'<text class="c-small" x="{x0}" y="168" font-style="italic">{esc(t["zoom"])}</text>')
    out.append(f'<text class="c-tick" x="{x0}" y="216">23:57:00</text><text class="c-tick" x="{x1}" y="216" text-anchor="end">24:00</text>')
    secs = [47, 127, 174]  # seconds after 23:57:00
    for (clock, label), s in zip(t["zevents"], secs):
        ex = x0 + (x1 - x0) * s / 180
        anchor = "end" if ex > 640 else "middle"
        col = "var(--history)" if s == 174 else "var(--germany)"
        out.append(f'<circle cx="{ex:.1f}" cy="189" r="6" fill="{col}" stroke="var(--paper)" stroke-width="2"/>')
        out.append(f'<text class="c-tick" x="{ex:.1f}" y="246" text-anchor="{anchor}">{clock}</text>')
        out.append(f'<text class="c-label" x="{ex:.1f}" y="264" text-anchor="{anchor}">{esc(label)}</text>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- Out of Africa routes (schematic)
ROUTE_TXT = {
    "en": {
        "title": "How Homo sapiens spread around the world",
        "note": "Schematic, not to scale. Dates are the earliest broadly accepted evidence and are still debated.",
        "nodes": {"africa": ("Africa", "300,000 years ago"), "levant": ("Middle East", "from ~190,000 (early visits)"),
                  "asia": ("Asia", "by ~50,000"), "europe": ("Europe", "by ~45,000"),
                  "australia": ("Australia", "by ~50,000"), "americas": ("Americas", "by ~21,000")},
        "mix": "Mixing with Neanderthals ~47,000 years ago",
        "desc": "Schematic map: Homo sapiens appears in Africa about 300,000 years ago, spreads through the Middle East, reaches Asia and Australia by about 50,000 years ago, Europe by about 45,000 and the Americas by about 21,000 years ago.",
    },
    "de": {
        "title": "Wie sich Homo sapiens über die Welt verbreitete",
        "note": "Schematisch, nicht maßstabsgetreu. Die Daten sind die frühesten weithin akzeptierten Belege und werden weiter diskutiert.",
        "nodes": {"africa": ("Afrika", "vor 300.000 Jahren"), "levant": ("Naher Osten", "ab ~190.000 (frühe Vorstöße)"),
                  "asia": ("Asien", "bis ~50.000"), "europe": ("Europa", "bis ~45.000"),
                  "australia": ("Australien", "bis ~50.000"), "americas": ("Amerika", "bis ~21.000")},
        "mix": "Vermischung mit Neandertalern vor ~47.000 Jahren",
        "desc": "Schematische Karte: Homo sapiens entsteht vor etwa 300.000 Jahren in Afrika, verbreitet sich über den Nahen Osten, erreicht Asien und Australien bis vor etwa 50.000 Jahren, Europa bis vor etwa 45.000 und Amerika bis vor etwa 21.000 Jahren.",
    },
}
NODES = {  # x, y: schematic, Pacific-centred so the route to the Americas runs east via Beringia
    "europe": (270, 90), "levant": (390, 185), "africa": (290, 290),
    "asia": (540, 105), "australia": (580, 300), "americas": (680, 210),
}
EDGES = [("africa", "levant"), ("levant", "europe"), ("levant", "asia"), ("asia", "australia"), ("asia", "americas")]


def routes(lang: str) -> str:
    t = ROUTE_TXT[lang]
    out = [
        '<svg class="chart" viewBox="0 0 760 380" role="img" aria-labelledby="rt-t rt-d">',
        f'<title id="rt-t">{esc(t["title"])}</title><desc id="rt-d">{esc(t["desc"])}</desc>',
        '<defs><marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
        '<path d="M0,0 L10,5 L0,10 z" fill="var(--history)"/></marker></defs>',
        f'<text class="c-title" x="24" y="26">{esc(t["title"])}</text>',
    ]
    for a, b in EDGES:
        (ax, ay), (bx, by) = NODES[a], NODES[b]
        # stop the line just outside each box so the arrowhead stays visible
        dx, dy = bx - ax, by - ay
        length = (dx * dx + dy * dy) ** 0.5
        def edge(px, py, sign):
            # distance from box centre to its border along the line (boxes ~150x52)
            k = min(80 / abs(dx) if dx else 1e9, 30 / abs(dy) if dy else 1e9)
            return px + sign * dx * k, py + sign * dy * k
        sx, sy = edge(ax, ay, 1)
        ex, ey = edge(bx, by, -1)
        mx, my = (sx + ex) / 2, (sy + ey) / 2 - 14
        d = f"M{sx:.0f},{sy:.0f} Q{mx:.0f},{my:.0f} {ex:.0f},{ey:.0f}"
        out.append(f'<path d="{d}" fill="none" stroke="var(--history)" stroke-width="3" stroke-dasharray="7 6" marker-end="url(#arr)" opacity=".85"/>')
    for key, (nx, ny) in NODES.items():
        name, when = t["nodes"][key]
        big = key == "africa"
        w = 150 if not big else 170
        out.append(f'<g transform="translate({nx - w / 2:.0f} {ny - 26})">'
                   f'<rect width="{w}" height="52" rx="12" fill="{"var(--history-soft)" if big else "var(--surface)"}" stroke="{"var(--history)" if big else "var(--line-strong)"}"/>'
                   f'<text class="c-label" x="{w / 2}" y="22" text-anchor="middle">{esc(name)}</text>'
                   f'<text class="c-small" x="{w / 2}" y="40" text-anchor="middle">{esc(when)}</text></g>')
    out.append(f'<text class="c-small" x="24" y="190" font-style="italic">{esc(t["mix"])} ↔</text>')
    out.append(f'<text class="c-small" x="24" y="366" font-style="italic">{esc(t["note"])}</text>')
    out.append("</svg>")
    return "\n".join(out)


# ================================================================ DOGS DOSSIER
# ---------------------------------------------------------------- dog timeline (two zoom levels)
# (years_ago, en, de, kind) kind: g = genetic estimate (range), d = dog find, w = world, h = human-made breeds
DOG_EVENTS_FULL = [
    ((40000, 23000), "Dogs and wolves split (genetic estimates)", "Trennung von Hund und Wolf (genetische Schätzungen)", "g"),
    (20000, "Peak of the last Ice Age", "Höhepunkt der letzten Eiszeit", "w"),
    (15800, "Oldest dog DNA (Pınarbaşı, Türkiye)", "Älteste Hunde-DNA (Pınarbaşı, Türkei)", "d"),
    (14000, "Bonn-Oberkassel puppy, cared for while ill", "Welpe von Bonn-Oberkassel, im Krankheitsfall gepflegt", "d"),
    (11500, "Farming begins", "Beginn der Landwirtschaft", "w"),
    (10000, "Dogs in the Americas", "Hunde in Amerika", "d"),
    (9500, "Sled dogs in Arctic Siberia", "Schlittenhunde in der sibirischen Arktis", "d"),
    (3300, "Dingoes in Australia", "Dingos in Australien", "d"),
    (150, "Breed explosion", "Explosion der Rassen", "h"),
]
DOG_EVENTS_ZOOM = [
    (3300, "Dingoes in Australia", "Dingos in Australien", "d"),
    (1950, "“Beware of the dog” mosaics in Pompeii", "„Cave canem“-Mosaike in Pompeji", "w"),
    (153, "The Kennel Club founded (UK, 1873)", "Gründung des Kennel Club (GB, 1873)", "h"),
    (115, "FCI founded (1911)", "Gründung der FCI (1911)", "h"),
    (0, "About 360 breeds recognised by the FCI", "Rund 360 von der FCI anerkannte Rassen", "h"),
]
DOG_KIND_COLOR = {"g": "var(--muted)", "d": "var(--knowledge)", "w": "var(--germany)", "h": "var(--history)"}
DOG_TL_TXT = {
    "en": {"full": "From wolf to dog: the last 40,000 years", "zoom": "Zoomed in: the last 3,500 years", "ago": "years ago", "today": "today",
           "legend": [("d", "Dog finds"), ("w", "Meanwhile in the world"), ("h", "Breeds"), ("g", "Genetic estimate")],
           "desc": "Timeline of dog history: dogs and wolves split roughly 23,000 to 40,000 years ago, the oldest dog DNA is 15,800 years old, dogs reach the Americas by about 10,000 and Australia by about 3,300 years ago, and most breeds are less than 200 years old."},
    "de": {"full": "Vom Wolf zum Hund: die letzten 40.000 Jahre", "zoom": "Herangezoomt: die letzten 3.500 Jahre", "ago": "Jahre vor heute", "today": "heute",
           "legend": [("d", "Hundefunde"), ("w", "Währenddessen in der Welt"), ("h", "Rassen"), ("g", "Genetische Schätzung")],
           "desc": "Zeitleiste der Hundegeschichte: Hund und Wolf trennten sich vor etwa 23.000 bis 40.000 Jahren, die älteste Hunde-DNA ist 15.800 Jahre alt, Hunde erreichen Amerika bis vor etwa 10.000 und Australien bis vor etwa 3.300 Jahren, und die meisten Rassen sind jünger als 200 Jahre."},
}


def num(n: float, lang: str) -> str:
    return f"{n:,.0f}".replace(",", "." if lang == "de" else ",")


def dog_timeline(lang: str, key: str) -> str:
    t = DOG_TL_TXT[lang]
    events = DOG_EVENTS_FULL if key == "full" else DOG_EVENTS_ZOOM
    max_y = 40000 if key == "full" else 3500
    ticks = [40000, 30000, 20000, 10000, 0] if key == "full" else [3000, 2000, 1000, 0]
    W, left, right, top, row_h = 760, 24, 24, 74, 30
    H = top + len(events) * row_h + 56
    pw = W - left - right
    x = lambda y: left + (max_y - y) / max_y * pw
    title = t[key]
    out = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="dt-{key}-t dt-{key}-d">',
           f'<title id="dt-{key}-t">{esc(title)}</title><desc id="dt-{key}-d">{esc(t["desc"])}</desc>',
           f'<text class="c-title" x="{left}" y="24">{esc(title)}</text>']
    lx = left
    for k, label in t["legend"]:
        out.append(f'<circle cx="{lx + 6}" cy="46" r="6" fill="{DOG_KIND_COLOR[k]}"/><text class="c-small" x="{lx + 17}" y="50">{esc(label)}</text>')
        lx += 17 + len(label) * 6.6 + 18
    base = top + len(events) * row_h
    for tk in ticks:
        gx = x(tk)
        out.append(f'<line class="c-grid" x1="{gx:.1f}" y1="{top - 8}" x2="{gx:.1f}" y2="{base}"/>')
        out.append(f'<text class="c-tick" x="{gx:.1f}" y="{base + 18}" text-anchor="middle">{t["today"] if tk == 0 else num(tk, lang)}</text>')
    out.append(f'<text class="c-small" x="{left + pw / 2:.1f}" y="{base + 40}" text-anchor="middle">{esc(t["ago"])}</text>')
    for i, (when, en, de, kind) in enumerate(events):
        cy = top + i * row_h + row_h / 2
        label = en if lang == "en" else de
        col = DOG_KIND_COLOR[kind]
        if isinstance(when, tuple):
            x1, x2 = x(when[0]), x(when[1])
            out.append(f'<rect x="{x1:.1f}" y="{cy - 6:.1f}" width="{x2 - x1:.1f}" height="12" rx="6" fill="{col}" opacity=".45"/>')
            px, anchor, tx = x2, "start", x2 + 10
        else:
            px = x(when)
            out.append(f'<circle cx="{px:.1f}" cy="{cy:.1f}" r="7" fill="{col}" stroke="var(--surface)" stroke-width="2"/>')
            right_side = px < left + pw * 0.55
            anchor, tx = ("start", px + 13) if right_side else ("end", px - 13)
        out.append(f'<text class="c-label" x="{tx:.1f}" y="{cy + 4:.1f}" text-anchor="{anchor}">{esc(label)}</text>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- dog sizes vs wolf
DOG_SIZES = [  # en, de, typical adult weight kg (approx.), is_wolf
    ("Chihuahua", "Chihuahua", 2, False),
    ("Dachshund", "Dackel", 9, False),
    ("Beagle", "Beagle", 11, False),
    ("Border Collie", "Border Collie", 18, False),
    ("Labrador Retriever", "Labrador Retriever", 32, False),
    ("German Shepherd", "Deutscher Schäferhund", 34, False),
    ("Grey wolf", "Grauwolf", 40, True),
    ("Great Dane", "Deutsche Dogge", 60, False),
    ("English Mastiff", "Englischer Mastiff", 80, False),
]
SIZE_TXT = {
    "en": {"title": "From 2 to 80 kilograms, all one species", "unit": "typical adult weight in kg (approximate)",
           "desc": "Bar chart of typical adult weights: Chihuahua about 2 kg, Dachshund 9, Beagle 11, Border Collie 18, Labrador 32, German Shepherd 34, grey wolf about 40, Great Dane 60 and English Mastiff about 80 kg."},
    "de": {"title": "Von 2 bis 80 Kilogramm, alles eine Art", "unit": "typisches Gewicht erwachsener Tiere in kg (ungefähr)",
           "desc": "Balkendiagramm typischer Gewichte erwachsener Tiere: Chihuahua etwa 2 kg, Dackel 9, Beagle 11, Border Collie 18, Labrador 32, Deutscher Schäferhund 34, Grauwolf etwa 40, Deutsche Dogge 60 und Englischer Mastiff etwa 80 kg."},
}


def dog_sizes(lang: str) -> str:
    t = SIZE_TXT[lang]
    W, left, top, row_h, maxv = 640, 170, 50, 32, 90
    H = top + len(DOG_SIZES) * row_h + 24
    pw = W - left - 60
    out = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="ds-t ds-d">',
           f'<title id="ds-t">{esc(t["title"])}</title><desc id="ds-d">{esc(t["desc"])}</desc>',
           f'<text class="c-title" x="{left}" y="22">{esc(t["title"])}</text>',
           f'<text class="c-small" x="{left}" y="40">{esc(t["unit"])}</text>']
    for i, (en, de, kg, wolf) in enumerate(DOG_SIZES):
        cy = top + i * row_h + row_h / 2
        w = kg / maxv * pw
        col = "var(--muted)" if wolf else "var(--knowledge)"
        cls = "c-label c-us" if wolf else "c-label"
        out.append(f'<text class="{cls}" x="{left - 10}" y="{cy + 5:.1f}" text-anchor="end">{esc(en if lang == "en" else de)}</text>')
        out.append(f'<rect x="{left}" y="{cy - 9:.1f}" width="{max(w, 4):.1f}" height="18" rx="6" fill="{col}"/>')
        out.append(f'<text class="c-value" x="{left + max(w, 4) + 8:.1f}" y="{cy + 5:.1f}">~{kg}</text>')
    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- how dogs spread (schematic)
DOGMAP_TXT = {
    "en": {"title": "Where the earliest dogs turn up", "note": "Schematic, not to scale. Years are before today; the place of domestication is still debated.",
           "nodes": {"origin": ("Origin?", "wolves somewhere in Eurasia"), "west": ("Türkiye & Europe", "15,800 / ~14,000"),
                     "arctic": ("Arctic Siberia", "sled dogs ~9,500"), "americas": ("Americas", "at least ~10,000"),
                     "seasia": ("Southeast Asia", "with seafarers"), "australia": ("Australia", "dingoes ≥3,300")},
           "desc": "Schematic map: dogs descend from a wolf population somewhere in Eurasia. The earliest dog DNA comes from Türkiye (15,800 years) and Europe (about 14,000). Dogs reached Arctic Siberia, the Americas by at least 10,000 years ago, and Australia via Southeast Asia by at least 3,300 years ago."},
    "de": {"title": "Wo die frühesten Hunde auftauchen", "note": "Schematisch, nicht maßstabsgetreu. Jahre vor heute; der Ort der Domestizierung ist noch umstritten.",
           "nodes": {"origin": ("Ursprung?", "Wölfe irgendwo in Eurasien"), "west": ("Türkei & Europa", "15.800 / ~14.000"),
                     "arctic": ("Sibirische Arktis", "Schlittenhunde ~9.500"), "americas": ("Amerika", "mindestens ~10.000"),
                     "seasia": ("Südostasien", "mit Seefahrern"), "australia": ("Australien", "Dingos ≥3.300")},
           "desc": "Schematische Karte: Hunde stammen von einer Wolfspopulation irgendwo in Eurasien ab. Die älteste Hunde-DNA stammt aus der Türkei (15.800 Jahre) und Europa (etwa 14.000). Hunde erreichten die sibirische Arktis, Amerika bis vor mindestens 10.000 Jahren und über Südostasien Australien bis vor mindestens 3.300 Jahren."},
}
DOG_NODES = {"west": (150, 120), "origin": (380, 150), "arctic": (420, 50), "americas": (650, 110), "seasia": (450, 270), "australia": (650, 300)}
DOG_EDGES = [("origin", "west"), ("origin", "arctic"), ("arctic", "americas"), ("origin", "seasia"), ("seasia", "australia")]


def dog_map(lang: str) -> str:
    t = DOGMAP_TXT[lang]
    out = ['<svg class="chart" viewBox="0 0 760 370" role="img" aria-labelledby="dm-t dm-d">',
           f'<title id="dm-t">{esc(t["title"])}</title><desc id="dm-d">{esc(t["desc"])}</desc>',
           '<defs><marker id="arr-d" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
           '<path d="M0,0 L10,5 L0,10 z" fill="var(--knowledge)"/></marker></defs>',
           f'<text class="c-title" x="24" y="24">{esc(t["title"])}</text>']
    for a, b in DOG_EDGES:
        (ax, ay), (bx, by) = DOG_NODES[a], DOG_NODES[b]
        dx, dy = bx - ax, by - ay
        k = lambda: min(84 / abs(dx) if dx else 1e9, 30 / abs(dy) if dy else 1e9)
        sx, sy, ex, ey = ax + dx * k(), ay + dy * k(), bx - dx * k(), by - dy * k()
        mx, my = (sx + ex) / 2, (sy + ey) / 2 - 14
        out.append(f'<path d="M{sx:.0f},{sy:.0f} Q{mx:.0f},{my:.0f} {ex:.0f},{ey:.0f}" fill="none" stroke="var(--knowledge)" stroke-width="3" stroke-dasharray="7 6" marker-end="url(#arr-d)" opacity=".85"/>')
    for key, (nx, ny) in DOG_NODES.items():
        name, sub = t["nodes"][key]
        w = 160
        origin = key == "origin"
        out.append(f'<g transform="translate({nx - w / 2:.0f} {ny - 26})"><rect width="{w}" height="52" rx="12" '
                   f'fill="{"var(--knowledge-soft)" if origin else "var(--surface)"}" stroke="{"var(--knowledge)" if origin else "var(--line-strong)"}"'
                   f'{" stroke-dasharray=\"5 4\"" if origin else ""}/>'
                   f'<text class="c-label" x="{w / 2}" y="22" text-anchor="middle">{esc(name)}</text>'
                   f'<text class="c-small" x="{w / 2}" y="40" text-anchor="middle">{esc(sub)}</text></g>')
    out.append(f'<text class="c-small" x="24" y="356" font-style="italic">{esc(t["note"])}</text>')
    out.append("</svg>")
    return "\n".join(out)


def main() -> None:
    for lang in ("en", "de"):
        files = {
            f"species-full-{lang}.svg": species_chart(lang, 7.5, [7, 6, 5, 4, 3, 2, 1, 0], "full"),
            f"species-zoom-{lang}.svg": species_chart(lang, 1.0, [1, 0.8, 0.6, 0.4, 0.2, 0], "zoom"),
            f"brains-{lang}.svg": brain_chart(lang),
            f"earth-day-{lang}.svg": earth_day(lang),
            f"routes-{lang}.svg": routes(lang),
            f"dog-timeline-full-{lang}.svg": dog_timeline(lang, "full"),
            f"dog-timeline-zoom-{lang}.svg": dog_timeline(lang, "zoom"),
            f"dog-sizes-{lang}.svg": dog_sizes(lang),
            f"dog-map-{lang}.svg": dog_map(lang),
        }
        for name, svg in files.items():
            (OUT / name).write_text(svg + "\n", encoding="utf-8")
    print("Charts written to", OUT)


if __name__ == "__main__":
    main()
