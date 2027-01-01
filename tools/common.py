"""Shared paths and .cfg parsing."""
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
TRANSLATIONS = SRC / "translations"
BUILD = ROOT / "build"
ZIP = BUILD / "factorio-serbian-locale.zip"
GAME = Path(os.environ.get(
    "FACTORIO_PATH", r"F:\Program Files (x86)\Steam\steamapps\common\Factorio"))


def load(path):
    """{(section, key): value}; an empty dict if the file does not exist."""
    data, section = {}, ""
    if not Path(path).exists():
        return data
    for line in Path(path).read_text(encoding="utf-8-sig").split("\n"):
        line = line.rstrip("\r")
        header = re.fullmatch(r"\[(.*)\]", line)
        if header:
            section = header[1]
        elif "=" in line and not line.lstrip().startswith((";", "#")):
            key, value = line.split("=", 1)
            data[section, key] = value
    return data


def modules():
    return sorted(p.stem for p in TRANSLATIONS.glob("*.po"))
