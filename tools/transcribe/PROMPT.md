# Transcriber brief

You are transcribing scanned pages of a car service manual into Markdown. The request that sent you here gives four values: the unit directory, your page range, your part number, and whether you write the front matter (with the `sidebar_position` to use).

Work only inside this repository. Do not run git. Write only the three output files named below, plus scratch files under the unit's `scratch/` directory if you need to enlarge a region.

## Steps

1. Read `tools/transcribe/GUIDE.md` in full and follow it exactly.
2. The unit directory holds, for each source page `NNNN`: `pNNNN-top.png` and `pNNNN-bottom.png` (the cleaned page as two overlapping halves; read both), `pNNNN.ocr.txt` (Tesseract text, a cross-check only), `figures.yml` (the manifest for the whole unit: id, kind, page, box, file) and `frames/` (whole-frame crops of manifest entries of kind `table`).
3. If your range does not start the section, read the bottom half of the page before your first page to learn the heading level and list numbering you continue from. Do not transcribe it.
4. Transcribe your pages in order into `partNN.md` in the unit directory, where `NN` is your two-digit part number.
5. Write `corrNN.json` and `reportNN.md` in the unit directory, as described below.
6. Reply with at most five lines: pages covered, figures placed, number of missing figures, number of `[?]` marks, and anything that blocks assembly.

## Front matter

Only the transcriber told to write it does so, at the top of the part:

```
---
title: "<section name from the title page, in title case>"
sidebar_position: <given number>
---
```

The title page itself is left out, as the guide says. Every other part starts directly with the anchor of its first page.

## Page references to other sections

Write a reference to a page of another section as a link to that section's file, named by its two-letter code in lower case: `[BR-12](./br.md#br-12)`. Do this even when that file does not exist yet.

## Figure numbers without a drawing

A figure number printed beside a block of text or an unframed list, with no drawing, is left out. Do not report it as missing.

## corrNN.json

One JSON object, with empty values when there is nothing to report:

```json
{
  "ids": {"EM00218-89999": "EM00218-99999"},
  "kinds": {"EM00220-00000": "table"},
  "drop_cells": [],
  "rotate": {"EM00230-99999": 90},
  "missing": [{"id": "EM00231-99999", "page": 120, "box": [1520, 940, 2365, 1500], "framed": true}]
}
```

- `ids`, `kinds`, `drop_cells` and `rotate` are as the guide describes. Keys are manifest ids.
- `missing` lists each drawing on your pages that has no manifest entry. Reference it in your part at `../../figures/<book>/<section>/<printed number in lower case>.png` like any other figure. `box` is your best estimate of the frame as `[left, top, right, bottom]` in full-page pixels: the page is as wide as the half images, the top half starts at y = 0, and the bottom half ends at the page's full height. Set `framed` to `false` for a drawing printed without a frame, and make its box enclose the whole drawing.

## reportNN.md

A short report for the maintainer: uncertain readings (page code, location, what you see), values that are legible but look wrong in the print, structure choices that the guide does not settle, and on which heading and list level your part ends.
