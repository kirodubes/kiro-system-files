#!/usr/bin/env python3
"""Rewrite usr/share/kiro/aur-popular-names, the names kiro-aur-check compares a new AUR package with.

Run by hand now and then (the list ages slowly). Needs the network: it downloads the AUR's package list (11 MB).
"""
import gzip
import json
import urllib.request
from pathlib import Path

URL = "https://aur.archlinux.org/packages-meta-v1.json.gz"
TARGET = Path(__file__).resolve().parent.parent / "usr/share/kiro/aur-popular-names"
MIN_VOTES = 50
# In Arch's own repositories and too short for the 7-letter rule there, but a name worth imitating.
EXTRA = ["steam"]


def main():
    """Download the AUR package list and write the popular names, most votes first."""
    with urllib.request.urlopen(URL, timeout=120) as answer:
        packages = json.loads(gzip.decompress(answer.read()))
    popular = [p for p in packages if (p.get("NumVotes") or 0) >= MIN_VOTES]
    popular.sort(key=lambda p: (-p["NumVotes"], p["Name"]))
    names = EXTRA + [p["Name"] for p in popular]
    TARGET.write_text("\n".join(names) + "\n")
    print(f"{len(names)} names written to {TARGET}")


if __name__ == "__main__":
    main()
