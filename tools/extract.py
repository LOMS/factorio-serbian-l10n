"""Collects the strings to translate from the game into src/translations/<module>.po.

Existing translations are kept. If the English text of a translated string has changed, the entry
is marked "fuzzy". Entries no longer used by the game are commented out at the end of the file.

The game version is saved to src/game-version, releases are tagged with it.
"""
import json

import po
from common import GAME, SRC, load, modules


def game_modules():
    found = {p.parents[2].name for p in GAME.glob("data/*/locale/en/*.cfg") if p.stem == p.parents[2].name}
    if not found:
        raise SystemExit(f"Not a Factorio folder: {GAME}")
    return sorted(found | set(modules()))


def merge(english, russian, old):
    """New entries in the order of the English file, obsolete ones after them."""
    entries = {}
    for key, source in english.items():
        if not source:  # nothing to translate
            continue
        previous = old.get(key, {})
        translation = previous.get("msgstr", "")
        changed = previous.get("msgen", source) != source
        entries[key] = {
            "msgen": source,
            "msgru": russian.get(key, ""),
            "msgstr": translation,
            "fuzzy": bool(translation) and (changed or previous.get("fuzzy", False)),
            "obsolete": False,
        }
    for key, entry in old.items():
        if key not in entries and entry["msgen"]:
            entries[key] = {**entry, "obsolete": True}
    return entries


def main():
    found = game_modules()
    info = json.loads((GAME / "data" / "base" / "info.json").read_text(encoding="utf-8-sig"))
    (SRC / "game-version").write_text(info["version"] + "\n", encoding="utf-8", newline="\n")
    for module in found:
        locale = GAME / "data" / module / "locale"
        old = po.load(po.path(module))
        entries = merge(load(locale / "en" / f"{module}.cfg"), load(locale / "ru" / f"{module}.cfg"), old)
        po.save(po.path(module), entries)
        active = [e for e in entries.values() if not e["obsolete"]]
        print(f"{module}: {len(active)} strings, "
              f"{sum(not e['msgstr'] for e in active)} untranslated, "
              f"{sum(e['fuzzy'] for e in active)} fuzzy, "
              f"{len(entries) - len(active)} obsolete, "
              f"{sum(key not in old for key in entries)} new")


if __name__ == "__main__":
    main()
