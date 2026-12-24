"""Render from a local public snapshot. No app repository needed to build the site."""
from html import escape
import json
from . import countries, labs, prehistory, south_pole, timeline
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def render(lang):
    activities = json.loads((ROOT / "_src/data/comparisons.json").read_text())
    labels = {
        "animalsize": "Animal Size · Englisch" if lang == "de" else "Animal Size",
        "dogs": "Hundegrößen-Vergleich" if lang == "de" else "Dog Size Comparison",
    }
    cards, extras = [], []
    for task in activities:
        site = labels[task["site"]]
        href = escape(task["urls"][lang])
        question = escape(task["question"][lang])
        if "images" not in task:
            extras.append(f'<a href="{href}" data-site="{site}">{question}</a>')
            continue
        art = []
        for key in task["images"]:
            src = f"assets/tools/{key}.webp"
            if not (ROOT / src).is_file():
                raise ValueError(f"{task['id']}: missing {src}")
            art.append(f'<img src="/{src}" alt="">')
        cards.append(f'''  <a class="tool-card" href="{href}">
    <div class="tool-art">{"".join(art)}</div>
    <span class="kicker">{site}</span>
    <h2>{question}</h2><p>{escape(task["tip"][lang])}</p>
    <span class="gold">{escape(task["action"][lang])} ↗</span>
  </a>''')
    return "\n".join(['<div class="wrap section tool-grid">', *cards, south_pole.card(lang), countries.card(lang),
                      labs.card(lang), prehistory.card(lang), timeline.card(lang), '</div>',
                      '<template id="more-challenges">', *extras, '</template>'])
