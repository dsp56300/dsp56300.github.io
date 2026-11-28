#!/usr/bin/env python3
"""What a new release changes for the site, and whether every download button still works.

    python3 .github/scripts/release-check.py            # newest release against the one before
    python3 .github/scripts/release-check.py 2.2.28 2.2.27

1. Lists the files (product, format, system) the new release added or dropped compared with the
   previous one: a new product or format needs buttons on a page, a dropped one needs them removed.
2. Prints the headings of the release notes, one per product section, as a reminder of what to
   read in full (the notes are the "body" of builds/<version>.json).
3. If the site was built (_site/, from runLocalServer.sh or `bundle exec jekyll build`), checks
   that every download button on every page resolves to a file of the release it links to, the
   way the page's script builds the link from builds/latest.json.

Standard library only. Exits with 1 when a button points to a file that does not exist.
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BUILDS = ROOT / "builds"
SITE = ROOT / "_site"

# Same pattern as write-latest.py and builds/downloads.md
ASSET = re.compile(r"^TheUsualSuspects-(.+?)(?:-([A-Za-z0-9]+))?-(\d+(?:\.\d+)+)-([A-Za-z0-9_]+)\.([A-Za-z0-9]+)$")


def load(name):
    return json.loads((BUILDS / name).read_text())


def files(version):
    """{(product, format or None, os)} of the archives (.zip) of a release"""
    found = set()
    for asset in load(f"{version}.json").get("assets", []):
        m = ASSET.match(asset["name"])
        if m and m.group(5) == "zip":
            found.add((m.group(1), m.group(2), m.group(4)))
    return found


def compare(new, old):
    added, dropped = files(new) - files(old), files(old) - files(new)
    print(f"== Files in {new} compared with {old}")
    for title, items in (("added", added), ("dropped", dropped)):
        print(f"{title}: " + (", ".join("-".join(p for p in f if p) for f in sorted(items, key=str)) or "nothing"))
    print()


def notes(version):
    body = load(f"{version}.json").get("body") or ""
    print(f"== Sections of the {version} release notes (read them in full in builds/{version}.json, key \"body\")")
    for line in body.splitlines():
        if re.match(r"^[A-Za-z0-9][^:]*:\s*$", line):
            print("  " + line.strip())
    print()


class Buttons(HTMLParser):
    """Collects (product, format, os) of every download button, as the page scripts read them"""

    def __init__(self):
        super().__init__()
        self.found = []
        self.row = []  # the os-download-buttons rows we are inside: (product, format) or None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "div":
            classes = (a.get("class") or "").split()
            self.row.append((a.get("data-product"), a.get("data-format")) if "os-download-buttons" in classes else None)
        elif tag == "a" and a.get("data-os"):
            if a.get("data-product"):  # a button of the manual-download tabs
                self.found.append((a["data-product"], a.get("data-format"), a["data-os"]))
            elif self.row and self.row[-1]:  # a button of a row of systems
                product, fmt = self.row[-1]
                self.found.append((product, fmt, a["data-os"]))

    def handle_endtag(self, tag):
        if tag == "div" and self.row:
            self.row.pop()


def check_buttons():
    if not SITE.is_dir():
        print("== Download buttons: _site/ is missing, build the site first to check them\n")
        return True
    latest, cache, bad, count = load("latest.json"), {}, [], 0
    for page in sorted(SITE.rglob("*.html")):
        parser = Buttons()
        parser.feed(page.read_text(errors="replace"))
        for product, fmt, os in parser.found:
            count += 1
            version = latest.get(product)
            if version not in cache and version:
                cache[version] = files(version)
            if not version or (product, fmt, os) not in cache[version]:
                bad.append(f"{page.relative_to(SITE)}: {product} {fmt or ''} {os} (release {version or 'none'})")
    print(f"== Download buttons: {count} checked, {len(bad)} without a file")
    for line in bad:
        print("  " + line)
    print()
    return not bad


def main():
    versions = [v for v in load("versions.json") if (BUILDS / f"{v}.json").exists()]
    new = sys.argv[1] if len(sys.argv) > 1 else versions[0]
    old = sys.argv[2] if len(sys.argv) > 2 else versions[versions.index(new) + 1]
    compare(new, old)
    notes(new)
    # A product the new release carries should be linked to it
    products_in_new = {f[0] for f in files(new)}
    behind = sorted(p for p, v in load("latest.json").items() if v != new and p in products_in_new)
    if behind:
        print(f"== builds/latest.json is behind for {', '.join(behind)}: run python3 .github/scripts/write-latest.py\n")
    sys.exit(0 if check_buttons() else 1)


if __name__ == "__main__":
    main()
