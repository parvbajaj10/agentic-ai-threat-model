#!/usr/bin/env python3
"""Fail if any MITRE ATLAS technique ID cited in the markdown files does not exist
in the official ATLAS dataset. Keeps the threat register honest as ATLAS evolves."""

from __future__ import annotations

import re
import sys
import urllib.request
from pathlib import Path

ATLAS_URL = "https://raw.githubusercontent.com/mitre-atlas/atlas-data/main/dist/ATLAS.yaml"
ID = re.compile(r"AML\.T\d{4}(?:\.\d{3})?")


def main() -> int:
    with urllib.request.urlopen(ATLAS_URL, timeout=60) as resp:  # noqa: S310 - fixed https URL
        dataset = resp.read().decode("utf-8")
    known = set(re.findall(r"id: (AML\.T\d{4}(?:\.\d{3})?)", dataset))
    bad = 0
    for path in sorted(Path(__file__).resolve().parent.parent.glob("*.md")):
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for technique in ID.findall(line):
                if technique not in known:
                    print(f"{path.name}:{lineno}: unknown ATLAS technique {technique}")
                    bad += 1
    print(f"checked against {len(known)} ATLAS techniques: {'OK' if not bad else f'{bad} unknown'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
