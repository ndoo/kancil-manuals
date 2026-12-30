"""Watermark removal, deskew and levels for rendered pages.

Levels and deskew are ported from the earlier clean_pdf.py, reduced to one grey channel.
"""

from pathlib import Path

import cv2
import numpy as np
import render
from PIL import Image

TEMPLATE_PAGES = 48

# The watermark multiplies the page by about 0.925; anything darker in the median is printed
# content common to all pages (header rule, binder holes) and is left alone.
GAIN_MARK_MAX = 0.955
GAIN_MARK_MIN = 0.88
MARK_MIN_AREA = 400
RESIDUE_WHITE = 222

DESKEW_MAX = 3.0
DESKEW_MIN = 0.1
DESKEW_VAR_RATIO = 1.02
DESKEW_SCALE = 0.25

WHITE_KNEE = 205
WHITE_IN = 236
BLACK_KNEE = 128
BLACK_GAMMA = 2.5
BLACK_IN = 40

DITHER_THRESHOLD = 150

# Greyscale pages of an embedded scan: half the 1-bit pages' resolution, with print showing through.
HALF_RES_WIDTH = 1600
SHOW_THROUGH_KNEE = 150
SHOW_THROUGH_WHITE = 215
SPECKLE_AREA = 2


def _template_path(book: str) -> Path:
    return render.WORK / "watermark" / f"{book}.npy"


def _template_book(book: str) -> str:
    """The longest book of `book`'s scan type; books of one type carry the mark at the same place."""
    books = render.books()
    same = [b for b in books if books[b]["scan"] == books[book]["scan"]]
    return max(same, key=lambda b: books[b]["pages"])


def watermark_gain(book: str) -> np.ndarray:
    """Per-pixel multiplier the watermark applied to `book`'s pages (1.0 outside the mark)."""
    # A short book's median keeps figure ink over the mark's small "SHOP" line.
    book = _template_book(book)
    path = _template_path(book)
    if path.exists():
        return np.load(path)
    n = render.page_count(book)
    pages = np.unique(np.linspace(8, n - 4, TEMPLATE_PAGES).astype(int))
    stack = [render.render(book, int(p)) for p in pages]
    h = min(s.shape[0] for s in stack)
    w = min(s.shape[1] for s in stack)
    median = np.median(np.stack([s[:h, :w] for s in stack]), axis=0).astype(np.uint8)
    # Paper level is taken at a scale wider than the mark's thickest strokes.
    small = cv2.resize(median, None, fx=0.125, fy=0.125, interpolation=cv2.INTER_AREA)
    small = cv2.medianBlur(cv2.dilate(small, np.ones((61, 61), np.uint8)), 31)
    paper = cv2.resize(small, (w, h), interpolation=cv2.INTER_LINEAR).astype(np.float32)
    raw = median.astype(np.float32) / np.maximum(paper, 1.0)

    core = ((raw < GAIN_MARK_MAX) & (raw > GAIN_MARK_MIN)).astype(np.uint8)
    count, labels, stats, _ = cv2.connectedComponentsWithStats(core, connectivity=8)
    keep = np.zeros(count, dtype=bool)
    for i in range(1, count):
        if stats[i, cv2.CC_STAT_AREA] >= MARK_MIN_AREA:
            keep[i] = abs(float(np.median(raw[labels == i])) - 0.925) < 0.02
    body = keep[labels]
    level = float(np.median(raw[body]))
    # The interior gets the one measured level; only the antialiased rim keeps per-pixel values.
    interior = cv2.erode(body.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
    mark = cv2.dilate(body.astype(np.uint8), np.ones((7, 7), np.uint8)).astype(bool)
    gain = np.where(mark, np.clip(raw, level, 1.0), 1.0)
    gain = np.where(interior, level, gain).astype(np.float32)

    path.parent.mkdir(parents=True, exist_ok=True)
    np.save(path, gain)
    return gain


def remove_watermark(page: np.ndarray, gain: np.ndarray) -> np.ndarray:
    h = min(page.shape[0], gain.shape[0])
    w = min(page.shape[1], gain.shape[1])
    out = page.astype(np.float32)
    out[:h, :w] /= gain[:h, :w]
    # Sub-pixel misregistration leaves a faint outline at the mark's edges.
    region = out[:h, :w]
    region[(gain[:h, :w] < 1.0) & (region >= RESIDUE_WHITE)] = 255
    return np.clip(out, 0, 255).astype(np.uint8)


def deskew_angle(page: np.ndarray) -> float:
    _, binary = cv2.threshold(page, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    h, w = binary.shape
    sw, sh = max(1, int(w * DESKEW_SCALE)), max(1, int(h * DESKEW_SCALE))
    small = cv2.resize(binary, (sw, sh), interpolation=cv2.INTER_AREA)
    centre = (sw / 2.0, sh / 2.0)

    def variance(angle: float) -> float:
        m = cv2.getRotationMatrix2D(centre, angle, 1.0)
        rot = cv2.warpAffine(small, m, (sw, sh), flags=cv2.INTER_LINEAR)
        return float(rot.sum(axis=1, dtype=np.float64).var())

    zero = variance(0.0)
    best_angle, best = 0.0, zero
    for angle in np.arange(-DESKEW_MAX, DESKEW_MAX + 0.01, 0.5):
        v = variance(angle)
        if v > best:
            best_angle, best = angle, v
    for angle in np.arange(best_angle - 0.4, best_angle + 0.401, 0.05):
        v = variance(angle)
        if v > best:
            best_angle, best = angle, v
    if zero <= 0 or best < zero * DESKEW_VAR_RATIO or abs(best_angle) < DESKEW_MIN:
        return 0.0
    return float(best_angle)


def rotate(page: np.ndarray, angle: float) -> np.ndarray:
    if angle == 0.0:
        return page
    h, w = page.shape
    m = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1.0)
    return cv2.warpAffine(page, m, (w, h), flags=cv2.INTER_CUBIC, borderValue=255)


def white_stretch(page: np.ndarray) -> np.ndarray:
    h, w = page.shape
    by, bx = int(h * 0.06), int(w * 0.06)
    bright = page[by : h - by, bx : w - bx]
    bright = bright[bright >= 200]
    if bright.size < 1000:
        return page
    white = int(np.bincount(bright, minlength=256)[200:].argmax()) + 200
    return np.clip(page.astype(np.float32) * (255.0 / white), 0, 255).astype(np.uint8)


def column_normalise(page: np.ndarray) -> np.ndarray:
    luma = page.astype(np.float32)
    masked = np.where(luma >= 180, luma, np.nan)
    with np.errstate(all="ignore"):
        col = np.nanpercentile(masked, 95, axis=0)
        row = np.nanpercentile(masked, 95, axis=1)
    target = float(np.nanpercentile(masked, 95)) if np.isfinite(masked).any() else 255.0
    col = np.where(np.isfinite(col), col, target).astype(np.float32)
    row = np.where(np.isfinite(row), row, target).astype(np.float32)
    col = cv2.GaussianBlur(col[None, :], (91, 1), 15)[0]
    row = cv2.GaussianBlur(row[None, :], (91, 1), 15)[0]
    gain = (
        np.minimum(target / np.maximum(col, 1), 1.6)[None, :]
        * np.minimum(target / np.maximum(row, 1), 1.6)[:, None]
    )
    return np.clip(luma * np.maximum(gain, 1.0), 0, 255).astype(np.uint8)


def levels(page: np.ndarray) -> np.ndarray:
    out = page.astype(np.float32)
    hi = out > WHITE_KNEE
    out[hi] = WHITE_KNEE + (out[hi] - WHITE_KNEE) * ((255.0 - WHITE_KNEE) / (WHITE_IN - WHITE_KNEE))
    lo = out < BLACK_KNEE
    out[lo] = np.power(out[lo] / BLACK_KNEE, BLACK_GAMMA) * BLACK_KNEE
    out[out <= BLACK_IN * (BLACK_IN / BLACK_KNEE) ** (BLACK_GAMMA - 1)] = 0
    return np.clip(out, 0, 255).astype(np.uint8)


def despeckle(page: np.ndarray, largest: int = SPECKLE_AREA) -> np.ndarray:
    """Flip ink and paper specks of up to `largest` pixels in a bilevel page."""
    out = page.copy()
    for value in (0, 255):
        _, labels, stats, _ = cv2.connectedComponentsWithStats(
            (out == value).astype(np.uint8), connectivity=8
        )
        small = stats[:, cv2.CC_STAT_AREA] <= largest
        small[0] = False
        out[small[labels]] = 255 - value
    return out


def clean(book: str, page_no: int) -> np.ndarray:
    """Return the cleaned greyscale page (white 255, ink 0)."""
    scan = render.books()[book]["scan"]
    page = render.render(book, page_no)
    if scan == "ccitt200":
        return rotate(page, deskew_angle(page))
    if scan == "embedded":
        if np.unique(page).size > 2:
            if page.shape[1] < HALF_RES_WIDTH:
                page = cv2.resize(page, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
            out = page.astype(np.float32)
            hi = out > SHOW_THROUGH_KNEE
            gain = (255.0 - SHOW_THROUGH_KNEE) / (SHOW_THROUGH_WHITE - SHOW_THROUGH_KNEE)
            out[hi] = SHOW_THROUGH_KNEE + (out[hi] - SHOW_THROUGH_KNEE) * gain
            page = np.clip(out, 0, 255).astype(np.uint8)
        return rotate(page, deskew_angle(page))
    if scan == "dither212":
        page = despeckle(np.where(page < DITHER_THRESHOLD, 0, 255).astype(np.uint8))
        return rotate(page, deskew_angle(page))
    page = remove_watermark(page, watermark_gain(book))
    page = rotate(page, deskew_angle(page))
    page = white_stretch(page)
    page = column_normalise(page)
    return levels(page)


def cleaned_path(book: str, page_no: int) -> Path:
    return render.WORK / "pages" / book / f"{page_no:04d}.png"


def clean_to_file(book: str, page_no: int) -> Path:
    path = cleaned_path(book, page_no)
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        Image.fromarray(clean(book, page_no)).save(path, optimize=True)
    return path


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser(description="Clean pages of one book into work/pages/")
    ap.add_argument("book")
    ap.add_argument("first", type=int)
    ap.add_argument("last", type=int)
    args = ap.parse_args()
    for p in range(args.first, args.last + 1):
        print(clean_to_file(args.book, p))
