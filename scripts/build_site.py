"""Build the reader: docs/part-NN.html, docs/index.html, docs/work.json. First run scripts/extract_hebrew.py.
Usage: py -3.13 -I scripts/build_site.py [--show NN | --check NN]     (see oskit.play in the build kit)"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import play  # noqa: E402


class Builder(play.Builder):
    def verse_label(self, h, n, page):
        return f"{self.place(h)}, line {n} (p. {page})"

    def place(self, h):       # Part Three is one chapter in the print; its "scenes" are only our pages
        n = 1 if h["act"] == 3 else h["scene"]
        return f"Part {h['act']}" + (f", chapter {n}" if h["scene"] else "")

    def block_label(self, h, kind, page):
        return f"{self.place(h)}, {kind} (p. {page})" if h["act"] else f"The speakers (p. {page})"

    def fmt_en(self, text):
        return re.sub(r"\*([^*<>]+)\*", r"<i>\1</i>", super().fmt_en(text))

    def index_page(self):
        super().index_page()
        f = self.docs / "index.html"
        t = f.read_text(encoding="utf-8")
        assert t.count("<article>") == 1
        f.write_text(t.replace("<article>", f"<article>\n<h2>Before you read</h2>\n<p>{C.BEFORE}</p>"), encoding="utf-8")


B = Builder(ROOT, C)

if __name__ == "__main__":
    B.run()
