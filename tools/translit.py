"""Serbian Latin -> Cyrillic.

Placeholders, rich-text tags, links, console commands and the words listed in src/keep-latin.txt
stay Latin, as do words containing digits or letters Serbian does not have (q, w, x, y).
"""
import re

from common import SRC

TABLE = dict(zip(
    "a b v g d đ e ž z i j k l lj m n nj o p r s t ć u f h c č dž š".split(),
    "абвгдђежзијклљмнњопрстћуфхцчџш"))

# "|" splits letters that look like a digraph but are two separate sounds
SPLIT = ("in|jek", "kon|jug", "kon|junk", "tan|jug", "nad|živ", "od|živ")

PROTECTED = re.compile("|".join((
    r"\\n",
    r"__(?:\d+|plural_for_parameter__\d+|[A-Z][A-Z_]*(?:__[A-Za-z0-9-]+)*)__",
    r"(?<=[{|,])(?:ends in \d+|rest)(?=[,=])",       # plural conditions
    r"\[(?:(?!tooltip=)[a-z-]+=[^\]]*|[/.][a-z-]*)\]",  # [item=x], [color=red], [/color]
    r"\[tooltip=|,[a-z-]+\.[a-z0-9-]+\]",            # the text of a tooltip is translated
    r"<[a-z][a-z _|/-]*>",                           # <name> in command help
    r"(?<!\w)/[a-z-]+",                              # /command
    r"(?<=[Ss]ignal )[A-Z]\b|\b[A-G]#\d",              # signal letters, notes
    r"Core Audio|Debug Adapter|Join Game|Steam Deck|Provider chests",
    r"(?:https?://|www\.)\S*[\w/]",
    r"[\w.+-]*@?[\w-]+\.(?:com|net|org)\b(?:/[\w./-]*[\w/])?",
)))


def keep_latin():
    lines = (SRC / "keep-latin.txt").read_text(encoding="utf-8").splitlines()
    return {word for line in lines if not line.startswith("#") for word in line.split()}


KEEP = keep_latin()


def convert_word(word):
    if (word in KEEP or re.search(r"[\dqwxyQWXY]", word)
            or re.fullmatch(r"[IVX]{2,}", word)):    # roman numerals
        return word
    lower = word.lower()
    splits = {lower.find(s.replace("|", "")) + s.index("|") for s in SPLIT if s.replace("|", "") in lower}
    result, i = "", 0
    while i < len(word):
        size = 2 if lower[i:i + 2] in TABLE and i + 1 not in splits else 1
        chunk = lower[i:i + size]
        letter = TABLE.get(chunk, word[i])
        result += letter.upper() if word[i].isupper() else letter
        i += size
    return result


def to_cyrillic(text):
    def convert(part):
        return re.sub(r"[^\W_]+", lambda m: convert_word(m[0]), part)

    result, end = "", 0
    for match in PROTECTED.finditer(text):
        result += convert(text[end:match.start()]) + match[0]
        end = match.end()
    return result + convert(text[end:])
