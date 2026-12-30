# Moses Zacuto, *Yesod Olam*: Hebrew and English

A Hebrew play in verse on the young Abraham, 17th century. So far: Part One, chapters 1 and 2 (160 lines, 10 of the 99 pages of Maroni's print).

- `source/`: the Hebrew text of Project Ben-Yehuda no. 40767 (after J. Schirmann, 1934); the title, speakers, parts and chapters after the print of D. J. Maroni, Livorno 1874.
- `scripts/extract_hebrew.py`, then `scripts/build_site.py` (build kit `oskit.play`); preview: `py -3.13 scripts/serve_preview.py 8785`.
- `scripts/make_scans.py`: the page images `docs/scans/` from the scan of Maroni's print.
- `data/part-01.en.txt`, `data/part-01.notes.json`: the English and the notes. `RESEARCH.md`: sources and rights.
