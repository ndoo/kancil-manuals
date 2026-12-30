"""Reconstruct source pages as 8-bit greyscale arrays at the scan's native resolution."""

import io
import os
from functools import lru_cache
from pathlib import Path

import numpy as np
import pymupdf
import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "work"


def source_dir() -> Path:
    src = os.environ.get("KANCIL_SRC")
    if not src:
        raise SystemExit("Set KANCIL_SRC to the directory holding the source PDFs")
    return Path(src)


@lru_cache
def books() -> dict:
    return yaml.safe_load((ROOT / "data" / "books.yml").read_text())["books"]


@lru_cache(maxsize=4)
def _open(book: str) -> pymupdf.Document:
    return pymupdf.open(source_dir() / books()[book]["file"])


def page_count(book: str) -> int:
    return len(_open(book))


def render(book: str, page: int) -> np.ndarray:
    """Return page `page` (1-indexed) of `book` as a greyscale uint8 array."""
    cfg = books()[book]
    doc = _open(book)
    pg = doc[page - 1]
    if cfg["scan"] == "ccitt200":
        scan = _largest_bilevel_image(doc, pg)
        if scan is not None:
            return scan
    if cfg["scan"] == "embedded":
        scan = _largest_scan_image(doc, pg)
        if scan is not None:
            return scan
    zoom = cfg["dpi"] / 72.0
    pix = pg.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom), colorspace=pymupdf.csGRAY, alpha=False)
    return np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width).copy()


def _largest_bilevel_image(doc: pymupdf.Document, pg: pymupdf.Page) -> np.ndarray | None:
    # The scan is the 1-bit image; the watermark is a separate RGB overlay that is skipped.
    best = None
    for img in pg.get_images(full=True):
        xref, bpc = img[0], img[4]
        if bpc != 1:
            continue
        if best is None or img[2] * img[3] > best[1]:
            best = (xref, img[2] * img[3])
    if best is None:
        return None
    data = doc.extract_image(best[0])["image"]
    return np.array(Image.open(io.BytesIO(data)).convert("L"))


WATERMARK_SIZE = (1414, 2000)


def _largest_scan_image(doc: pymupdf.Document, pg: pymupdf.Page) -> np.ndarray | None:
    # Pages hold one scan, 1-bit or greyscale, under the watermark overlay; composed pages have none.
    scans = [i for i in pg.get_images(full=True) if (i[2], i[3]) != WATERMARK_SIZE and i[5] == "DeviceGray"]
    if not scans:
        return None
    xref = max(scans, key=lambda i: i[2] * i[3])[0]
    return np.array(Image.open(io.BytesIO(doc.extract_image(xref)["image"])).convert("L"))
