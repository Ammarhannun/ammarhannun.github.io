"""Check generated pages, local assets, anchors and project demo links."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = []
        self.ids = set()
        self.videos = 0
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            assert attrs["id"] not in self.ids, f"Duplicate ID: {attrs['id']}"
            self.ids.add(attrs["id"])
        for key in ("href", "src", "poster", "data-src"):
            if attrs.get(key):
                self.links.append(attrs[key])
        if tag == "video" and "controls" in attrs:
            self.videos += 1


def main():
    pages = {p.resolve(): Page(p) for p in [ROOT / "index.html", *sorted((ROOT / "projects").glob("*.html"))]}
    checked = 0
    for path, page in pages.items():
        for url in page.links:
            target = urlsplit(url)
            if target.scheme or target.netloc:
                continue
            destination = (path.parent / unquote(target.path)).resolve() if target.path else path
            assert destination.is_relative_to(ROOT), f"Link escapes site: {path.name}: {url}"
            assert destination.exists(), f"Missing file: {path.name}: {url}"
            if destination in pages and target.fragment:
                assert unquote(target.fragment) in pages[destination].ids, f"Missing anchor: {path.name}: {url}"
            checked += 1
    for slug in ("finio", "galumali", "sheetchat", "inaturalist", "breast-cancer", "ml-benchmarking"):
        page = pages[(ROOT / "projects" / f"{slug}.html").resolve()]
        assert page.videos == 1 and "demo" in page.ids, f"Missing playable demo: {slug}"
    print(f"PASS: {len(pages)} pages, {checked} local links/assets, six playable project demos.")


if __name__ == "__main__":
    main()
