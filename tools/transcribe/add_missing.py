"""Crop figures that transcribers reported as missing from a unit's manifest."""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import yaml
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import clean
import figures
import render


def _iou(a: list[int], b: list[int]) -> float:
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    if w <= 0 or h <= 0:
        return 0.0
    inter = w * h
    return inter / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter)


def add_missing(unit: Path) -> list[str]:
    """Add each reported figure to the unit manifest and write its image. Returns what was done."""
    book, section = unit.name.rsplit("-", 3)[:2]
    cfg = render.books()[book]
    manifest_path = unit / "figures.yml"
    manifest = yaml.safe_load(manifest_path.read_text()) or []
    known = {e["id"] for e in manifest}
    fig_dir = render.ROOT / "docs" / "figures" / book / section
    log = []
    for corr in sorted(unit.glob("corr*.json")):
        final = json.loads(corr.read_text()).get("ids", {})
        known |= {v for v in final.values() if v}
    for corr in sorted(unit.glob("corr*.json")):
        for item in json.loads(corr.read_text()).get("missing", []):
            if not isinstance(item, dict) or item["id"] in known:
                continue
            page_no, want = int(item["page"]), [int(v) for v in item["box"]]
            page = np.array(Image.open(clean.clean_to_file(book, page_no)))
            taken = [e["box"] for e in manifest if e["page"] == page_no]
            mode = "grey9" if cfg["scan"] in ("grey316", "mixed") else "1bit"
            fig = figures.Figure(
                id=item["id"],
                kind="figure",
                page=page_no,
                book=book,
                box=want,
                id_text="",
                mode=mode,
                angle=0.0,
            )
            how = "reported box"
            if item.get("framed", True):
                # A looser edge test finds frames the first pass rejected.
                loose = [
                    f
                    for f in figures.find_frames(page, cfg["dpi"], 0.3)
                    if all(_iou(list(f[:4]), t) < 0.5 for t in taken)
                ]
                best = max(loose, key=lambda f: _iou(list(f[:4]), want), default=None)
                if best and _iou(list(best[:4]), want) >= 0.2:
                    fig.box, fig.angle, how = (
                        list(best[:4]),
                        round(best[5], 3),
                        "frame found near the reported box",
                    )
                else:
                    fig.angle = figures._tilt(page, tuple(want))
                crop = figures.crop(page, fig)
            else:
                x0, y0, x1, y1 = want
                crop = page[max(0, y0) : y1, max(0, x0) : x1]
            path = fig_dir / f"{fig.id.lower()}.png"
            figures.save_png(figures.render_figure(crop, mode), path)
            entry = figures.as_dict(fig)
            entry["file"] = str(path.relative_to(render.ROOT / "docs"))
            entry["notes"] = [f"added from the transcriber's report: {how}"]
            manifest.append(entry)
            known.add(fig.id)
            log.append(f"{fig.id} p{page_no} {how} {fig.box}")
    manifest_path.write_text(yaml.safe_dump(manifest, sort_keys=False, default_flow_style=None))
    return log


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("unit", type=Path)
    for line in add_missing(ap.parse_args().unit):
        print(line)
