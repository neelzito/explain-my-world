"""Static app catalogue, product pages and shared homepage components."""
import json
from html import escape
from pathlib import Path
from urllib.parse import quote

APPS = json.loads((Path(__file__).parent / "data/apps.json").read_text())
MEDIA = "/assets/worlds/"


def name(key, lang):
    return APPS[key]["name"][lang].split(": ")[-1]


def route(key, lang):
    return f'/{lang}/apps/{APPS[key]["slug"][lang]}/'


def icon(key):
    return f'<img class="appicon" src="{MEDIA}{key}-160.webp" alt="" width="80" height="80">'


def store(key, lang):
    """App Store button. Apps not on the store yet get a plain "coming soon" label, not a search link."""
    app = APPS[key]
    url = app["app_store_url"]
    if not url:
        label = "Bald im App Store" if lang == "de" else "Coming soon to the App Store"
        return f'<span class="gold soon">{label}</span>'
    label = "Im App Store laden" if lang == "de" else "View on the App Store"
    return f'<a class="gold" href="{escape(url)}">{label} <span aria-hidden="true">↗</span></a>'


def price(key, lang):
    """One honest line on what the app costs (DEC-002, DEC-010)."""
    text = APPS[key].get("price", {}).get(lang)
    return f'<p class="price">{escape(text)}</p>' if text else ""


def get_apps(lang):
    """Homepage block: every app with its price line and App Store button."""
    de = lang == "de"
    rows = "".join(f"""<article class="listing">{icon(k)}<div>
          <h3><a href="{route(k, lang)}">{name(k, lang)}</a></h3>{price(k, lang)}</div>{store(k, lang)}</article>"""
                   for k in APPS)
    title = "Apps laden" if de else "Get the apps"
    note = ("Ohne Werbung, Tracking und Anmeldung. Kein Abo." if de
            else "No ads, tracking or sign-up. No subscription.")
    return f"""<section class="wrap getapps"><h2>{title}</h2><p>{note}</p>
        <div class="collection">{rows}</div></section>"""


def shelf(lang):
    links = "".join(f'<a href="{route(k,lang)}">{icon(k)}{name(k,lang)}</a>' for k in APPS)
    return f'<div class="shelf wrap">{links}</div>'


def panorama(lang):
    scenes = []
    for key, app in list(APPS.items())[:3]:
        title = name(key, lang)
        action = f"{title} entdecken" if lang == "de" else f"Explore {title}"
        scenes.append(f"""<a class="scene" href="{route(key, lang)}">
          <img width="480" height="480" alt="" src="{MEDIA}{key}-480.webp"
            srcset="{MEDIA}{key}-480.webp 480w, {MEDIA}{key}-960.webp 960w"
            sizes="(max-width:680px) 44vw, (max-width:1200px) 36vw, 430px">
          <h2>{title}</h2><p>{app[lang]['intro']}</p><small class="price">{escape(app.get('price', {}).get(lang, ''))}</small><span class="gold">{action} →</span>
        </a>""")
    return '<div class="panorama">' + "".join(scenes) + '</div>'


def gallery(key, lang):
    de = lang == 'de'
    items = []
    for index, caption in enumerate(APPS[key][lang]["gallery"], 1):
        src = f'{MEDIA}{key}-{index}'
        items.append(f"""<a href="{src}-1200.webp"><img src="{src}-400.webp" loading="lazy"
          alt="{escape(caption)}"><span>{escape(caption)} ↗</span></a>""")
    return f"""<section class="wrap screens">
        <h2>{'Ein Blick in die App' if de else 'Inside the app'}</h2>
{'        <p>Die Bilder zeigen die englische Version.</p>' if de else ''}
        <div class="shots">{''.join(items)}</div>
        <dialog class="viewer" aria-label="{'Bildergalerie' if de else 'Screenshot gallery'}">
          <button type="button" data-close aria-label="{'Schließen' if de else 'Close'}">×</button>
          <img alt=""><div><button type="button" data-step="-1" aria-label="{'Zurück' if de else 'Previous'}">←</button>
          <span aria-live="polite"></span><button type="button" data-step="1" aria-label="{'Weiter' if de else 'Next'}">→</button></div>
        </dialog></section>"""


def product(key, lang):
    de = lang == "de"
    app = APPS[key]
    copy = app[lang]
    privacy = "/de/datenschutz/" if de else "/en/privacy/"
    from . import countries, labs
    activity_link = ""
    if key in ("atlas", "space"):
        link = labs.route(lang) if key == "space" else labs.teachers(lang) + "#sheet-whale"
        label = ("Planeten vergleichen" if de else "Compare planets online") if key == "space" else ("Wal-Arbeitsblatt entdecken" if de else "Try the whale worksheet")
        activity_link = f'<p><a class="textlink" href="{link}">{label} →</a></p>'
    if key == "atlas":
        label = "Länder vergleichen" if de else "Compare country sizes"
        activity_link = f'<p><a class="textlink" href="{countries.route(lang)}">{label} →</a></p>' + activity_link
    if key == "explorers":
        from . import south_pole
        race_label = "Amundsen gegen Scott vergleichen" if de else "Compare Amundsen vs. Scott"
        guide_url = "/de/entdecken/polarforscher/" if de else "/en/explore/polar-explorers/"
        guide_label = "Fakten zu allen drei Expeditionen" if de else "Read the Polar Explorers fact files"
        poles_url = "/de/entdecken/arktis-und-antarktis/" if de else "/en/explore/arctic-vs-antarctica/"
        poles_label = "Arktis und Antarktis im Vergleich" if de else "Arctic vs. Antarctica explainer"
        activity_link = (
            f'<p><a class="textlink" href="{south_pole.route(lang)}">{race_label} →</a></p>'
            f'<p><a class="textlink" href="{guide_url}">{guide_label} →</a></p>'
            f'<p><a class="textlink" href="{poles_url}">{poles_label} →</a></p>'
        )
    base = MEDIA + app["hero"]
    small = 400 if key == "constellations" else 560
    return f"""<section class="night"><div class="wrap spread feature">
      <div><a class="appname" href="/{lang}/apps/">{icon(key)}{name(key, lang)}</a>
      <h1>{copy['headline']}</h1><p>{copy['pitch']}</p>{store(key, lang)}{price(key, lang)}
      <small>{app['devices'][lang]}</small></div>
      <a class="device {key}" href="{base}-1200.webp"><img src="{base}-{small}.webp"
        srcset="{base}-{small}.webp {small}w, {base}-1200.webp 1200w" sizes="(max-width:680px) 80vw, 400px"
        alt="{escape(copy['gallery'][0 if key in ('constellations', 'explorers') else 1])}"></a>
      </div></section>
      {gallery(key,lang)}
      <section class="cream"><div class="wrap spread">
        <div><span class="kicker">{'Zum Ausprobieren' if de else 'Try this together'}</span>
        <h2>{name(key, lang)}</h2><p>{copy['activity']}</p>{activity_link}{store(key, lang)}</div>
        <div><h3>{'Für Familien' if de else 'For families'}</h3>
        <p>{copy['note']}</p><p>{app.get('languages', {}).get(lang, 'Deutsch, Englisch und Kantonesisch' if de else 'English, German and Cantonese')}</p>
        <a href="{privacy}#{key}">{'Datenschutz' if de else 'Privacy'}</a> · <a href="{privacy}#support">Support</a></div>
      </div></section>"""


def pages():
    for lang, other in [('en','de'), ('de','en')]:
        de = lang == 'de'
        rows = []
        for key, app in APPS.items():
            copy = app[lang]
            title = name(key, lang)
            meta = dict(title=title + (' für Kinder' if de else ' for kids'), alt=route(key,other),
                        description=copy['pitch'], image=MEDIA+key+'-960.webp', bodyclass='showcase')
            yield route(key,lang), meta, product(key,lang)
            rows.append(f"""<article class="listing">{icon(key)}<div>
              <h2><a href="{route(key,lang)}">{title} →</a></h2>
              <p>{copy['intro']}</p>{price(key, lang)}<small>{app['devices'][lang]}</small></div>{store(key,lang)}</article>""")
        title = 'Unsere Apps' if de else 'Our apps'
        desc = 'Interaktive Apps für Kinder von 5 bis 10 Jahren.' if de else 'Interactive apps for curious kids aged 5–10.'
        meta = dict(title=title, description=desc, alt=f'/{other}/apps/', bodyclass='showcase')
        yield f'/{lang}/apps/', meta, f"""<section class="night intro"><h1>{title}</h1><p>{desc}</p></section>
          <div class="wrap collection">{''.join(rows)}</div>"""


def activities(lang):
    rows = []
    for key, app in APPS.items():
        copy = app[lang]
        rows.append(f"""<article class="listing">{icon(key)}
          <div><h2><a href="{route(key,lang)}">{name(key,lang)} →</a></h2>
          <p>{copy['activity']}</p><small>{copy['note']}</small></div></article>""")
    return '<div class="wrap collection">' + "".join(rows) + '</div>'
