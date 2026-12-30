"""Make data/he_all.json, the blocks of the Hebrew for oskit.play.   py -3.13 -I scripts/extract_hebrew.py

Verse: source/benyehuda-40767.txt (Project Ben-Yehuda no. 40767, J. Schirmann's vocalized text, Berlin 1934). The file also
holds other works of Zacuto after this scene; they are left out. The meter signs between the speeches are left out.
Title, speakers, parts and chapters: source/speakers.txt, after the print of D. J. Maroni (Livorno 1874), who made this division.
A sonnet or an octave is a block of its own (STARTS). PAGES: the verse line with which a page of Maroni's print begins."""
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
STARTS = {57, 71, 85, 99}
PAGES = {9: 6, 26: 7, 43: 8, 61: 9, 78: 10, 96: 11, 110: 12, 128: 13, 145: 14}
blocks, n, act, scene = [], 0, 0, 0


def add(kind, line=None, page=None):
    b = {"kind": kind, "act": act, "scene": scene, "lines": [], "calls": [], "pages": []}
    blocks.append(b)
    if line is not None:
        b["lines"].append(line)
    if page:
        b["pages"].append([0, page])
    return b


for i, t in enumerate(x for x in (ROOT / "source" / "speakers.txt").read_text(encoding="utf-8").splitlines() if x.strip()):
    tag, _, rest = t.partition(" ")
    if tag == "@CAST" and blocks[-1]["kind"] == "cast":
        blocks[-1]["lines"].append(rest)
    else:
        if tag == "@ACT":
            act = 1
        if tag == "@SCENE":
            scene = 1
        add({"@TITLE": "title", "@CAST": "cast", "@STAGE": "stage", "@ACT": "act", "@SCENE": "scene"}[tag], rest,
            page=4 if i == 0 else 5 if tag == "@ACT" else None)

lines = (ROOT / "source" / "benyehuda-40767.txt").read_text(encoding="utf-8").splitlines()
bare = [re.sub(r"[\u0591-\u05BD\u05BF-\u05C7]", "", x) for x in lines]
first = next(i for i, x in enumerate(bare) if x.startswith("תרח:"))
last = next(i for i, x in enumerate(bare) if i > first and x.startswith("תפתה ערוך"))
for t in lines[first:last]:
    t = unicodedata.normalize("NFC", t.strip())
    if not t or t[0] in "–\u035d" or not re.search(r"[א-ת]", t):
        continue
    if t.startswith("("):
        add("stage", t.strip("()"))
        continue
    m = re.match(r"(תרח|אברם):\s*(.*)", t)
    if m:
        if n == 144:
            scene = 2
            add("scene", "פרק ב", page=14)
            add("stage", "אברם לבדו")
        add("speaker", m[1])
        t = m[2]
    n += 1
    if blocks[-1]["kind"] != "verse" or n in STARTS:
        add("verse")
    b = blocks[-1]
    if n in PAGES and n != 145:
        b["pages"].append([len(b["lines"]), PAGES[n]])
    b["lines"].append(t)
assert n == 160, n
(ROOT / "data").mkdir(exist_ok=True)
(ROOT / "data" / "he_all.json").write_text(json.dumps(blocks, ensure_ascii=False, indent=1), encoding="utf-8")
for f in ("ed_notes.he.json", "ed_notes.en.json"):
    (ROOT / "data" / f).write_text("{}\n", encoding="utf-8")
print(len(blocks), "blocks,", n, "lines of verse")
