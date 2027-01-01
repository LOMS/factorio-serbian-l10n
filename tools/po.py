"""Reading and writing src/translations/<module>.po.

Entries are keyed by msgctxt = "section.key". msgen is the English text, msgru the Russian one
(context only), msgstr the Serbian Latin translation. Unused entries are kept as "#~" comments.
A literal \n of a .cfg value is written as the usual PO escape \n.
"""
import re
from pathlib import Path

from common import TRANSLATIONS

FIELDS = ("msgctxt", "msgen", "msgru", "msgstr")


def path(module):
    return TRANSLATIONS / f"{module}.po"


def quote(value):
    return '"' + re.sub(r'\\(?!n)|"', lambda m: "\\" + m[0], value) + '"'


def unquote(text):
    if len(text) < 2 or text[0] != '"' or text[-1] != '"':
        raise ValueError(f"not a quoted string: {text}")
    return re.sub(r"\\(.)", lambda m: r"\n" if m[1] == "n" else m[1], text[1:-1])


def load(file):
    """{(section, key): entry}; an empty dict if the file does not exist."""
    entries, entry, field, fuzzy = {}, {}, None, False
    if not Path(file).exists():
        return entries

    def flush():
        if "msgctxt" in entry:
            section, key = entry.pop("msgctxt").split(".", 1)
            entries[section, key] = dict(entry)
        entry.clear()

    for number, line in enumerate(Path(file).read_text(encoding="utf-8-sig").split("\n"), 1):
        line = line.strip()
        obsolete = line.startswith("#~")
        if obsolete:
            line = line[2:].strip()
        try:
            if not line:
                flush()
            elif line.startswith("#,"):
                flush()
                fuzzy = "fuzzy" in line
            elif line.startswith("#"):
                continue
            elif line.startswith('"'):
                entry[field] += unquote(line)
            else:
                field, value = line.split(" ", 1)
                if field not in FIELDS:
                    raise ValueError(f"unknown keyword {field}")
                if field == "msgctxt":
                    flush()
                    entry.update(obsolete=obsolete, fuzzy=fuzzy, msgen="", msgru="", msgstr="")
                    fuzzy = False
                entry[field] = unquote(value.strip())
        except (ValueError, KeyError) as error:
            raise SystemExit(f"{file}:{number}: {error}")
    flush()
    return entries


def save(file, entries):
    """Writes active entries in the given order, then the obsolete ones."""
    blocks = []
    for (section, key), entry in sorted(entries.items(), key=lambda item: item[1]["obsolete"]):
        lines = [f"msgctxt {quote(f'{section}.{key}')}"]
        lines += [f"{name} {quote(entry[name])}" for name in FIELDS[1:]]
        if entry["obsolete"]:
            lines = ["#~ " + line for line in lines]
        if entry["fuzzy"]:
            lines.insert(0, "#, fuzzy")
        blocks.append("\n".join(lines) + "\n")
    Path(file).parent.mkdir(parents=True, exist_ok=True)
    Path(file).write_bytes("\n".join(blocks).encode("utf-8"))
