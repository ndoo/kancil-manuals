# Perodua Kancil Manuals

The Perodua Kancil factory service and owner's manuals as a searchable website, for owners and mechanics working on the car. The site is at <https://ndoo.github.io/kancil-manuals/>.

The manuals are filed by model year, then by manual, then by section:

- **1990-2001**: the L200 service manual, its L201 supplement and the owner's manual.
- **2002-2009**: the D18A service manual, the ED-DE engine supplement and the owner's manual in English and Bahasa Malaysia.

A section that is identical in both year ranges is published once, and the other year range links to it. A section with any difference is published in full under both.

## Parts catalogue

Beside the manuals, the site carries a parts catalogue compiled from parts catalogues and parts listings for the Kancil and for the Daihatsu Mira L200 and L201 it is built on. Each row cites the catalogue figure it was read from. Standard bolts, studs and nuts are listed with the size and strength division their part number encodes.

The catalogue's data is the set of CSV tables in `data/parts/`, and `python tools/parts.py` writes the pages under `docs/parts/` from them. `python tools/parts.py --sqlite parts.sqlite` also loads the tables into a SQLite file for queries.

## How the content is made

The source manuals are page scans. Each page is cleaned, its diagrams are cut out, and its text is transcribed into Markdown, section by section.

- Text, values, units and part numbers follow the printed manual, including its mistakes.
- Page layout and pagination are dropped. Each printed page start keeps a hidden anchor named after its page code (for example `em-55`), so page references inside the manual still link to the right place.
- Each diagram is cropped to its frame and saved as a greyscale PNG. Its printed figure number (for example `EM00218-99999`) is the file name and the image's alternative text, and is listed in the section's `figures.yml`.
- A diagram is placed directly after the step it sat beside on the printed page.

Sections are added as they are transcribed and checked, so the site is incomplete until every manual is done. If you find a transcription error, please open an issue naming the section and page code.

## Repository layout

| Path | Contents |
|---|---|
| `docs/` | The manual: Markdown sections and `figures/` |
| `data/` | Book list, chapter map, hand-placed frames, redirects and the parts tables |
| `tools/` | Python pipeline that renders, cleans, crops and prepares pages for transcription |
| `src/`, `docusaurus.config.js`, `sidebars.js` | Docusaurus site |

## Building the site

```sh
npm ci
npm run build
npm run serve
```

Search works in the production build served by `npm run serve`; the development server (`npm start`) has no search index.

## Running the pipeline

The pipeline needs the source PDFs, which stay outside this repository. Point `KANCIL_SRC` at the directory that holds them, then:

```sh
pip install pymupdf opencv-python-headless numpy pillow pytesseract pyyaml
python tools/inventory.py l200                    # chapter map from page headers
python tools/transcribe/prepare.py l200 lu 271 285  # clean pages and cut figures for one section
python tools/review.py sample l200:120:em         # review sheet for a page
```

It also needs `tesseract` and `oxipng` on the path.

## Licence

The tooling and site configuration are under the MIT licence (see `LICENSE`). The manual content under `docs/` is the work of Perodua and carries no licence from this repository.
