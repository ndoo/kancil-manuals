"""Build a local HTML review sheet: cleaning before/after, figure crop boxes, image formats."""

import argparse
import html
import shutil
from pathlib import Path

import clean
import cv2
import figures
import numpy as np
import render
from PIL import Image

OUT = render.ROOT / "review"

CSS = """
body{font:14px system-ui;margin:24px;background:#888;color:#111}
section{background:#fff;padding:16px;margin:0 0 24px;border-radius:6px}
h2{margin:0 0 8px} .row{display:flex;gap:12px;flex-wrap:wrap;align-items:flex-start}
figure{margin:0} figcaption{font-size:12px;color:#444;padding:2px 0 8px}
img{border:1px solid #bbb;max-width:100%;image-rendering:auto;background:#fff}
img.px{image-rendering:pixelated;max-width:none} .crops{flex:1;min-width:600px} h3{margin:18px 0 4px}
table{border-collapse:collapse} td,th{border:1px solid #ccc;padding:3px 8px}
"""


def _save(arr: np.ndarray, path: Path, scale: float = 1.0) -> str:
    img = Image.fromarray(arr)
    if scale != 1.0:
        img = img.resize((int(img.width * scale), int(img.height * scale)), Image.LANCZOS)
    img.save(path, optimize=True)
    return path.name


def _fig(name: str, caption: str, cls: str = "", width: int | None = None) -> str:
    w = f' width="{width}"' if width else ""
    return (
        f'<figure><img class="{cls}" src="{name}"{w}><figcaption>{html.escape(caption)}</figcaption></figure>'
    )


def page_section(book: str, page_no: int, section: str | None, out: Path, formats: bool) -> str:
    cfg = render.books()[book]
    cleaned = clean.clean(book, page_no)
    figs = figures.detect(book, page_no, cleaned, section)
    tag = f"{book}-{page_no:04d}"
    parts = [f"<section><h2>{html.escape(cfg['title'])}, source page {page_no}</h2>"]

    overlay = cv2.cvtColor(cleaned, cv2.COLOR_GRAY2RGB)
    for f in figs:
        x0, y0, x1, y1 = f.box
        colour = (220, 0, 0) if f.kind == "figure" else (0, 90, 220)
        cv2.rectangle(overlay, (x0, y0), (x1, y1), colour, 6)
    scale = 700 / cleaned.shape[1]
    parts.append('<div class="row">')
    parts.append(
        _fig(
            _save(overlay, out / f"{tag}-boxes.png", scale),
            "Cleaned page. Red = figure, kept as an image. Blue = table, transcribed as text.",
        )
    )
    parts.append(
        '<div class="crops"><p><b>Check:</b> is every figure on the page boxed, is each crop '
        "below square and cut exactly at its frame, and does the number match the print?</p>"
    )
    dpi = cfg["dpi"]
    for f in figs:
        if f.kind != "figure":
            parts.append(f"<p>Table <code>{html.escape(f.id)}</code>: no image, becomes a text table.</p>")
            continue
        crop = figures.crop(cleaned, f)
        base = out / f"{tag}-{f.id.lower()}"
        one = Path(f"{base}-1bit.png")
        s1 = figures.save_png(figures.to_1bit(crop), one)
        x0, y0, x1, y1 = f.box
        strip = cleaned[y1 : y1 + int(50 * dpi / 316), max(x0, x1 - int(460 * dpi / 316)) : x1 + 10]
        strip_name = _save(strip, Path(f"{base}-number.png"))
        flag = " <b style='color:#b00'>(needs a human read)</b>" if f.synthetic or f.notes else ""
        parts.append(
            f"<h3><code>{html.escape(f.id)}</code>{flag}</h3>"
            f'<p>Printed number on the page: <img src="{strip_name}" style="vertical-align:middle">'
            f" &nbsp; rotation corrected: {f.angle:+.2f}&deg;</p>"
        )
        if formats and cfg["scan"] == "grey316":
            cells = [_fig(one.name, f"1-bit, {s1 / 1024:.1f} KiB", "px")]
            for levels in (3, 4, 5, 8, 16):
                path = Path(f"{base}-grey{levels}.png")
                size = figures.save_png(figures.to_grey(crop, levels), path)
                cells.append(_fig(path.name, f"{levels} grey levels, {size / 1024:.1f} KiB", "px"))
            parts.append('<div class="row">' + "".join(cells) + "</div>")
        else:
            final = Path(f"{base}-final.png")
            size = figures.save_png(figures.render_figure(crop, f.mode), final)
            parts.append(_fig(final.name, f"Final crop at 100%, {f.mode}, {size / 1024:.1f} KiB", "px"))
    parts.append("</div></div></section>")
    return "".join(parts)


INTRO = """
<section><h2>Review round 2: figure crops and image format</h2>
<p>Watermark cleaning is approved. Two things need your verdict here.</p>
<ol>
<li><b>Crop alignment.</b> Each page shows the detected boxes, then every figure as it would be
published, at 100%. Each crop is rotated square to its own frame and trimmed at the frame's outer
edge. The printed figure number is shown beside the number that was read.</li>
<li><b>Image format.</b> The first page shows each figure as 1-bit black and white,
then 3, 4, 5, 8 and 16 grey levels (3 and 5 include an exact 50% grey), with file sizes.
Which level count should be the default?</li>
</ol></section>
"""


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("name", help="review sheet name, e.g. round1")
    ap.add_argument("pages", nargs="+", help="book:page[:section], e.g. l200:120:em")
    args = ap.parse_args()
    out = OUT / args.name
    shutil.rmtree(out, ignore_errors=True)
    out.mkdir(parents=True)
    body = []
    for spec in args.pages:
        book, page, *rest = spec.split(":")
        body.append(page_section(book, int(page), rest[0] if rest else None, out, formats=not body))
        print("done", spec)
    (out / "index.html").write_text(
        f"<!doctype html><meta charset=utf-8><title>{args.name}</title>"
        f"<style>{CSS}</style>{INTRO}{''.join(body)}"
    )
    print(out / "index.html")


if __name__ == "__main__":
    main()
