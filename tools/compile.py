"""Compiles src/ into build/factorio-serbian-locale.zip: sr-Latn as written, sr transliterated."""
import json
import zipfile

import po
from common import BUILD, SRC, ZIP, modules
from translit import to_cyrillic


def to_cfg(entries, convert):
    """.cfg text of the translated entries; keys without a section must come first."""
    sections = {"": []}
    for (section, key), entry in entries.items():
        if entry["msgstr"] and not entry["obsolete"]:
            value = entry["msgstr"]
            # a single letter left as in English is a name (signal, key), not a word
            if not (len(value) == 1 and value == entry["msgen"]):
                value = convert(value)
            sections.setdefault(section, []).append(f"{key}={value}")
    blocks = []
    for section, lines in sections.items():
        if lines:
            blocks.append("\n".join(([f"[{section}]"] if section else []) + lines) + "\n")
    return "".join(blocks)


def files():
    """Yields (path inside the Factorio folder, content)."""
    info = json.loads((SRC / "core" / "info.json").read_text(encoding="utf-8-sig"))
    for locale, convert in (("sr-Latn", str), ("sr", to_cyrillic)):
        for module in modules():
            yield f"data/{module}/locale/{locale}/{module}.cfg", to_cfg(po.load(po.path(module)), convert)
        if locale == "sr":
            info["language-name"] = "Српски"
        yield f"data/core/locale/{locale}/info.json", json.dumps(info, ensure_ascii=False, indent=2) + "\n"


def compile_zip():
    BUILD.mkdir(exist_ok=True)
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, text in files():
            archive.writestr(name, text.encode("utf-8"))
    return ZIP


if __name__ == "__main__":
    print(compile_zip())
