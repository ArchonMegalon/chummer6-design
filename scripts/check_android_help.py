"""Check the Android help snapshot locally or compare it with the published pages."""

import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.request import Request, urlopen

SOURCE = Path(__file__).resolve().parents[1] / "products/chummer/android-help"
SITE = "https://chummer6.documentationai.com"
SURVEY = "https://public.getmetasurvey.com/s/6b34f95b28a1b56df2858c1e"
PAGES = ("introduction", "quickstart", "help-center")


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def fetch(path):
    url = SITE + path
    with urlopen(Request(url, headers={"User-Agent": "Chummer6-Help-Verification/1"}), timeout=20) as r:
        require(r.status == 200 and r.geturl() == url, f"Unexpected response for {path}")
        return r.read(2_000_000).decode("utf-8")


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()
        self.words = []
        self.hidden = False

    def handle_starttag(self, tag, attrs):
        if tag in ("style", "script"):
            self.hidden = True
        if tag == "a":
            self.links.add(dict(attrs).get("href"))

    def handle_endtag(self, tag):
        if tag in ("style", "script"):
            self.hidden = False

    def handle_data(self, data):
        if not self.hidden:
            self.words.append(data)


def text(value):
    return " ".join(value.split())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="Check public pages and llms.txt without authentication")
    args = parser.parse_args()
    settings = json.loads((SOURCE / "documentation.json").read_text(encoding="utf-8"))
    pages = [page["path"] for tab in settings["navigation"]["tabs"]
             for group in tab["groups"] for page in group["pages"]]
    require(tuple(pages) == PAGES, "Unexpected help navigation")
    require({p.stem for p in SOURCE.glob("*.mdx")} == set(PAGES), "Unexpected page set")
    links = {"/" + name for name in pages} | {SURVEY}
    for name in pages:
        source = (SOURCE / (name + ".mdx")).read_text(encoding="utf-8")
        header, body = source.removeprefix("---\n").split("\n---\n", 1)
        title = json.loads(header.splitlines()[0].removeprefix("title: "))
        targets = set(re.findall(r"\]\(([^)]+)\)", body))
        require("0.1.530" in header and "SR5 Priority and Sum-to-Ten" in header, name + " needs release scope")
        require(targets and targets <= links and "<" not in source, name + " contains unexpected links or markup")
        if name == "introduction":
            require(targets == links - {"/introduction"}, "Missing recovery links")
            require("do not send another request" in body and "Check original AI request" in body,
                    "Missing safe recovery instructions")
        if args.live:
            page = Page()
            page.feed(fetch("/" + name))
            visible = text("".join(page.words))
            require(title in visible and "0.1.530" in visible, name + " missing title or version")
            for link in targets:
                require(link in page.links or SITE + link in page.links, name + " missing " + link)
            for paragraph in body.strip().splitlines():
                line = re.sub(r"^(?:#+|\d+\.|-) ", "", paragraph).replace("**", "")
                line = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", line)
                require(text(line) in visible, name + " content differs at " + line[:50])
        print(name, hashlib.sha256(source.encode()).hexdigest())
    if args.live:
        index = fetch("/llms.txt")
        indexed = re.findall(r"\]\(([^)]+)\)", index)
        require(indexed == [SITE + "/" + s + ".md" for s in PAGES], "Unexpected published index")
        require(settings["name"] in index, "Unexpected site name")
        print("Verified public pages and llms.txt")


if __name__ == "__main__":
    main()
