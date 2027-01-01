# Guidance for agents

This repository turns page scans of the Perodua Kancil service manuals into a Docusaurus site. The decisions below were made by the maintainer and apply to every change. The page scans, the extraction scripts and the transcriber's guide are kept by the maintainer outside this repository.

## Content

- Values, units, part numbers and codes follow the printed manual. In the English manuals, a misprint is corrected when the maintainer has approved the change and the manual itself, a unit conversion or arithmetic shows the right reading.
- In the English manuals, clear language errors in the print are corrected: misspellings, wrong or missing words and broken grammar. An awkward but understandable sentence keeps the manual's wording. Dated spellings the manual uses on purpose, such as "Trouble Shooting", stay as printed.
- A hidden `<!-- sic -->` comment after a word means the print looks wrong there and was left on purpose: the right reading is not certain, or the maintainer has not approved a correction.
- The Bahasa Malaysia manual follows the print, including its mistakes, and a misspelling keeps the `sic` comment.
- Part numbers are the exception to exact punctuation: they are written with plain hyphens and no spaces (`82141-87206-000`), so they can be searched and copied.
- When a reading looks wrong, check it against the original page scan before changing anything. The scan decides.
- Page layout and pagination are dropped. One file holds one section, filed as `docs/<year range>/<book>/<section code>.md`.
- The year ranges are `1990-2001` and `2002-2009`. A section that is identical in both is published once under 1990-2001 with a redirect from the other. A section with any difference, however small, is published in full under both.

## Headings and navigation

- Headings are in title case, whatever the printed capitalisation. Abbreviations such as SST and EFI stay in capitals.
- Headings carry no printed number: `3. TROUBLE SHOOTING` becomes `## Trouble Shooting`. Step numbers inside procedures stay as printed.
- The printed title page and its contents list are left out. The sidebar and the on-page table of contents take their place.
- Each printed page start keeps one hidden anchor named after its page code (`<a id="em-55"></a>`), so a printed reference such as "See page EM-55" can link to it. Add no other hand-made anchors or link resolvers for navigation.
- Steps printed with letters (`a.`, `b.`) are paragraphs that keep the printed letter.
- The `description` in a section's front matter lists the section's `##` headings.

## Figures

- A figure is cropped inside its printed frame, rotated square to that frame, and given a redrawn black border of fixed width. The printed figure number stays out of the image.
- The printed figure number must survive in three places: the file name (lower case), the image's alt text, and the section's `figures.yml`. Never drop or invent one. A figure with no readable number gets a synthetic id and a note, and a person or transcriber then reads the number from the page. Where the book prints no number under a frame, as in the L201 supplement, the synthetic id stays as the figure's id (`EM-P0030-F1`, or `EM-P0044-M1` for a drawing added by hand).
- A diagram printed sideways is turned 90° clockwise so its labels read upright, and its `figures.yml` entry records `rotate: 90`.
- Figure numbers have the form `EM00218-99999`: two section letters, five digits, a dash, five digits.
- A figure sits directly after the step it was printed beside, inside that step's list item.
- Greyscale scans are saved as 9-level greyscale PNG, which holds an exact 50% grey. Bilevel sources are saved as 1-bit PNG. All PNGs go through `oxipng`.
- A table is transcribed as text. A drawing inside a table cell is the only part saved as an image, with the id `<table number>-R<row>C<column>`.
- The reseller watermark is removed from the page before anything is cropped.

## Parts catalogue

- The catalogue under `docs/parts/` sits outside the factory manual hierarchy. It is compiled from parts catalogues and parts listings, so the rule that text follows the printed manual applies to it as "follows the cited source".
- The data is the CSV tables in `data/parts/`, constrained by `data/parts/schema.json`. `python tools/parts.py` writes the pages from them, and the pages are never edited by hand. Page prose lives in `data/parts/intro/`.
- A part number is written as two groups (`91611-60612`). A third group is kept only when it is not `000`.
- Every usage row names its figure, and its callout where the figure prints one. A reference number is written without leading zeros (`11`), and a mark the figure prints as `※A` or `※1` is written `*A` or `*1`. A row confirmed by a second source names that source in `confirmed_by`.
- Each model sold in Malaysia is read from one catalogue variant, the closest to its model code in the manual's Vehicle Models table. A figure belongs to one variant and shows that variant's drawings and rows only, so a figure number shared by two models appears once for each. `data/parts/sources.csv` names the model each source stands for.
- A source from another market carries a `caution` sentence, which every one of its figures shows in a box. A row that the Asia-market catalogue does not list under the same figure number has `market` set to that source's market (`europe`, `japan`); the box then becomes a warning that counts those rows, and the Notes column marks them. The transaxle group is exempt from the comparison. The Japan edition's dealer accessory groups (91 to 95) are left out.
- The catalogue covers the right-hand-drive five-door car. A drawing printed for left-hand drive only is left out, and so is a row the drawing marks as left-hand drive or three-door only. The same holds for a row the drawing marks for equipment no Kancil has (four-wheel drive, air bag, canvas top, the TR-XX and X4R trims), and for fuel injection and the automatic transmission. A row the drawing marks as Europe-only is kept under a Europe-edition figure alone, with `market` set to `europe`. A part number read off a drawing with no catalogue text to check it against carries the note "Read from the drawing alone".
- A catalogue scan may be rehosted under `docs/figures/parts/<group>/` with a `figures.yml` entry, named after the drawing number printed on it (`113-3202-01`), using the clearest copy at its true resolution. A photograph of a catalogue page is never copied into the repository. It is cited by its URL, or by description alone when it sits on a seller's listing.
- A group page is titled with its two-digit group and a short name from `data/parts/groups.csv`. The names are written for this site; figure titles stay the catalogue's own. Group pages are filed under the catalogue's four sections (`engine`, `chassis`, `body`, `electrical`), which the same table assigns.
- A fastener's size carries its basis: `number` (decoded from the part number as on EM-119), `series` (decoded from a `93xxx-` screw number, whose second group gives the diameter and length), `catalogue` or `measured`.
- A fastener's shape is one row in `data/parts/fastener_shapes.csv`, read from the drawing the row names or taken from its number series. A detail that is unclear in the drawing stays blank. A shape may also come from a seller's listing of the same number or its listed replacement, by its photograph or its part name (`listing`), or from a report by someone who has seen or handled the part (`observation`). Either one replaces a reading from the drawing. A listing whose photograph and name disagree is not used. "Not confirmed" is used only for a detail that cannot be clearly determined or read; anything else is best effort and names its source.
- A fastener's finish, material and threaded length are recorded only from a catalogue, the manual or a measured part. A finish may also come from photographs of parts with the same number (`photo`) when they settle it with high confidence; it stays blank when they disagree. A `93xxx-` screw whose second group starts with `5` is black (`series`); a `1` there covers both silver and yellow plating, so it sets no finish. `detail_basis` gives the source of the finish and threaded length, and `material_basis` that of the material (`measured` covers a part inspected in hand).
- `data/parts/manual_refs.csv` links a catalogue figure to the manual pages for that assembly. `docs/parts/identifier.mdx` and `src/data/fasteners.json` are generated by `tools/parts.py`.
- A fastener's generic specification is derived on the page from its thread, the pitch in the manual's torque table (EM-120) and the ISO 898-1 class that covers its strength division. The `generic_spec` column holds a value only where that derivation is wrong or incomplete.
- Generic components that replace part of an assembly (connector housings, pins, bulbs) have their own tables. A number that was matched from a drawing or photograph and never read from a part is marked `*`. The mark is left off when the connector's shape identifies it: no other connector family is close enough in shape to be mistaken for it or to mate in its place. Prose longer than a few words goes in a footnote under the table.
- A catalogue page names its sources in a Sources section at its foot, never beside a figure or in the page prose; the caution box of a figure from another market is the exception. The catalogue carries no link to a parts seller or shop: a source read on a seller's page is named without its URL. The service page is the exception: it may link to a shop listed in `data/parts/shops.csv`, which holds brands' official stores and sellers the maintainer has approved.
- An interchange row carries its basis: `same-number` only when the number was found in the other maker's catalogue, `supersession`, or `dimensional`.
- The service page covers every model in the manuals, and each specification links to the page it came from. An equivalent backed only by a seller's listing is marked `*`. The page prints no prices or sales figures and does not mention products that were left out.
- Engine oils are listed only in a grade the manual's viscosity chart shows. An oil under another car maker's name is left out, except Perodua's and Toyota's.
- Batteries are maintenance-free only, with the factory terminal layout (a size code ending in L).

## Workflow

- The main session runs the scripts and assembles the result. Transcription of page images is delegated to subagents, about eight pages each, with Sonnet for prose and steps and Opus for dense tables and wiring pages.
- Each section goes through the maintainer's extraction scripts, the transcribers, then assembly. Fix a recurring problem in the scripts or the guide, so later sections inherit the fix.
- A decision that changes how sections look or link is applied to the existing sections and merged in its own pull request before the next section is added.
- The source PDFs, the scripts that read them, `work/` and `review/` stay out of the repository, and no local path is written into a tracked file.
- Python runs from the maintainer's virtual environment with `pyyaml` and `ruff`.

## Checks before a pull request

```sh
ruff check tools && ruff format --check tools
python tools/check.py
npx cspell@10.7.0 lint --no-progress
npm run build
```

`tools/check.py` verifies that every image has a manifest entry and is referenced exactly once with its id as alt text; a parts catalogue drawing may be referenced once for each model whose figure prints it. It also validates the parts tables against their schema and fails when a generated parts page is out of date. `npm run build` fails on a broken link or anchor. CI runs the same checks plus `actionlint`, and every job is required on `main`.

`cspell` checks the spelling of the English manuals, the overview pages, the parts catalogue intros and the Markdown files at the root. It skips the Bahasa Malaysia manual and the generated catalogue pages, which follow their sources, and any word followed by a `sic` comment. A correct word that it does not know goes in `cspell-words.txt`. A misprint in the manual is corrected or marked `sic`, and never added to that list.

## Repository rules

- `main` is protected: changes arrive by pull request, merges are squash merges, and history is linear.
- One pull request holds one section, or one tooling or convention change.
- The tooling and site configuration are MIT licensed. The manual content under `docs/` carries no licence, and neither do the catalogue figures under `docs/figures/parts/`.
