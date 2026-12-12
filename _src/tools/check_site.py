"""Check static links, language pairs and fragment targets after running build.py."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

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
for url, page in pages.items():
    if url.startswith(("/en/", "/de/")):
        if page.alternate not in pages or pages[page.alternate].alternate != url:
            errors.add(f"{url} unpaired translation {page.alternate}")
    for link in page.links:
        target = urlsplit(urljoin(url, link))
        if target.netloc == "www.explainmyworld.com" or not target.scheme:
            if target.path in pages:
                if target.fragment and target.fragment not in pages[target.path].ids:
                    errors.add(f"{url} missing fragment {link}")
            elif not (ROOT / target.path.lstrip("/")).is_file():
                errors.add(f"{url} missing file {link}")
if errors:
    raise SystemExit("\n".join(sorted(errors)))
print(f"Checked {len(pages)} pages and {sum(len(page.links) for page in pages.values())} references.")
