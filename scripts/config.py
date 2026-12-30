"""Settings of the Yesod Olam reader, used by build_site.py (the names are explained in oskit.play)."""
SLUG = "yesod-olam"
TITLE_HE = "יסוד עולם"
BY_ID, BY_ANCHORS = 40767, {}
BY = "https://benyehuda.org/read/40767"
MS = "https://archive.org/details/ldpd_15995393_000"
SRC_LINK = (BY, "The Hebrew text of these chapters on Project Ben-Yehuda")
PRINT = "https://books.google.com/books?id=fiHOSxSlxV8C"
SCAN = PRINT + "&pg=PA{}"
SCAN_TITLE = "page {page} of the print of Livorno 1874: show the scan"
PDF_OFFSET = 0
FIRST_PAGE, LAST_PAGE, SCAN_OFFSET = 4, 14, 6   # printed pages, and what to add for the page of the PDF (make_scans.py)
SKIP_EMPTY = True
PAGES, FIXES = {}, []            # the page starts are in data/he_all.json
PARTS = {
    1: ("The broken idols", "Terah finds his idols in pieces; Abram tells him who did it, speaks of the God who made the world, and is left alone to pray",
        (0, 0), (1, 2)),
}
DONE, ALL = 10, 99     # printed pages of Maroni's print (pp. 5-103), the only full text; count in words when the whole is transcribed
PLAN = f"About {round(100 * DONE / ALL)}% of the work is done, counted in printed pages."
ABOUT = """Moses Zacuto (about 1625–1697), the kabbalist and poet of Amsterdam, Venice and Mantua, wrote <i>Yesod Olam</i> ("The Foundation of the World",
after Proverbs 10:25), a play in Hebrew verse on the young Abraham. It is often called the first biblical drama in Hebrew. Its subject is the legend of the Midrash:
Abraham breaks the idols of his father Terah, and is brought before King Nimrod and thrown into the fire. The play breaks off before its end."""
BEFORE = """The story comes from the Midrash (Genesis Rabbah 38:13): the boy Abram smashes his father's idols and says that the largest idol did it. Zacuto makes of it a debate in verse,
in octaves, sonnets and long speeches on one rhyme. Many lines are built from words of the Bible; the gray brackets show from where. Abram has here the name that he
bears in Genesis before God calls him Abraham."""
INDEX_BODY = f"""<h2>The Hebrew text</h2>
<ul>
<li><b>The verse</b> of these two chapters, with its vowels, is the text of <a href="{BY}">Project Ben-Yehuda</a>, after J. Schirmann, <i>Mivḥar ha-shirah ha-ivrit be-Italyah</i>
(Berlin: Schocken, 1934).</li>
<li><b>The scans</b> and the page numbers are those of <a href="{PRINT}">the print of D. J. Maroni</a> (Livorno, 1874), which has vowels and notes. The speakers and the
division into parts and chapters are his. He printed from two manuscripts, his own and one of Modena. In some words his text differs from the one here.</li>
<li><b>Manuscripts:</b> a copy of about 1750 at <a href="{MS}">Columbia University, MS X893 Z1</a>. The play was also printed by A. Berliner (Berlin, 1874), from three manuscripts.</li>
</ul>
<h2>The translation</h2>
<ul>
<li><b>Rows.</b> One row is one line of verse. These two chapters have three forms: octaves, a story in lines with one rhyme, and five sonnets.</li>
<li><b>English.</b> Natural and close, line for line; the meter and the rhymes are not kept.</li>
<li><b>Biblical phrases.</b> References in gray brackets identify them; each was checked against the source. Verse numbers are those of the Hebrew Bible.</li>
<li><b>Notes.</b> The mark ⚠ leads to a note on a word play, a source or an uncertain rendering.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.</li>
</ul>
<h2>Thanks</h2>
<p>We thank <a href="https://www.baalshemtovhouse.com/">Baal Shem Tov House Press</a> for the idea of working on this play. Their library has a free scan of
<a href="https://www.baalshemtovhouse.com/manuscripts/yesod-olam-zacuto-loc-hebr-ms-14">another manuscript of it</a>, from the Library of Congress in Washington (Hebr. Ms 14).</p>"""
WORK = {"schema": 1, "slug": SLUG, "order": 43, "kind": "translation", "title": "Moses Zacuto, *Yesod Olam*", "short_title": "*Yesod Olam*",
        "title_he": TITLE_HE, "author": "Moses Zacuto (about 1625–1697)", "source_lang": "Hebrew", "status_label": f"In progress · about {round(100 * DONE / ALL)}%, Part One, chapters 1–2",
        "start": "part-01.html", "start_label": "The broken idols",
        "summary": "The young Abraham breaks his father's idols: a Hebrew play in verse of the 17th century, with an English translation line by line.",
        "base_edition": {"label": "J. Schirmann, Berlin 1934 (Project Ben-Yehuda)", "scan_url": PRINT},
        "method": "Line-aligned Hebrew and English.",
        "cite": "Moses Zacuto, *Yesod Olam*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim",
        "url": "https://openseforim.org/yesod-olam/", "repo": "https://github.com/openseforim/yesod-olam",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}
SHORT = "Zacuto, Yesod Olam"
TITLE_HTML = "Moses Zacuto, <i>Yesod Olam</i>"
SUBTITLE = "The Foundation of the World: a Hebrew play in verse on the young Abraham, with an English translation line by line"
BACKGROUND_BLURB = ""
ED_NOTE = "note {n} on the text"
ED_HEAD = "Notes on the text"
PART_ABOUT = f"""{{n}} lines of verse. Hebrew: <a href="{BY}">Project Ben-Yehuda</a>, after J. Schirmann (1934); the speakers and the chapters from the print of D. J. Maroni (Livorno, 1874).
References in <span class="ref">[gray brackets]</span> are the translator's identifications of biblical and rabbinic phrases, each checked against the source.
<a class="warn" href="#notes">⚠</a> marks a note. "p. 6" is the start of a page of that print."""
