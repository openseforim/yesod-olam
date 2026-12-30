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
        return f"Part {h['act']}, chapter {h['scene']}, line {n} (p. {page})"

    def block_label(self, h, kind, page):
        return f"Part {h['act']}, chapter {h['scene']}, {kind} (p. {page})" if h["act"] else f"The speakers (p. {page})"

    def fmt_en(self, text):
        return re.sub(r"\*([^*<>]+)\*", r"<i>\1</i>", super().fmt_en(text))

    def part_page(self, num, *args, **kw):
        n = super().part_page(num, *args, **kw)
        if not kw.get("write", True):
            return n
        f = self.docs / f"part-{num:02d}.html"
        t = f.read_text(encoding="utf-8")
        # the scan label stands before the Hebrew words, as in the other readers (owner, 30-Dec-2026)
        t = re.sub(r'(<p class="he"[^>]*>)((?:(?!</p>).)*?)(<a class="pg"[^>]*>[^<]*</a>)', r"\1\3 \2", t)
        f.write_text(t, encoding="utf-8")
        return n

    def index_page(self):
        super().index_page()
        f = self.docs / "index.html"
        t = f.read_text(encoding="utf-8")
        assert t.count("<article>") == 1
        f.write_text(t.replace("<article>", f"<article>\n<h2>Before you read</h2>\n<p>{C.BEFORE}</p>"), encoding="utf-8")


B = Builder(ROOT, C)

if __name__ == "__main__":
    B.run()
