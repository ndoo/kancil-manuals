# Owner's manual: additions to the transcriber brief

The owner's manual (books `owner` and `owner-bm`) is laid out differently from the service manuals. Follow `PROMPT.md` and `GUIDE.md`, with these additions, which win where they differ.

## Layout

- Pages are landscape with three text columns. Read each column top to bottom, then the next column to the right. A topic heading printed in the band at the top of the page starts the text below it in that column.
- The small pictogram in the top corner and the section tab number at the page edge are decoration and are left out.
- A section starts with a divider page that holds "Section N", the section title and a contents list. The divider page is left out: its title becomes the front-matter `title`, without "Section N". Blank pages are left out.
- The alphabetical index (Section 15) is left out.

## Page images

Each page is one image, `pNNNN-top.png`, cut from the full page; there is no bottom half. A point at (x, y) in the image is at (x + 600, y + 480) on the full page. Manifest boxes and the boxes you report as `missing` are in full-page pixels.

## Language

- Book `owner` is in English and book `owner-bm` is in Bahasa Malaysia. Transcribe the language that is printed, word for word. Never translate, and keep spelling as printed (mark a clear printing typo with `<!-- sic -->`).
- In `owner-bm`, AMARAN is a warning, PERINGATAN or AWAS a caution and NOTA a note. Use the matching admonition type and keep the printed word as its label, for example `:::warning[AMARAN]`.

## Page anchors and references

- The page code is printed in a bottom corner as section and page, for example `2-2`; the front pages carry roman numerals. Write the anchor from the code as printed: `<a id="2-2"></a>`, `<a id="iv"></a>`. A front page without a printed code gets no anchor.
- If the front pages are bound out of order, put them in the order of their roman numerals.
- A reference to a page ("see page 13-4") becomes a link to that section's file: `[13-4](./s13.md#13-4)`. Section files are `intro.md` and `s01.md` to `s14.md`. A reference to a whole section ("see Section 12") stays plain text.

## Figures

- Under each drawing, and under some tables and text blocks, a small code such as `OLE-02002` is printed in tiny type. When you can read the code under a drawing with confidence (enlarge the region), give the drawing that code through `ids` in `corrNN.json`, for example `{"S02-P0021-F2": "OLE-02002"}`, and use the code as the alt text and the file name in lower case. When you cannot read it, keep the manifest id. Never guess a digit.
- Two drawings must not get the same code. If the same code is printed under two drawings, the second keeps its manifest id; say so in the report.
- Symbols printed inside running text or table cells (warning-light symbols, switch markings) are drawings: report each as `missing` with `"framed": false` and a tight box, under an id of the form `<SECTION>-P<page>-M<n>`, for example `S05-P0046-M1`.
- Text printed inside a drawing stays in the image and is not repeated in the Markdown.

## Tables

The maintenance schedules use ○ and ● (or the marks the legend prints) in a grid. Keep the grid as an HTML table with every column, and copy each mark into the cell where it is printed; check the row and column of each mark twice.
