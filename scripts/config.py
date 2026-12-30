"""Settings of the Yesod Olam reader, used by build_site.py (the names are explained in oskit.play)."""
SLUG = "yesod-olam"
TITLE_HE = "יסוד עולם"
BY_ID, BY_ANCHORS = 40767, {}
BY = "https://benyehuda.org/read/40767"
MS = "https://archive.org/details/ldpd_15995393_000"
LOC = "https://www.baalshemtovhouse.com/manuscripts/yesod-olam-zacuto-loc-hebr-ms-14"
PRESS = "https://www.baalshemtovhouse.com/"
PRINT = "https://books.google.com/books?id=fiHOSxSlxV8C"
BERLINER = "https://books.google.com/books?id=pJthAAAAcAAJ"
SRC_LINK = (PRINT, "The print of Livorno 1874 on Google Books")
SCAN = PRINT + "&pg=PA{}"
SCAN_TITLE = "page {page} of the print of Livorno 1874: show the scan"
PDF_OFFSET = 0
FIRST_PAGE, LAST_PAGE, SCAN_OFFSET = 4, 103, 6   # printed pages, and what to add for the page of the PDF (make_scans.py)
SKIP_EMPTY = True
CONTINUOUS = True                # line numbers through the whole play
PAGES, FIXES = {}, []            # the page starts are in data/he_all.json
PARTS = {     # number: (title, what happens, first and last (act, scene)); in Part Three the "scenes" are pages of Maroni's one long chapter
    1: ("The broken idols", "Terah finds his idols in pieces; Abram tells him who did it, speaks of the God who made the world, and is left alone to pray",
        (0, 0), (1, 2)),
    2: ("A father accuses his son", "Nimrod calls for fine clothes, food and wine; Terah comes to complain of his son", (1, 3), (1, 4)),
    3: ("The arrest", "Nimrod sends his officers, and they take Abram at his father's house", (1, 5), (1, 8)),
    4: ("Abram before Nimrod", "The king and his wise men question Abram; he answers them, and is led away to the fire", (2, 0), (2, 1)),
    5: ("News from the furnace", "Haran waits to see who will win; servants with burned clothes tell Nimrod that Abram is alive in the fire", (2, 2), (2, 4)),
    6: ("Haran's choice", "Haran declares his faith in Abram's God; the wise men call for his death, and Nimrod sends him to the fire", (2, 5), (2, 5)),
    7: ("Out of the fire", "Abram stands before Nimrod alive, and speaks of idols, wealth and death", (3, 0), (3, 1)),
    8: ("Judgment and reward", "Abram speaks to the wise men, to Nimrod and to the crowd: the end of the wicked, the days of Noah, and a call to turn back", (3, 2), (3, 2)),
    9: ("The wise men answer", "Abram offers the wise men the laws of Noah; they tell Nimrod to enjoy his life, and Nimrod sends Abram out of the land", (3, 3), (3, 3)),
    10: ("Abram's prayer", "Refused by king and crowd, Abram speaks to God", (3, 4), (3, 4)),
    11: ("The family", "Terah and Lot believe, Nahor and Milcah refuse, Sarai and Abram try to win them over; the play breaks off", (3, 5), (3, 5)),
}
PLAN = ""
FIRST_LINES = {1: 1, 2: 161, 3: 241, 4: 315, 5: 579, 6: 723, 7: 887, 8: 999, 9: 1215, 10: 1395, 11: 1483}   # the first line of verse of each part


def lines(*spans):
    """'43–112' as a link to the page and line: lines((43, 112), (273, 482))"""
    return ", ".join(f'<a href="part-{max(k for k, n in FIRST_LINES.items() if n <= a):02d}.html#l{a}">{a}–{b}</a>' for a, b in spans)


ABOUT = """Moses Zacuto (about 1625–1697), the kabbalist and poet of Amsterdam, Venice and Mantua, wrote <i>Yesod Olam</i> ("The Foundation of the World",
after Proverbs 10:25), a play in Hebrew verse on the young Abraham. It is often called the first biblical drama in Hebrew. Its subject is the legend of the Midrash:
Abraham breaks the idols of his father Terah, is brought before King Nimrod, and comes out of the fire alive. The play breaks off in the middle of a sonnet,
eight lines into Nahor's answer to Abraham."""
BEFORE = """The story comes from the Midrash (Genesis Rabbah 38:13): the boy Abram smashes his father's idols and says that the largest idol did it; Nimrod throws him into
a furnace, and he is saved; his brother Haran waits to see who wins, and dies in the same fire. Zacuto makes of it a debate in verse on who made the world and who rules it: Abram against
his father, the king and the king's wise men. The fire itself is never on the stage; we hear of it from the servants whom it burned. The play is in octaves, sonnets and long speeches
on one rhyme, and many lines are built from words of the Bible; the gray brackets show from where. Abram has here the name that he bears in Genesis before God calls him Abraham."""
INDEX_BODY = f"""<h2>The Hebrew text</h2>
<ul>
<li><b>Hebrew text</b> based on the working text of <i>Yesod Olam</i> by <a href="{PRESS}">Baal Shem Tov House Press</a>, version 2, 30 December 2026, CC BY-SA 4.0, with changes by Open Seforim.
The press compared four witnesses word by word: the manuscripts of Washington (Library of Congress, <a href="{LOC}">Hebr. Ms 14</a>) and New York
(<a href="{MS}">Columbia University, MS X893 Z1</a>), and the two prints of 1874, by <a href="{PRINT}">D. J. Maroni</a> (Livorno) and <a href="{BERLINER}">A. Berliner</a> (Berlin).</li>
<li><b>Our changes.</b> We read Maroni's print a second time and settled the places where the two readings differed. In about seventy places we print another
word than the press, for the meter, the rhyme or the sense (<a href="https://github.com/openseforim/yesod-olam/blob/main/data/changes-to-the-press-text.tsv">list</a>). The vowels are Maroni's; in the words that he prints
in another way (about 200) they are ours. The punctuation is ours. In lines 1–160 most vowels and
punctuation marks are those of J. Schirmann, <i>Mivḥar ha-shirah ha-ivrit be-Italyah</i> (Berlin: Schocken, 1934), from <a href="{BY}">Project Ben-Yehuda</a>. The names of God are written in full.</li>
<li><b>The scans</b> and the page numbers are those of Maroni's print, the only one with vowels. Where the text here has another word and the sense changes, a note gives his. The list of all
differences is a <a href="https://github.com/openseforim/yesod-olam/blob/main/data/variants.tsv">file in the repository</a>. The parts, the chapters and most stage directions are his too. His third part is one
long chapter; it is divided here into five pages.</li>
</ul>
<h2>The verse</h2>
<ul>
<li><b>Octaves</b>, rhymed ABABABCC as in Italian <i>ottava rima</i>: lines {lines((1, 8), (145, 200), (1483, 1578))}.</li>
<li><b>Sonnets</b>, thirty-five and the first eight lines of one more: lines {lines((43, 112), (273, 482), (537, 606), (1579, 1726))}. The eight lines are always ABBA ABBA; the six
are CDE CDE, CDC DCD and other patterns. Some are divided between speakers.</li>
<li><b>Speeches on one rhyme</b>, at the end of every second line: lines {lines((9, 42), (113, 144), (201, 240), (607, 750))}; the last of these runs through all its speakers, over three chapters.
In lines {lines((241, 272), (483, 536))} the half-lines rhyme too.</li>
<li><b>Two rhymes:</b> the exchange of the two wise men, {lines((751, 788))}, and Nimrod's sentence on Haran, {lines((789, 886))}, ninety-eight lines.</li>
<li><b>Rhymed couplets</b> in short lines of eight syllables: the third part to the end of Abram's prayer, lines {lines((888, 1482))}. They run on from one speaker to the next.</li>
</ul>
<h2>The translation</h2>
<ul>
<li><b>Rows.</b> One row is one line of verse. The lines are numbered through the whole play.</li>
<li><b>English.</b> Natural and close, line for line; the meter and the rhymes are not kept.</li>
<li><b>Biblical phrases.</b> References in gray brackets identify them; each was checked against the source. Verse numbers are those of the Hebrew Bible.</li>
<li><b>Notes.</b> The mark ⚠ leads to a note on a word play, a source or an uncertain rendering.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.</li>
</ul>
<h2>Thanks</h2>
<p>We thank <a href="{PRESS}">Baal Shem Tov House Press</a> for the idea of working on this play, and for their working text of the whole of it. Their library has a free
<a href="{LOC}">scan of the manuscript of Washington</a>.</p>"""
WORK = {"schema": 1, "slug": SLUG, "order": 43, "kind": "translation", "title": "Moses Zacuto, *Yesod Olam*", "short_title": "*Yesod Olam*",
        "doi": "10.5281/zenodo.25788380", "title_he": TITLE_HE, "author": "Moses Zacuto (about 1625–1697)", "source_lang": "Hebrew", "status_label": "Complete · 11 parts",
        "start": "part-01.html", "start_label": "The broken idols",
        "summary": "The young Abraham breaks his father's idols: a Hebrew play in verse of the 17th century, with an English translation line by line.",
        "base_edition": {"label": "Livorno 1874 (scan); Hebrew text: Baal Shem Tov House Press (2026)", "scan_url": PRINT},
        "method": "Line-aligned Hebrew and English; the Hebrew text based on the working text of Baal Shem Tov House Press (CC BY-SA 4.0), with changes by Open Seforim.",
        "cite": "Moses Zacuto, *Yesod Olam*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim",
        "text_credit": {"label": "Hebrew text based on the working text of Baal Shem Tov House Press", "url": PRESS},
        "url": "https://openseforim.org/yesod-olam/", "repo": "https://github.com/openseforim/yesod-olam",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}
SHORT = "Zacuto, Yesod Olam"
TITLE_HTML = "Moses Zacuto, <i>Yesod Olam</i>"
SUBTITLE = "The Foundation of the World: a Hebrew play in verse on the young Abraham, with an English translation line by line"
BACKGROUND_BLURB = ""
ED_NOTE = "note {n} on the text"
ED_HEAD = "Notes on the text"
PART_ABOUT = f"""{{n}} lines of verse. Hebrew text based on the working text of <i>Yesod Olam</i> by <a href="{PRESS}">Baal Shem Tov House Press</a>, version 2, 30 December 2026, CC BY-SA 4.0,
with changes by Open Seforim; vowels, chapters and stage directions after the print of D. J. Maroni (Livorno, 1874).
References in <span class="ref">[gray brackets]</span> are the translator's identifications of biblical and rabbinic phrases, each checked against the source.
<a class="warn" href="#notes">⚠</a> marks a note. "p. 6" is the start of a page of that print."""
