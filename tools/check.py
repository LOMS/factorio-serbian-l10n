"""Compares src/ with the game's en locale: untranslated strings and mismatched tags.

python tools/check.py [--missing]
"""
import re
import sys
from collections import Counter

import po
from common import GAME, load, modules

TAGS = re.compile(r"__CONTROL(?:_[A-Z]+)*__(?:\d__|[a-z0-9-]+__)*|__\d+__|\[(?!tooltip=)[a-z-]+=[^\],]+")


def main():
    total = done = 0
    for module in modules():
        english = load(GAME / "data" / module / "locale" / "en" / f"{module}.cfg")
        english = {k: v for k, v in english.items() if v}  # as in extract
        entries = {k: e for k, e in po.load(po.path(module)).items() if not e["obsolete"]}
        serbian = {k: e["msgstr"] for k, e in entries.items() if e["msgstr"]}
        missing = [k for k in english if k not in serbian]
        outdated = [k for k in english.keys() | entries.keys()
                    if k not in entries or entries[k]["msgen"] != english.get(k)]
        fuzzy = sum(e["fuzzy"] for e in entries.values())
        total += len(english)
        done += len(english) - len(missing)
        print(f"{module}: {len(english) - len(missing)}/{len(english)}, fuzzy: {fuzzy}")
        if outdated:
            print(f"  {len(outdated)} strings changed in the game, run extract")
        for key, value in serbian.items():
            expected, found = Counter(TAGS.findall(english.get(key, ""))), Counter(TAGS.findall(value))
            if key in english and set(expected) != set(found):
                print(f"  tags [{key[0]}] {key[1]}: missing {list(expected - found)}, extra {list(found - expected)}")
        if "--missing" in sys.argv:
            for section, key in missing:
                print(f"  missing [{section}] {key}={english[section, key]}")
    percent = done * 100 // max(total, 1)
    print(f"Total: {done}/{total} ({percent}%)")


if __name__ == "__main__":
    main()
