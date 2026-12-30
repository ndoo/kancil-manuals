"""Find framed figures on a cleaned page, crop them to the frame and read their numbers.

The printed figure number sits under the frame's bottom-right corner. It is kept out of the
raster and recorded as the figure id (filename, alt text, manifest entry).
"""

import re
import subprocess
from dataclasses import asdict, dataclass, field
from functools import cache

import cv2
import numpy as np
import pytesseract
import render
import yaml
from PIL import Image

ID_RE = re.compile(r"^[A-Z]{2}\d{5}-\d{5}$")
TOKEN_RE = re.compile(r"([A-Z0-9]{6,9})-([A-Z0-9]{5})")
TO_DIGIT = str.maketrans("OQDBSIZGL", "000851261")
TO_LETTER = str.maketrans("0158", "OISB")
EDGE_INK_MIN = 0.7
FRAME_INK = 180


@dataclass
class Figure:
    id: str | None
    kind: str  # figure | table
    page: int
    book: str
    box: list[int]  # x0, y0, x1, y1 in cleaned-page pixels
    id_text: str = ""
    synthetic: bool = False
    mode: str = "1bit"  # 1bit | greyN (N evenly spaced levels)
    angle: float = 0.0  # degrees the frame is rotated on the page
    notes: list[str] = field(default_factory=list)


def _edge_ink(binary: np.ndarray, x0: int, y0: int, x1: int, y1: int, band: int) -> float:
    edges = [
        binary[y0 : y0 + band, x0:x1].max(axis=0),
        binary[y1 - band : y1, x0:x1].max(axis=0),
        binary[y0:y1, x0 : x0 + band].max(axis=1),
        binary[y0:y1, x1 - band : x1].max(axis=1),
    ]
    return min(float(e.mean()) for e in edges)


def _snap(mask: np.ndarray, x: int, y: int, reach: int) -> tuple[int, int, int, int]:
    """Shrink a component's box to the outermost rows and columns that hold a full-length line."""
    spans = []
    for axis in (1, 0):
        full = np.flatnonzero(mask.mean(axis=axis) > 0.5)
        if full.size == 0:
            return x, y, 0, 0
        lo, hi = int(full[0]) - reach // 2, int(full[-1]) + reach // 2 + 1
        spans.append((max(0, lo), min(mask.shape[1 - axis], hi)))
    (r0, r1), (c0, c1) = spans
    return x + c0, y + r0, c1 - c0, r1 - r0


def _ruling_lines(binary: np.ndarray, x0: int, y0: int, x1: int, y1: int) -> tuple[int, int]:
    """Count interior rules spanning the box, horizontal then vertical. Figures have none."""
    inner = binary[y0 + 8 : y1 - 8, x0 + 8 : x1 - 8]
    rows = inner.mean(axis=1) > 0.9
    cols = inner.mean(axis=0) > 0.9
    return tuple(int(np.count_nonzero(np.diff(v.astype(np.int8)) == 1)) for v in (rows, cols))


def _frame_angle(labels: np.ndarray, label: int, x: int, y: int, w: int, h: int) -> float:
    """Angle of the frame from straight-line fits to its top and bottom edges."""
    mask = labels[y : y + h, x : x + w] == label
    cols = np.arange(int(w * 0.1), int(w * 0.9))
    slopes = []
    for rows in (mask.argmax(axis=0), h - 1 - mask[::-1].argmax(axis=0)):
        ys = rows[cols].astype(np.float64)
        keep = np.abs(ys - np.median(ys)) < max(6.0, 0.02 * w)
        if keep.sum() > w * 0.4:
            slopes.append(np.polyfit(cols[keep], ys[keep], 1)[0])
    if not slopes:
        return 0.0
    return float(np.degrees(np.arctan(np.mean(slopes))))


def find_frames(
    page: np.ndarray, dpi: int, edge_min: float = EDGE_INK_MIN
) -> list[tuple[int, int, int, int, str, float]]:
    scale = dpi / 316.0
    binary = (page < FRAME_INK).astype(np.uint8)
    count, labels, stats, _ = cv2.connectedComponentsWithStats(binary, connectivity=8)
    band = max(3, int(6 * scale))
    frames = []
    for i in range(1, count):
        x, y, w, h, _ = stats[i]
        if w < 300 * scale or h < 150 * scale:
            continue
        if w > page.shape[1] * 0.97 and h > page.shape[0] * 0.97:
            continue
        # A tilted frame drifts off its bounding box in proportion to its size.
        reach = max(band, int(0.012 * max(w, h)))
        if _edge_ink(binary, x, y, x + w, y + h, reach) < edge_min:
            # Ink touching the frame from outside inflates the bounding box.
            x, y, w, h = _snap(labels[y : y + h, x : x + w] == i, x, y, reach)
            if w < 300 * scale or h < 150 * scale:
                continue
            if _edge_ink(binary, x, y, x + w, y + h, reach) < edge_min:
                continue
        across, down = _ruling_lines(binary, x, y, x + w, y + h)
        kind = "table" if across >= 2 or (across >= 1 and down >= 1) else "figure"
        angle = _frame_angle(labels, i, x, y, w, h)
        frames.append((int(x), int(y), int(x + w), int(y + h), kind, angle))
    outer = []
    for f in frames:
        inside = any(
            g is not f and g[0] <= f[0] and g[1] <= f[1] and g[2] >= f[2] and g[3] >= f[3] for g in frames
        )
        if not inside:
            outer.append(f)
    return sorted(outer, key=lambda f: (f[1], f[0]))


def read_id(
    page: np.ndarray, box: tuple[int, int, int, int], dpi: int, section: str | None = None
) -> tuple[str | None, str, bool]:
    """OCR the number under the frame's bottom-right corner. Returns id, raw text, exact-read flag."""
    scale = dpi / 316.0
    x0, _, x1, y1 = box
    sx0 = max(x0, x1 - int(420 * scale))
    strip = page[y1 + 2 : y1 + int(46 * scale), sx0 : x1 + int(10 * scale)]
    if strip.size == 0 or (strip < 128).mean() < 0.005:
        return None, "", False
    big = cv2.resize(strip, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
    big = cv2.copyMakeBorder(big, 20, 20, 20, 20, cv2.BORDER_CONSTANT, value=255)
    # The format is fixed (2 section letters, 5 digits, dash, 5 digits), so only those glyphs are allowed.
    image = Image.fromarray(big)
    prefix = section.upper() if section else ""

    def ocr(letters: str) -> str:
        cfg = f"--psm 7 -c tessedit_char_whitelist={letters}0123456789-"
        return pytesseract.image_to_string(image, config=cfg).strip()

    # First pass allows only the section's own letters, so O cannot stand in for 0.
    text = ocr(prefix) if prefix else ""
    compact = text.replace(" ", "")
    if prefix and ID_RE.match(compact) and compact.startswith(prefix):
        return compact, text, True
    text = ocr("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    compact = text.replace(" ", "")
    if ID_RE.match(compact) and compact.startswith(prefix):
        return compact, text, True
    fixed = normalise_id(text)
    if fixed and prefix and not fixed.startswith(prefix):
        fixed = prefix + fixed[2:]
    return fixed, text, False


def normalise_id(text: str) -> str | None:
    """Repair letter/digit confusions using the fixed shape: 2 letters, 5 digits, dash, 5 digits."""
    m = TOKEN_RE.search(text.replace(" ", ""))
    if not m:
        return None
    head, tail = m.groups()
    fixed = f"{head[:2].translate(TO_LETTER)}{head[-5:].translate(TO_DIGIT)}-{tail.translate(TO_DIGIT)}"
    return fixed if ID_RE.match(fixed) else None


def to_1bit(crop: np.ndarray) -> Image.Image:
    return Image.fromarray(np.where(crop < 140, 0, 255).astype(np.uint8)).convert("1")


def to_grey(crop: np.ndarray, levels: int = 16) -> Image.Image:
    """Quantise to `levels` evenly spaced greys with exact black and white, as a palette image.

    An odd count puts a step at exactly 50% grey, the tone the manual's shaded fills use.
    """
    step = 255.0 / (levels - 1)
    index = np.round(crop.astype(np.float32) / step).astype(np.uint8)
    img = Image.fromarray(index, mode="P")
    img.putpalette([v for i in range(levels) for v in (round(i * step),) * 3])
    return img


def render_figure(crop: np.ndarray, mode: str) -> Image.Image:
    return to_1bit(crop) if mode == "1bit" else to_grey(crop, int(mode.removeprefix("grey")))


def save_png(img: Image.Image, path) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    if img.mode == "P":
        img.save(path, bits=2 if len(img.getpalette()) <= 12 else 4, optimize=True)
    else:
        img.save(path, optimize=True)
    subprocess.run(["oxipng", "-q", "-o", "4", "--strip", "safe", str(path)], check=True)
    return path.stat().st_size


SUFFIXES = ("99999", "00000")


@cache
def manual_frames() -> dict:
    path = render.ROOT / "data" / "frames.yml"
    return yaml.safe_load(path.read_text()) if path.exists() else {}


def _overlaps(a: tuple, b: tuple) -> bool:
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    return w > 0 and h > 0 and w * h > 0.5 * (a[2] - a[0]) * (a[3] - a[1])


def _tilt(page: np.ndarray, box: tuple) -> float:
    """Angle at which the frame's lines are sharpest, for a frame placed by hand."""
    x0, y0, x1, y1 = box
    patch = (page[max(0, y0 - 24) : y1 + 24, max(0, x0 - 24) : x1 + 24] < FRAME_INK).astype(np.uint8) * 255
    h, w = patch.shape

    def sharpness(angle: float) -> float:
        m = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1.0)
        ink = cv2.warpAffine(patch, m, (w, h), flags=cv2.INTER_LINEAR) > 127
        return float(ink.mean(axis=0).max() + ink.mean(axis=1).max())

    return round(float(max(np.arange(-0.6, 0.61, 0.02), key=sharpness)), 3)


def detect(book: str, page_no: int, page: np.ndarray, section: str | None = None) -> list[Figure]:
    cfg = render.books()[book]
    dpi = cfg["dpi"]
    # Greyscale scans keep their tone; bilevel sources have none to keep.
    mode = "grey9" if cfg["scan"] in ("grey316", "mixed") else "1bit"
    if cfg["scan"] == "embedded" and np.count_nonzero((page > 60) & (page < 195)) > page.size * 0.002:
        mode = "grey9"
    out = []
    n = 0
    frames = find_frames(page, dpi)
    for extra in manual_frames().get(book, {}).get(page_no, []):
        box = tuple(extra["box"])
        frames = [f for f in frames if not _overlaps(f[:4], box)]
        frames.append((*box, extra["kind"], _tilt(page, box)))
    for x0, y0, x1, y1, kind, angle in sorted(frames, key=lambda f: (f[1], f[0])):
        fig_id, raw, exact = read_id(page, (x0, y0, x1, y1), dpi, section)
        fig = Figure(
            id=fig_id,
            kind=kind,
            page=page_no,
            book=book,
            box=[x0, y0, x1, y1],
            id_text=raw,
            mode=mode,
            angle=round(angle, 3),
        )
        if fig_id is None:
            n += 1
            fig.id = f"{(section or book).upper()}-P{page_no:04d}-F{n}"
            fig.synthetic = True
            fig.notes.append("figure number not read; verify against the page")
        elif not exact:
            fig.notes.append("figure number repaired from OCR; verify against the page")
        elif not fig_id.endswith(SUFFIXES):
            fig.notes.append("unusual suffix; verify against the page")
        out.append(fig)
    return out


# Frame stroke in pixels at each scan resolution, measured from the printed frames.
BORDER_PX = {316: 6, 300: 6, 283: 6, 212: 5, 200: 5}
FRINGE_PX = 3
FRINGE_KEEP_BELOW = 110
STROKE_MAX_PX = 14
EDGE_REACH_PX = 12


def _run(profile: np.ndarray) -> int:
    n = 0
    for v in profile:
        if not v:
            break
        n += 1
    return n


def frame_interior(page: np.ndarray, fig: Figure) -> tuple[np.ndarray, list[int]]:
    """Rotate the figure square to its frame; return the area inside the frame and the stroke widths."""
    x0, y0, x1, y1 = fig.box
    pad = 24
    px0, py0 = max(0, x0 - pad), max(0, y0 - pad)
    patch = page[py0 : min(page.shape[0], y1 + pad), px0 : min(page.shape[1], x1 + pad)]
    if abs(fig.angle) >= 0.02:
        h, w = patch.shape
        m = cv2.getRotationMatrix2D((w / 2, h / 2), fig.angle, 1.0)
        patch = cv2.warpAffine(patch, m, (w, h), flags=cv2.INTER_CUBIC, borderValue=255)
    ink = patch < FRAME_INK
    rows = ink.mean(axis=1) > 0.5
    cols = ink.mean(axis=0) > 0.5
    r, c = np.flatnonzero(rows), np.flatnonzero(cols)
    if r.size < 2 or c.size < 2:
        return page[y0:y1, x0:x1], []
    # A side too faint to find sits at the box edge; text close outside the box is no frame line.
    bounds, strokes = [], []
    for found, line, lo, hi in ((r, rows, y0 - py0, y1 - py0 - 1), (c, cols, x0 - px0, x1 - px0 - 1)):
        low, high = found[abs(found - lo) <= EDGE_REACH_PX], found[abs(found - hi) <= EDGE_REACH_PX]
        first, last = (low[0] if low.size else lo), (high[-1] if high.size else hi)
        bounds += [first, last]
        strokes += [_run(line[first:]) if low.size else 0, _run(line[last::-1]) if high.size else 0]
    # A dark photo touching the frame reads as one thick stroke; take the frame's other sides instead.
    thin = [s for s in strokes if 0 < s <= STROKE_MAX_PX]
    strokes = [s if 0 < s <= STROKE_MAX_PX else (min(thin) if thin else STROKE_MAX_PX // 2) for s in strokes]
    top, bottom, left, right = strokes
    inner = patch[bounds[0] + top : bounds[1] + 1 - bottom, bounds[2] + left : bounds[3] + 1 - right].copy()
    # Clear the scanned frame's soft edge, but keep drawing ink that runs into the frame.
    rim = np.ones(inner.shape, dtype=bool)
    rim[FRINGE_PX:-FRINGE_PX, FRINGE_PX:-FRINGE_PX] = False
    inner[rim & (inner > FRINGE_KEEP_BELOW)] = 255
    return inner, strokes


def crop(page: np.ndarray, fig: Figure) -> np.ndarray:
    """The figure's content with a clean frame of fixed stroke drawn in place of the scanned one."""
    inner, strokes = frame_interior(page, fig)
    if not strokes:
        return inner
    stroke = BORDER_PX[render.books()[fig.book]["dpi"]] if fig.book else round(float(np.median(strokes)))
    return cv2.copyMakeBorder(inner, *(stroke,) * 4, cv2.BORDER_CONSTANT, value=0)


def _bands(lines: np.ndarray) -> list[tuple[int, int]]:
    """Spans between ruling lines along one axis, given a boolean is-rule profile."""
    spans, start = [], 0
    for i, rule in enumerate(lines):
        if rule:
            if i > start:
                spans.append((start, i))
            start = i + 1
    if len(lines) > start:
        spans.append((start, len(lines)))
    return [s for s in spans if s[1] - s[0] > 12]


def image_cells(page: np.ndarray, fig: Figure) -> list[tuple[int, int, np.ndarray]]:
    """Cells of a ruled table that hold a drawing: (row, column, crop), numbered from 1.

    Text glyphs are small connected shapes; a drawing has at least one shape far larger than a
    line of text.
    """
    inner, strokes = frame_interior(page, fig)
    if not strokes:
        return []
    scale = render.books()[fig.book]["dpi"] / 316.0
    ink = inner < FRAME_INK
    rows = _bands(ink.mean(axis=1) > 0.9)
    found = []
    for r, (y0, y1) in enumerate(rows, start=1):
        cols = _bands(ink[y0:y1].mean(axis=0) > 0.9)
        for c, (x0, x1) in enumerate(cols, start=1):
            cell = inner[y0 + 3 : y1 - 3, x0 + 3 : x1 - 3]
            mask = (cell < 200).astype(np.uint8)
            # Thin drawing lines scan faint and broken; closing joins them, text lines stay apart.
            joined = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
            count, _, stats, _ = cv2.connectedComponentsWithStats(joined, connectivity=8)
            big = [
                i
                for i in range(1, count)
                if stats[i, cv2.CC_STAT_WIDTH] > 80 * scale and stats[i, cv2.CC_STAT_HEIGHT] > 125 * scale
            ]
            if not big:
                continue
            ys, xs = np.nonzero(mask)
            pad = int(12 * scale)
            found.append(
                (
                    r,
                    c,
                    cell[
                        max(0, ys.min() - pad) : ys.max() + 1 + pad,
                        max(0, xs.min() - pad) : xs.max() + 1 + pad,
                    ],
                )
            )
    return found


def cell_id(fig_id: str, row: int, col: int) -> str:
    return f"{fig_id}-R{row}C{col}"


def as_dict(fig: Figure) -> dict:
    d = asdict(fig)
    if not d["notes"]:
        del d["notes"]
    if not d["synthetic"]:
        del d["synthetic"]
    return d
