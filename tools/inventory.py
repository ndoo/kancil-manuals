"""Read the printed page code (e.g. EM-55) from every page header and build data/chapters.yml."""

import argparse
import re
from concurrent.futures import ProcessPoolExecutor

import cv2
import numpy as np
import pytesseract
import render
import yaml
from PIL import Image

CODE_RE = re.compile(r"\b([A-Z]{2})\s*[-\u2013\u2014]\s*(\d{1,3})\b")
SECTIONS = [
    "GI",
    "MA",
    "EM",
    "EC",
    "EF",
    "FU",
    "CO",
    "LU",
    "IG",
    "ST",
    "CH",
    "CL",
    "MT",
    "AT",
    "FS",
    "RS",
    "BR",
    "SR",
    "BO",
    "BE",
    "HW",
]


def page_code(args: tuple[str, int]) -> tuple[int, str | None, int | None]:
    book, page_no = args
    cfg = render.books()[book]
    page = render.render(book, page_no)
    h, w = page.shape
    strip = page[: int(h * 0.075)]
    if cfg["scan"] == "grey316":
        strip = np.where(strip < 150, 0, 255).astype(np.uint8)
    found = []
    # The code is at the outer corner, so it alternates sides.
    for x0, x1 in ((0, int(w * 0.4)), (int(w * 0.6), w)):
        part = cv2.copyMakeBorder(strip[:, x0:x1], 20, 20, 20, 20, cv2.BORDER_CONSTANT, value=255)
        text = pytesseract.image_to_string(Image.fromarray(part), config="--psm 6")
        for m in CODE_RE.finditer(text.upper()):
            if m.group(1) in SECTIONS:
                found.append((m.group(1), int(m.group(2))))
    if not found:
        return page_no, None, None
    return page_no, found[0][0], found[0][1]


def build(book: str, workers: int) -> dict:
    n = render.page_count(book)
    with ProcessPoolExecutor(workers) as pool:
        rows = list(pool.map(page_code, [(book, p) for p in range(1, n + 1)], chunksize=8))
    pages = {p: (s, num) for p, s, num in rows}

    # Fill unread pages from neighbours: a page between two pages of one section belongs to it.
    known = [(p, s) for p, (s, _) in sorted(pages.items()) if s]
    sections: list[dict] = []
    unread = []
    current = None
    for p in range(1, n + 1):
        s, num = pages[p]
        if s is None:
            unread.append(p)
            nxt = next((ks for kp, ks in known if kp > p), None)
            s = current if current == nxt or nxt is None else (nxt if num is None else current)
        if s is None:
            continue
        if not sections or sections[-1]["section"] != s:
            sections.append({"section": s, "first": p, "last": p})
        sections[-1]["last"] = p
        current = s
    front = sections[0]["first"] - 1 if sections else n
    return {"front_matter": [1, front], "sections": sections, "unread_pages": unread}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("books", nargs="+")
    ap.add_argument("--workers", type=int, default=6)
    args = ap.parse_args()
    path = render.ROOT / "data" / "chapters.yml"
    data = yaml.safe_load(path.read_text()) if path.exists() else {}
    for book in args.books:
        data[book] = build(book, args.workers)
        s = data[book]["sections"]
        print(
            book,
            [(x["section"], x["first"], x["last"]) for x in s],
            "unread:",
            len(data[book]["unread_pages"]),
        )
        path.write_text(yaml.safe_dump(data, sort_keys=False, default_flow_style=None, width=120))


if __name__ == "__main__":
    main()
