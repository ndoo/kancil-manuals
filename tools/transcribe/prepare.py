"""Prepare a transcription work unit: page images, figure crops, manifest and OCR text."""

import argparse
import sys
from pathlib import Path

import numpy as np
import pytesseract
import yaml
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import clean
import figures
import render

HALF_OVERLAP = 0.06
LANDSCAPE_WINDOW = (600, 480, 2720, 2100)


def prepare(book: str, section: str, first: int, last: int) -> Path:
    """Write work/units/<book>-<section>-<first>-<last>/ and return its path."""
    section = section.lower()
    unit = render.WORK / "units" / f"{book}-{section}-{first:04d}-{last:04d}"
    unit.mkdir(parents=True, exist_ok=True)
    fig_dir = render.ROOT / "docs" / "figures" / book / section
    manifest = []
    for page_no in range(first, last + 1):
        page = np.array(Image.open(clean.clean_to_file(book, page_no)))
        h, w = page.shape
        if w > h:
            # A landscape page in wide margins reads best as one image of its printed area.
            x0, y0, x1, y1 = LANDSCAPE_WINDOW if render.books()[book]["scan"] == "mixed" else (0, 0, w, h)
            Image.fromarray(page[y0:y1, x0:x1]).save(unit / f"p{page_no:04d}-top.png", optimize=True)
        else:
            cut = int(h * (0.5 + HALF_OVERLAP))
            # Halves keep small print legible when the reader downsizes large images.
            Image.fromarray(page[:cut]).save(unit / f"p{page_no:04d}-top.png", optimize=True)
            Image.fromarray(page[h - cut :]).save(unit / f"p{page_no:04d}-bottom.png", optimize=True)
        (unit / f"p{page_no:04d}.ocr.txt").write_text(
            pytesseract.image_to_string(Image.fromarray(page), config="--psm 3")
        )
        for fig in figures.detect(book, page_no, page, section):
            entry = figures.as_dict(fig)
            whole = figures.render_figure(figures.crop(page, fig), fig.mode)
            if fig.kind == "figure":
                path = fig_dir / f"{fig.id.lower()}.png"
                figures.save_png(whole, path)
                entry["file"] = str(path.relative_to(render.ROOT / "docs"))
            else:
                # Kept outside docs/ in case the transcriber finds this is a figure after all.
                figures.save_png(whole, unit / "frames" / f"{fig.id.lower()}.png")
                cells = []
                for row, col, cell in figures.image_cells(page, fig):
                    cid = figures.cell_id(fig.id, row, col)
                    path = fig_dir / f"{cid.lower()}.png"
                    figures.save_png(figures.render_figure(cell, fig.mode), path)
                    cells.append(
                        {
                            "id": cid,
                            "row": row,
                            "col": col,
                            "file": str(path.relative_to(render.ROOT / "docs")),
                        }
                    )
                if cells:
                    entry["cells"] = cells
            manifest.append(entry)
    (unit / "figures.yml").write_text(yaml.safe_dump(manifest, sort_keys=False, default_flow_style=None))
    dedupe(unit)
    return unit


def dedupe(unit: Path, remove_later: bool = False) -> list[str]:
    """Give later figures that share a misread id a synthetic one, and crop each of them again.

    With remove_later, the later entries are removed instead, for a unit whose transcribers already
    reported them as missing.
    """
    book, section = unit.name.rsplit("-", 3)[:2]
    path = unit / "figures.yml"
    manifest = yaml.safe_load(path.read_text()) or []
    seen: dict[str, int] = {}
    changed = []
    for entry in manifest:
        seen[entry["id"]] = seen.get(entry["id"], 0) + 1
    again = {i for i, n in seen.items() if n > 1}
    first = set()
    for n, entry in enumerate(list(manifest)):
        if entry["id"] not in again:
            continue
        if entry["id"] in first and remove_later:
            manifest.remove(entry)
            changed.append(f"removed {entry['id']} p{entry['page']}")
            continue
        if entry["id"] in first:
            entry["id"] = f"{section.upper()}-P{entry['page']:04d}-D{n}"
            entry["synthetic"] = True
            entry["notes"] = ["figure number read the same as another figure's; verify against the page"]
        first.add(entry["id"]) if not entry.get("synthetic") else None
        if entry["kind"] == "figure":
            page = np.array(Image.open(clean.clean_to_file(book, entry["page"])))
            fig = figures.Figure(
                id=entry["id"], kind="figure", page=entry["page"], book=book, box=entry["box"],
                id_text="", mode=entry["mode"], angle=entry["angle"],
            )  # fmt: skip
            out = render.ROOT / "docs" / "figures" / book / section / f"{entry['id'].lower()}.png"
            figures.save_png(figures.render_figure(figures.crop(page, fig), fig.mode), out)
            entry["file"] = str(out.relative_to(render.ROOT / "docs"))
        changed.append(entry["id"])
    if changed:
        path.write_text(yaml.safe_dump(manifest, sort_keys=False, default_flow_style=None))
    return changed


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("book")
    ap.add_argument("section")
    ap.add_argument("first", type=int)
    ap.add_argument("last", type=int)
    a = ap.parse_args()
    print(prepare(a.book, a.section, a.first, a.last))
