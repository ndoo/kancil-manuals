# Transcription conventions

These rules apply to every section file under `docs/`. The aim is the printed manual's text and values, exactly, in a layout that reflows.

## Fidelity

- Transcribe wording, numbers, units, part numbers and punctuation as printed. Keep original spelling mistakes; add `<!-- sic -->` after the word.
- Never complete, correct or paraphrase. Where a character is unreadable, write `[?]` at that spot and list it in the report.
- Read every number from the page image. The OCR text is a cross-check only: where image and OCR disagree on a digit, look again at the image and report the disagreement.
- Omit page furniture: running headers, page codes, binder holes, section tabs, watermark remnants.

## Structure

- One file per section. Front matter holds `title` (the section name as printed) and `sidebar_position`.
- Headings follow the manual's hierarchy. Judge the level by the printed style, the same way on every page: the large bold all-capitals headings are `##`, the smaller bold headings under them are `###`, and run-in or minor sub-headings are `####`.
- Write headings in title case ("Lubrication System Outline"), whatever the printed capitalisation. Abbreviations stay in capitals (SST, EFI, A/T). Body text keeps its printed capitalisation.
- The section's first page is a title page with a contents list and no printed page code. Leave the whole page out: the site builds its own contents from the headings.
- Leave out a number printed in front of a heading (`3. TROUBLE SHOOTING` becomes `## Trouble Shooting`), because only some sections number their headings. Numbers on steps stay.
- Numbered procedures are ordered lists. Keep the printed numbering style by nesting: `1.` for `1.`, an indented ordered list for `(1)`, and bullets for bullets. Use the printed number as the list number.
- Steps printed with letters (`a.`, `b.`) are separate paragraphs that start with the printed letter, indented to sit inside the step they belong to, because Markdown lists cannot carry letters. Their figures and notes follow at the same indent.
- `NOTE:`, `CAUTION:` and `WARNING:` blocks become admonitions:

  ```
  :::warning[WARNING]

  - During this operation ...

  :::
  ```

  Use `:::note[NOTE]`, `:::caution[CAUTION]`, `:::warning[WARNING]`.
- A minus or polarity sign is a plain hyphen (`(-)`, `-N`), whatever length of dash the print uses.
- Part numbers are written with plain hyphens and no spaces (`82141-87206-000`), even where the print spaces them out or uses a longer dash.
- Special tool lines stay as printed, for example `SST: 09202-87002-000`, each number on its own line.

## Wiring pages

- A full-page diagram is one figure. Transcribe the title printed with it as the heading, and leave the labels inside the drawing to the image.
- A connection table that continues in a second block beside or below the first, with the same column headings, is one table: join the blocks in reading order.
- Keep terminal codes, wire sizes and wire colours character for character (`0.5`, `W-B`, `Z61`). These are the values readers search for.
- Keep a table's two-level column headings (`From` / `To` over `Location` / `Terminal`) by writing the table in HTML with `colspan`.

## Page codes

At the point where each printed page begins, insert an anchor carrying its code, lower-case:

```
<a id="em-55"></a>
```

References in the text such as "See page EM-55" become links: `[EM-55](#em-55)`, or `[BR-12](./br.md#br-12)` for another section of the same book.

## Figures

- Each figure listed in the unit's manifest is referenced exactly once, with its id as the alt text and the path given in the manifest:

  ```
  ![EM00218-99999](../../figures/l200/em/em00218-99999.png)
  ```

- Place the figure inside the list item of the step it sits beside on the page, on its own paragraph directly after that step's text, indented to the item. The manifest gives each figure's vertical position (`box` is x0, y0, x1, y1 in page pixels); the step whose text is level with the top of the figure owns it. A figure beside a heading or free paragraph goes directly after that paragraph.
- Text printed inside a figure frame stays in the image and is not transcribed.
- Check every figure id against the number printed under the frame's bottom-right corner on the page image. Use the printed number as the alt text, keep the manifest's `file` path unchanged, and report the difference. Report any figure on the page that is missing from the manifest, and any entry whose `kind` is wrong.
- One printed number can cover two adjacent tables; give the anchor once, before the first.

## Tables

- Entries of kind `table` in the manifest are transcribed as tables, with no image. Put the table's printed number on the line before it as `<a id="fs00135-00000"></a>`.
- Use Markdown pipe tables when every cell is a single row and column. Use an HTML `<table>` with `rowspan`/`colspan` when cells span.
- Keep units, ranges and brackets as printed (`49.0 - 68.6`, `5.0 - 7.0`).
- A table entry with `cells` has drawings in those cells (the special-tool tables with a "Shape" column are the usual case). Transcribe the table as text and put each listed image in its cell, with the cell's id as alt text: `![LU00046-00000-R2C1](../../figures/l200/lu/lu00046-00000-r2c1.png)`. Line breaks inside a cell are `<br />`.
- If a manifest `figure` is really a ruled table of text (with or without drawings in some cells), transcribe it as a table and report it under `kinds` as `table`; name the cells that hold drawings in the report.

## Report

Reply with a short report: pages covered, figures placed, uncertain readings (page code, location, what you see), values that are legible but look wrong in the print, and anything on the pages that the conventions do not cover.

Finish with one fenced `json` block listing manifest corrections, empty lists when there are none:

```json
{"ids": {"LU06002-99999": "LU00002-99999"}, "kinds": {"LU-P0276-F1": "table"}, "missing": []}
```

Add `"rotate": {"HW00009-99999": 90}` for a figure whose labels are printed sideways (read from the bottom of the page upwards), so it is turned upright. `ids` maps a manifest id to the number printed on the page (use `null` when nothing is printed). `kinds` maps a manifest id to its correct kind. Add `"drop_cells": ["LU00048-00000-R1C2"]` for any listed cell image that turns out to hold only text; transcribe that text and leave the image unreferenced.
