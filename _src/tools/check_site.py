"""Check static links, language pairs and fragment targets after running build.py."""
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import parse_qs, urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[2]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.ids = set()
        self.alternate = None
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if "id" in attributes:
            self.ids.add(attributes["id"])
        # Smart App Banner: the app-argument must be a real app link page
        if tag == "meta" and attributes.get("name") == "apple-itunes-app":
            for part in attributes.get("content", "").split(","):
                key, _, value = part.strip().partition("=")
                if key == "app-argument":
                    self.links.append(value)
        for attr in ("href", "src"):
            if attributes.get(attr):
                self.links.append(attributes[attr])
        for item in attributes.get("srcset", "").split(","):
            if item.strip():
                self.links.append(item.split()[0])
        if "lang-switch" in attributes.get("class", "").split():
            self.alternate = attributes["href"]


pages = {"/" + path.relative_to(ROOT).as_posix().removesuffix("index.html"): Page(path)
         for folder in ("en", "de") for path in (ROOT / folder).rglob("*.html")}
pages["/"] = Page(ROOT / "index.html")
pages["/404.html"] = Page(ROOT / "404.html")
errors = set()
# Include Atlas destinations stored in the comparison tool's JSON, which the
# HTML parser cannot see until a visitor chooses a pair.
places = json.loads((ROOT / "_src/data/countries.json").read_text())
outlines = json.loads((ROOT / "_src/data/outlines.json").read_text())
if places.keys() != outlines.keys():
    errors.add("Country outlines and Atlas identifiers differ")
country_pages = {"/en/tools/countries/": "en", "/de/tools/laender/": "de"}
for path, lang in country_pages.items():
    pages[path].links.extend(place[lang]["url"] for place in places.values())

for url, page in pages.items():
    # App link pages (/{lang}/open/...) only redirect, so they have no language switch.
    if url.startswith(("/en/", "/de/")) and "/open/" not in url:
        if page.alternate not in pages or pages[page.alternate].alternate != url:
            errors.add(f"{url} unpaired translation {page.alternate}")
    for link in page.links:
        target = urlsplit(urljoin(url, link))
        if target.netloc == "www.explainmyworld.com" or not target.scheme:
            if target.path in country_pages and "pair" in parse_qs(target.query, keep_blank_values=True):
                pair = parse_qs(target.query, keep_blank_values=True)["pair"][0].split(",")
                if len(pair) != 2 or pair[0] == pair[1] or not all(code in places for code in pair):
                    errors.add(f"{url} invalid country pair {link}")
            if target.path in pages:
                if target.fragment and target.fragment not in pages[target.path].ids:
                    errors.add(f"{url} missing fragment {link}")
            elif not (ROOT / target.path.lstrip("/")).is_file():
                errors.add(f"{url} missing file {link}")
if errors:
    raise SystemExit("\n".join(sorted(errors)))
print(f"Checked {len(pages)} pages and {sum(len(page.links) for page in pages.values())} references.")
