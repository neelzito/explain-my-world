"""Links into the Explain my World apps.

One web address opens a screen in an app:  /{lang}/open/{app}/{kind}/{id}/
  /en/open/atlas/country/jp/            Japan in Atlas
  /en/open/atlas/compare/?pair=DE,CH    a country comparison in Atlas
  /en/open/space/object/saturn/         Saturn in Space
  /en/open/night-sky/constellation/orion/

With the app installed, iOS and macOS open the app (universal links, declared in
.well-known/apple-app-site-association). Without it, the browser loads a small page here that sends
visitors on to the matching web page. Safari never opens an app for a link on the page's own site,
so on our own pages a Smart App Banner does that job.

Space and Night Sky ids come from data/app_links.json, exported by the apps repository
(tools/ecosystem/export_link_targets.py). The full format is in that repository's docs/DEEP_LINKS.md.
"""
from __future__ import annotations

import json
from html import escape
from pathlib import Path

from . import countries, labs, worlds

DATA = Path(__file__).parent / "data"
LINKS = json.loads((DATA / "app_links.json").read_text())
SITE = "https://www.explainmyworld.com"
APP_KEYS = {"atlas": "atlas", "space": "space", "night-sky": "constellations"}  # link name → apps.json key


def open_url(lang: str, app: str, *path: str) -> str:
    return "/".join([f"/{lang}/open", app, *path]) + "/"


def is_live(app: str) -> bool:
    """An app is on the App Store once apps.json has its store URL."""
    return bool(worlds.APPS[APP_KEYS[app]]["app_store_url"])


def aasa() -> str:
    details = [{
        "appIDs": [f'{LINKS["team"]}.{info["bundle"]}'],
        "components": [{"/": f"/*/open/{app}/*", "comment": f"{app} links, any site language"}],
    } for app, info in LINKS["apps"].items()]
    return json.dumps({"applinks": {"details": details}}, indent=2) + "\n"


def banner(lang: str, url: str) -> str:
    """Smart App Banner for pages that belong to an app on the App Store. Empty otherwise."""
    target = None
    if url == worlds.route("space", lang) or url == labs.route(lang):
        target = ("space", open_url(lang, "space"))
    elif url == worlds.route("constellations", lang):
        target = ("night-sky", open_url(lang, "night-sky"))
    elif url == worlds.route("atlas", lang) or url == countries.route(lang):
        target = ("atlas", open_url(lang, "atlas"))
    elif url.startswith(("/en/explore/atlas/", "/de/entdecken/atlas/")):
        code = COUNTRY_BY_URL.get(url)
        target = ("atlas", open_url(lang, "atlas", "country", code.lower()) if code else open_url(lang, "atlas"))
    if not target or not is_live(target[0]):
        return ""
    app, argument = target
    return (f'<meta name="apple-itunes-app" content="app-id={LINKS["apps"][app]["appStoreId"]}, '
            f'app-argument={SITE}{argument}">\n  ')


# Country pages and the place they show. Continent pages are shared by many places, so leave them out.
_urls = [place[lang]["url"] for place in countries.PLACES.values() for lang in ("en", "de")]
COUNTRY_BY_URL = {place[lang]["url"]: code for code, place in countries.PLACES.items()
                  for lang in ("en", "de") if _urls.count(place[lang]["url"]) == 1}


def _page(lang: str, app: str, title: str, destination: str, keep_query: str = "") -> str:
    de = lang == "de"
    app_name = worlds.APPS[APP_KEYS[app]]["name"][lang]
    heading = escape(title)
    action = "Weiter zur Webseite" if de else "Continue on the website"
    store = ""
    if is_live(app):
        store = (f'<p><a href="{escape(worlds.APPS[APP_KEYS[app]]["app_store_url"])}">'
                 f'{"Im App Store laden" if de else "Get the app on the App Store"}</a></p>')
    # With JavaScript: go on at once, keeping ?pair=… for comparisons. Without: a plain redirect.
    script = (f'<script>location.replace({json.dumps(destination)}'
              + (f' + (new URLSearchParams(location.search).get({json.dumps(keep_query)}) ? "?{keep_query}=" + '
                 f'encodeURIComponent(new URLSearchParams(location.search).get({json.dumps(keep_query)})) : "")' if keep_query else "")
              + ');</script>')
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{heading} · Explain my World</title>
<link rel="canonical" href="{SITE}{escape(destination)}">
<noscript><meta http-equiv="refresh" content="0; url={escape(destination)}"></noscript>
{script}
<style>body{{font:18px/1.5 system-ui,sans-serif;max-width:32rem;margin:15vh auto;padding:0 1.25rem;color:#0b1c32}}a{{color:#107970}}</style>
</head>
<body>
<h1>{heading}</h1>
<p>{"Diese Seite öffnet sich in der App" if de else "This page opens in the app"} {escape(app_name)}.</p>
<p><a href="{escape(destination)}">{action} →</a></p>
{store}
</body>
</html>
"""


def pages():
    """(url, html) for every app link the website answers."""
    for lang in ("en", "de"):
        de = lang == "de"
        for app, key in APP_KEYS.items():
            name = worlds.APPS[key]["name"][lang]
            yield open_url(lang, app), _page(lang, app, name, worlds.route(key, lang))
        for code, place in countries.PLACES.items():
            title = f'{place[lang]["name"]} im Weltatlas' if de else f'{place[lang]["name"]} in Atlas'
            yield open_url(lang, "atlas", "country", code.lower()), _page(lang, "atlas", title, place[lang]["url"])
        yield (open_url(lang, "atlas", "compare"),
               _page(lang, "atlas", "Länder vergleichen" if de else "Compare countries", countries.route(lang), "pair"))
        for oid, title in LINKS["space"]["object"].items():
            if oid in labs.PLANETS:
                partner = "jupiter" if oid == "earth" else "earth"
                destination = f"{labs.route(lang)}?pair={oid},{partner}"
            else:
                destination = worlds.route("space", lang)
            yield open_url(lang, "space", "object", oid), _page(lang, "space", title[lang], destination)
        for kind in ("constellation", "object"):
            for oid, title in LINKS["night-sky"][kind].items():
                yield (open_url(lang, "night-sky", kind, oid),
                       _page(lang, "night-sky", title[lang], worlds.route("constellations", lang)))
