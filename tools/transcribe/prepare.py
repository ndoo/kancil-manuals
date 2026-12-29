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


def prepare(book: str, section: str, first: int, last: int) -> Path:
    """Write work/units/<book>-<section>-<first>-<last>/ and return its path."""
    section = section.lower()
    unit = render.WORK / "units" / f"{book}-{section}-{first:04d}-{last:04d}"
    unit.mkdir(parents=True, exist_ok=True)
    fig_dir = render.ROOT / "docs" / "figures" / book / section
    manifest = []
    for page_no in range(first, last + 1):
        page = np.array(Image.open(clean.clean_to_file(book, page_no)))
        h = page.shape[0]
        cut = int(h * (0.5 + HALF_OVERLAP))
        # Halves keep small print legible when the reader downsizes large images.
        Image.fromarray(page[:cut]).save(unit / f"p{page_no:04d}-top.png", optimize=True)
        Image.fromarray(page[h - cut :]).save(unit / f"p{page_no:04d}-bottom.png", optimize=True)
        (unit / f"p{page_no:04d}.ocr.txt").write_text(
            pytesseract.image_to_string(Image.fromarray(page), config="--psm 3")
        )
        for fig in figures.detect(book, page_no, page, section):
            entry = figures.as_dict(fig)
            if fig.kind == "figure":
                crop = figures.crop(page, fig)
                img = figures.render_figure(crop, fig.mode)
                path = fig_dir / f"{fig.id.lower()}.png"
                figures.save_png(img, path)
                entry["file"] = str(path.relative_to(render.ROOT / "docs"))
            manifest.append(entry)
    (unit / "figures.yml").write_text(yaml.safe_dump(manifest, sort_keys=False, default_flow_style=None))
    return unit


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("book")
    ap.add_argument("section")
    ap.add_argument("first", type=int)
    ap.add_argument("last", type=int)
    a = ap.parse_args()
    print(prepare(a.book, a.section, a.first, a.last))
