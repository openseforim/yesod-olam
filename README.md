# Moses Zacuto, *Yesod Olam*: Hebrew and English

A Hebrew play in verse on the young Abraham, 17th century: the whole play as it has come down to us, 1,726 lines, with an English translation line by line. Read it at https://openseforim.org/yesod-olam/ .

**Hebrew text based on the working text of *Yesod Olam* by [Baal Shem Tov House Press](https://www.baalshemtovhouse.com/), version 2, 30 December 2026, CC BY-SA 4.0, with changes by Open Seforim.**
Our changes: a second reading of Maroni's print (Livorno 1874), whose vowels the text has; vowels by us for the words that he prints in another way; punctuation (in lines 1–160 vowels and punctuation mostly after J. Schirmann, 1934, from Project Ben-Yehuda no. 40767); the names of God in full; single words, listed in
`data/changes-to-the-press-text.tsv`. `data/variants.tsv` has every word that differs from Maroni's print.

- `source/baal-shem-tov-house/`: the files of the press, unchanged. `source/text.txt`: our text (marks: `@ACT`, `@SCENE`, `@SPEAKER`, `@STAGE`, `@PAGE`, `@PART` = a new page of the reader).
- `scripts/extract_hebrew.py`, then `scripts/build_site.py` (build kit `oskit.play`); preview: `py -3.13 scripts/serve_preview.py 8785`.
- `scripts/make_scans.py`: the page images `docs/scans/` from the scan of Maroni's print.
- `data/part-NN.en.txt`, `data/part-NN.notes.json`: the English and the notes. `data/forms.json`: stanzas and rhymes. `RESEARCH.md`: sources and rights.
