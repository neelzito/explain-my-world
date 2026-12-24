#!/usr/bin/env python3
"""Build the Explain my World static site.

No dependencies. Run:  python3 build.py

Source pages live in _src/pages/<lang>/.../*.html. Each starts with a small
front-matter block:

    ---
    title: Page title
    description: One sentence for search engines and link previews
    alt: /de/wissen/          # the same page in the other language
    pillar: knowledge         # optional: knowledge | germany | history
    noindex: true             # optional: keep drafts out of search engines
    bodyclass: article        # optional
    ---
    <section>…page body…</section>

The script wraps each body in the shared layout (header, language switch,
footer) and writes it to the same path in the repository root, which is what
GitHub Pages serves.
"""
from __future__ import annotations

import hashlib
import html
import pathlib
import re
import shutil

from _src import applinks, comparisons, countries, labs, prehistory, south_pole, timeline, worlds

ROOT = pathlib.Path(__file__).resolve().parent
SRC = ROOT / "_src" / "pages"
SITE = "https://www.explainmyworld.com"
OUTPUT_DIRS = ["en", "de"]  # fully regenerated on every build

LOGO = '<img src="/assets/star.svg" alt="" width="32" height="32">'
FAVICON = "/assets/star.svg"

T = {
    "en": {
        "home": "/en/",
        "skip": "Skip to content",
        "nav": [
            ("apps", "/en/apps/", "Apps"),
            ("explore", "/en/explore/", "Explore"),
            ("tools", "/en/tools/", "Tools"),
            ("parents", "/en/parents-teachers/", "Parents &amp; Teachers"),
            ("about", "/en/about/", "About"),
        ],
        "menu": "Menu",
        "switch_label": "Deutsch",
        "switch_title": "Diese Seite auf Deutsch",
        "tagline": "Complex things, simply shown.",
        "universe": "More from our universe",
        "dogs": ("Dog Size Comparison", "Dog breeds side by side, to scale."),
        "animals": ("Animal Size", "Wild and prehistoric animals, to scale."),
        "legal": [("/en/privacy/#support", "Support"), ("/en/legal-notice/", "Publisher"), ("/en/privacy/", "Privacy")],
        "sections": "Sections",
    },
    "de": {
        "home": "/de/",
        "skip": "Zum Inhalt springen",
        "nav": [
            ("apps", "/de/apps/", "Apps"),
            ("explore", "/de/entdecken/", "Entdecken"),
            ("tools", "/de/tools/", "Ausprobieren"),
            ("parents", "/de/eltern-lehrkraefte/", "Eltern &amp; Lehrkräfte"),
            ("about", "/de/ueber-uns/", "Über uns"),
        ],
        "menu": "Menü",
        "switch_label": "English",
        "switch_title": "This page in English",
        "tagline": "Komplexes, einfach gezeigt.",
        "universe": "Mehr aus unserem Universum",
        "dogs": ("Dog Size Comparison", "Hunderassen im direkten Größenvergleich."),
        "animals": ("Animal Size", "Wilde und urzeitliche Tiere im Größenvergleich."),
        "legal": [("/de/datenschutz/#support", "Support"), ("/de/impressum/", "Impressum"), ("/de/datenschutz/", "Datenschutz")],
        "sections": "Rubriken",
    },
}


def parse(path: pathlib.Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise SystemExit(f"{path}: missing front matter")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.split("  #")[0].strip()
    return meta, text[m.end():]


PARTIALS = ROOT / "_src" / "partials"

# Site-wide values, usable in pages as {{ var:name }}
VARS = {
    "publisher": "MILIVON",
    "contact_email": "support@milivon.com",
    "address_html": "60 Paya Lebar Road, #06-28<br>Paya Lebar Square<br>Singapore 409051",
    "address_inline": "60 Paya Lebar Road, #06-28, Paya Lebar Square, Singapore 409051",
}


def expand(body: str) -> str:
    """Replace {{ include:name }} with _src/partials/name and {{ var:name }} with VARS[name]."""
    body = re.sub(r"\{\{\s*var:(\w+)\s*\}\}", lambda m: VARS[m.group(1)], body)
    def sub(m: re.Match) -> str:
        path = PARTIALS / m.group(1)
        if not path.exists():
            raise SystemExit(f"missing partial: {path}")
        return expand(path.read_text(encoding="utf-8").strip())
    return re.sub(r"\{\{\s*include:([\w./-]+)\s*\}\}", sub, body)


def url_for(rel: pathlib.Path) -> str:
    parts = list(rel.parts)
    if parts[-1] == "index.html":
        parts = parts[:-1]
        return "/" + "/".join(parts) + "/"
    return "/" + "/".join(parts)


def asset_version(rel: str) -> str:
    """Short content hash, so browsers fetch CSS/JS again whenever they change."""
    return hashlib.sha1((ROOT / rel).read_bytes()).hexdigest()[:8]


def layout(lang: str, url: str, meta: dict, body: str) -> str:
    t = T[lang]
    other = "de" if lang == "en" else "en"
    alt = meta.get("alt") or T[other]["home"]
    title = meta["title"]
    full_title = title if url == t["home"] else f"{title} · Explain my World"
    desc = html.escape(meta.get("description", ""), quote=True)
    pillar = meta.get("pillar", "")
    body_class = " ".join(c for c in [meta.get("bodyclass", ""), f"pillar-{pillar}" if pillar else ""] if c)

    nav = "\n".join(
        f'<li><a href="{href}"{" aria-current=\"page\"" if url.startswith(href) else ""}'
        f' class="nav-{key}">{label}</a></li>'
        for key, href, label in t["nav"]
    )
    legal = " · ".join(f'<a href="{h}">{l}</a>' for h, l in t["legal"])
    footer_nav = "\n".join(f'<li><a href="{h}">{l}</a></li>' for _, h, l in t["nav"])
    robots = '<meta name="robots" content="noindex">\n  ' if meta.get("noindex") == "true" else ""
    en_url, de_url = (url, alt) if lang == "en" else (alt, url)

    lab_assets = ""
    if url == countries.route(lang):
        lab_assets = (f'<link rel="stylesheet" href="/assets/css/countries.css?v={asset_version("assets/css/countries.css")}">\n  '
                      f'<script src="/assets/js/countries.js?v={asset_version("assets/js/countries.js")}" defer></script>\n  ')
    if url == labs.teachers(lang):
        lab_assets = (f'<link rel="stylesheet" href="/assets/css/classroom.css?v={asset_version("assets/css/classroom.css")}">\n  '
                      f'<script src="/assets/js/classroom.js?v={asset_version("assets/js/classroom.js")}" defer></script>\n  ')
    if url == labs.route(lang):
        lab_assets = (f'<link rel="stylesheet" href="/assets/css/planets.css?v={asset_version("assets/css/planets.css")}">\n  '
                      f'<script src="/assets/js/planets.js?v={asset_version("assets/js/planets.js")}" defer></script>\n  ')
    if url == prehistory.route(lang):
        lab_assets = (f'<link rel="stylesheet" href="/assets/css/prehistoric.css?v={asset_version("assets/css/prehistoric.css")}">\n  '
                      f'<script src="/assets/js/prehistoric.js?v={asset_version("assets/js/prehistoric.js")}" defer></script>\n  ')
    if url == timeline.route(lang):
        lab_assets = (f'<link rel="stylesheet" href="/assets/css/timeline.css?v={asset_version("assets/css/timeline.css")}">\n  '
                      f'<script src="/assets/js/timeline.js?v={asset_version("assets/js/timeline.js")}" defer></script>\n  ')
    if url == south_pole.route(lang):
        lab_assets = (f'<link rel="stylesheet" href="/assets/css/south-pole.css?v={asset_version("assets/css/south-pole.css")}">\n  '
                      f'<script src="/assets/js/south-pole.js?v={asset_version("assets/js/south-pole.js")}" defer></script>\n  ')
    if url in ("/en/explore/polar-explorers/", "/de/entdecken/polarforscher/",
               "/en/explore/arctic-vs-antarctica/", "/de/entdecken/arktis-und-antarktis/"):
        lab_assets = f'<link rel="stylesheet" href="/assets/css/south-pole.css?v={asset_version("assets/css/south-pole.css")}">\n  '
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="google-site-verification" content="3zjA_kgWwWtKa8r9DeS8q9piknwXeNCRU3KH_LEcOmY">  <!-- Google Search Console ownership; keep -->
  <title>{html.escape(full_title)}</title>
  <meta name="description" content="{desc}">
  {robots}<link rel="canonical" href="{SITE}{url}">
  <link rel="alternate" hreflang="en" href="{SITE}{en_url}">
  <link rel="alternate" hreflang="de" href="{SITE}{de_url}">
  <link rel="alternate" hreflang="x-default" href="{SITE}{en_url}">
  <meta property="og:title" content="{html.escape(title, quote=True)}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{SITE}{url}">
  <meta property="og:type" content="{'article' if 'article' in body_class else 'website'}">
  <meta property="og:locale" content="{'en_US' if lang == 'en' else 'de_DE'}">
  {applinks.banner(lang, url)}<meta name="theme-color" content="#0b1c32">
  <meta property="og:image" content="{SITE}{meta.get('image', '/assets/worlds/atlas-960.webp')}">
  <link rel="icon" href="{FAVICON}">
  <link rel="stylesheet" href="/assets/css/site.css?v={asset_version('assets/css/site.css')}">
  <link rel="stylesheet" href="/assets/css/worlds.css?v={asset_version('assets/css/worlds.css')}">
  {lab_assets}<script src="/assets/js/site.js?v={asset_version('assets/js/site.js')}" defer></script>
</head>
<body class="{body_class}">
  <a class="skip" href="#main">{t['skip']}</a>
  <header class="site-header">
    <div class="wrap header-inner">
      <a class="logo" href="{t['home']}">{LOGO}<span>Explain my World</span></a>
      <nav class="site-nav" aria-label="{t['sections']}">
        <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-list">{t['menu']}</button>
        <ul id="nav-list">
{nav}
        </ul>
      </nav>
      <a class="lang-switch" href="{alt}" hreflang="{other}" lang="{other}" title="{t['switch_title']}" data-lang="{other}">
        <span aria-hidden="true">{other.upper()}</span><span class="sr">{t['switch_label']}</span>
      </a>
    </div>
  </header>

  <main id="main">
{body}
  </main>

  <footer class="site-footer">
    {worlds.shelf(lang)}
    <div class="wrap footer-grid">
      <div>
        <a class="logo" href="{t['home']}">{LOGO}<span>Explain my World</span></a>
        <p class="footer-tagline">{t['tagline']}</p>
      </div>
      <nav aria-label="{t['sections']}">
        <ul class="footer-list">
{footer_nav}
        </ul>
      </nav>
      <div>
        <p class="footer-head">{t['universe']}</p>
        <ul class="footer-list">
          <li><a href="https://dogsizecomparison.com/{"de/" if lang == "de" else ""}">{t['dogs'][0]}</a></li>
          <li><a href="https://animalsize.com/">{t['animals'][0]}</a></li>
        </ul>
      </div>
    </div>
    <div class="wrap footer-base">
      <span>© <span data-year>2026</span> Explain my World</span>
      <span>{legal}</span>
    </div>
  </footer>
  <!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "52cd50cd362346b7966eb5d84d967629"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""


def main() -> None:
    for d in OUTPUT_DIRS:
        shutil.rmtree(ROOT / d, ignore_errors=True)
    count = 0
    indexable: list[str] = []
    for src in sorted(SRC.rglob("*.html")):
        rel = src.relative_to(SRC)
        lang = rel.parts[0]
        if lang not in T:
            raise SystemExit(f"{src}: first folder must be a language (en/de)")
        meta, body = parse(src)
        if "{{ panorama }}" in body:
            body = body.replace("{{ panorama }}", worlds.panorama(lang))
        if "{{ get_apps }}" in body:
            body = body.replace("{{ get_apps }}", worlds.get_apps(lang))
        if "{{ activities }}" in body:
            body = body.replace("{{ activities }}", worlds.activities(lang))
        if "{{ comparison_tools }}" in body:
            body = body.replace("{{ comparison_tools }}", comparisons.render(lang))
            body += f'<script src="/assets/js/challenges.js?v={asset_version("assets/js/challenges.js")}" defer></script>'
        if "{{ country_lab }}" in body:
            body = body.replace("{{ country_lab }}", countries.render(lang))
        if "{{ planet_lab }}" in body:
            body = body.replace("{{ planet_lab }}", labs.planet_lab(lang))
        if "{{ prehistoric_lab }}" in body:
            body = body.replace("{{ prehistoric_lab }}", prehistory.render(lang))
        if "{{ timeline }}" in body:
            body = body.replace("{{ timeline }}", timeline.render(lang))
        if "{{ south_pole_lab }}" in body:
            body = body.replace("{{ south_pole_lab }}", south_pole.render(lang))
        if "{{ polar_explorers_hub }}" in body:
            body = body.replace("{{ polar_explorers_hub }}", south_pole.explorers_hub(lang))
        if "{{ worksheets }}" in body:
            body = body.replace("{{ worksheets }}", labs.sheets(lang))
        body = expand(body)
        out = ROOT / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(layout(lang, url_for(rel), meta, body), encoding="utf-8")
        count += 1
        if meta.get("noindex") != "true":
            indexable.append(url_for(rel))
    for url, meta, body in worlds.pages():
        out = ROOT / url.strip("/") / "index.html"
        if out.exists():
            raise SystemExit(f"Duplicate page: {url}")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(layout(url.split("/")[1], url, meta, body), encoding="utf-8")
        count += 1
        indexable.append(url)
    # App links: a fallback page for each /{lang}/open/... address, and the file that lets the apps claim them
    links = 0
    for url, page in applinks.pages():
        out = ROOT / url.strip("/") / "index.html"
        if out.exists():
            raise SystemExit(f"Duplicate page: {url}")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page, encoding="utf-8")
        links += 1
    well_known = ROOT / ".well-known"
    well_known.mkdir(exist_ok=True)
    (well_known / "apple-app-site-association").write_text(applinks.aasa(), encoding="utf-8")
    # Sitemap + robots.txt: only pages that search engines may index
    urls = "\n".join(f"  <url><loc>{SITE}{u}</loc></url>" for u in indexable)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
        encoding="utf-8",
    )
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print(f"Built {count} pages ({len(indexable)} in sitemap) and {links} app link pages.")


if __name__ == "__main__":
    main()
