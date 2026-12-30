# Owner's manual: additions to the transcriber brief

The owner's manual (books `owner`, `owner-bm` and `owner-mk1`) is laid out differently from the service manuals. Follow `PROMPT.md` and `GUIDE.md`, with these additions, which win where they differ.

## Layout

- Pages are landscape with three text columns. Read each column top to bottom, then the next column to the right. A topic heading printed in the band at the top of the page starts the text below it in that column.
- The small pictogram in the top corner and the section tab number at the page edge are decoration and are left out.
- A section starts with a divider page that holds "Section N", the section title and a contents list. The divider page is left out: its title becomes the front-matter `title`, without "Section N". Blank pages are left out.
- The alphabetical index (Section 15) is left out.

## Page images

Each page is one image, `pNNNN-top.png`, cut from the full page; there is no bottom half. A point at (x, y) in the image is at (x + 600, y + 480) on the full page. Manifest boxes and the boxes you report as `missing` are in full-page pixels.

In book `owner-mk1` the image is the whole page, so image and full-page coordinates are the same. Its pages come from two scans of different sharpness, and a divider page still carries the reseller's grey watermark.

## Language

- Books `owner` and `owner-mk1` are in English and book `owner-bm` is in Bahasa Malaysia. Transcribe the language that is printed, word for word. Never translate, and keep spelling as printed (mark a clear printing typo with `<!-- sic -->`).
- In `owner-bm`, AMARAN is a warning, PERINGATAN or AWAS a caution and PERHATIAN or NOTA a note. Use the matching admonition type and keep the printed word as its label, for example `:::warning[AMARAN]`.

## Page anchors and references

- The page code is printed in a bottom corner as section and page, for example `2-2`; the front pages carry roman numerals. Write the anchor from the code as printed: `<a id="2-2"></a>`, `<a id="iv"></a>`. A front page without a printed code gets no anchor.
- If the front pages are bound out of order, put them in the order of their roman numerals.
- If a page is scanned twice, transcribe it once and name the repeated source page in your report.
- A reference to a page ("see page 13-4") becomes a link to that section's file: `[13-4](./s13.md#13-4)`. Section files are `intro.md` and `s01.md` to `s14.md`. A reference to a whole section ("see Section 12") stays plain text.

## Figures

- The small codes printed in tiny type, such as `OLE-02002`, close a block of text or a column and do not belong to one drawing. They are left out, and every drawing keeps its manifest id. Leave `ids` empty unless two manifest entries need to swap.
- Symbols printed inside running text or table cells (warning-light symbols, switch markings) are drawings: report each as `missing` with `"framed": false` and a tight box, under an id of the form `<SECTION>-P<page>-M<n>`, for example `S05-P0046-M1`.
- Text printed inside a drawing stays in the image and is not repeated in the Markdown.

## Tables

The maintenance schedules use ○ and ● (or the marks the legend prints) in a grid. Keep the grid as an HTML table with every column, and copy each mark into the cell where it is printed; check the row and column of each mark twice.
