#!/usr/bin/env python3
"""Write builds/latest.json: the newest release that carries each product.

The download buttons build their links from it, so that a release which skips a
product (or a product that is new) never yields a link to a file that does not exist.
It reads the cached builds/<version>.json files in the order of builds/versions.json,
newest first, and needs nothing but the standard library.
"""
import json
import re
from pathlib import Path

BUILDS = Path(__file__).resolve().parents[2] / "builds"

# TheUsualSuspects-<Product>[-<FORMAT>]-<version>-<os>.<package>, the same pattern as
# builds/downloads.md. A product name can contain dashes (OL-3S, Triplex-R-330).
ASSET = re.compile(r"^TheUsualSuspects-(.+?)(?:-([A-Za-z0-9]+))?-(\d+(?:\.\d+)+)-([A-Za-z0-9_]+)\.[A-Za-z0-9]+$")

latest = {}
for version in json.loads((BUILDS / "versions.json").read_text()):
    path = BUILDS / f"{version}.json"
    if not path.exists():
        continue
    for asset in json.loads(path.read_text()).get("assets", []):
        match = ASSET.match(asset["name"])
        if match:
            latest.setdefault(match.group(1), version)

(BUILDS / "latest.json").write_text(json.dumps(dict(sorted(latest.items())), indent=2) + "\n")
print(f"wrote builds/latest.json: {len(latest)} products")
