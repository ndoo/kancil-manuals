"""Join a unit's transcribed parts into a section file and apply manifest corrections.

Corrections come from the transcribers' reports as JSON: {"ids": {old: new|null},
"kinds": {id: kind}, "drop_cells": [cell id], "missing": [...]}. Figure files are renamed to their
printed numbers and the Markdown paths follow. Headings are set in title case.
"""

import argparse
import json
import re
import sys
from pathlib import Path

import yaml
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import figures
import render

DOCS = render.ROOT / "docs"

SMALL = {"a", "an", "and", "as", "at", "by", "for", "from", "in", "of", "on", "or", "the", "to", "with"}
# The owner's manual is also printed in Bahasa Malaysia.
SMALL |= {
    "apabila", "atau", "bagi", "dalam", "dan", "dari", "daripada", "dengan", "di", "jika", "ke", "kepada",
    "oleh", "pada", "semasa", "serta", "untuk", "yang",
}  # fmt: skip
# Abbreviations the manuals print in capitals; everything else in a heading is title-cased.
KEEP = {
    "SST", "EFI", "ECU", "API", "SAE", "A/T", "M/T", "PCV", "EGR", "TDC", "BTDC", "ISC", "VSV", "LH",
    "RH", "FR", "RR", "ABS", "SRS", "DTC", "MIL", "A/C", "LLC", "ATF", "EF", "ED", "DE", "L200", "L201",
    "D18A", "RHD", "LHD", "CL", "EL", "DL", "RPM", "ESA", "CO", "HC", "CO/HC", "A/F", "ED-DE",
}  # fmt: skip
DOTTED_RE = re.compile(r"^(?:[A-Za-z]\.){2,}$")
HEADING_RE = re.compile(r"^(#{2,6} )(.+)$", re.MULTILINE)
# Only some sections print numbers on their headings, so headings are stored without them.
HEADING_NO_RE = re.compile(r"^(?:\d+\.|\(\d+\))\s+")


def _cap(part: str, small_ok: bool) -> str:
    core = part.strip("()[],:;")
    if core.upper() in KEEP or DOTTED_RE.match(core):
        return part.upper()
    if core.upper().endswith("S") and core.upper()[:-1] in KEEP:
        return part.upper().replace(core.upper(), core.upper()[:-1] + "s")
    if not core or any(ch.isdigit() for ch in core):
        return part
    low = part.lower()
    if small_ok and core.lower() in SMALL:
        return low
    i = next((k for k, ch in enumerate(low) if ch.isalpha()), None)
    if i is None:
        return part
    return low[:i] + low[i].upper() + low[i + 1 :]


def title_case(text: str) -> str:
    """Title-case a heading, keeping known abbreviations and any token with a digit as printed."""
    words = text.split(" ")
    out = []
    for i, word in enumerate(words):
        parts = word.split("-")
        small_ok = i > 0 and len(parts) == 1 and not words[i - 1].endswith(":")
        out.append("-".join(_cap(p, small_ok) for p in parts))
    return " ".join(out)


def describe(text: str) -> str:
    """Put the section's main headings into the front matter, as the summary shown on index cards."""
    head, body = text.split("\n---\n", 1)
    found = re.findall(r"^## (.+)$", body, re.MULTILINE)
    topics = list(dict.fromkeys(re.sub(r"\s*<!--.*?-->", "", t).strip() for t in found))
    head = re.sub(r"\ndescription:.*", "", head)
    return (
        f"{head}\ndescription: {json.dumps(', '.join(topics), ensure_ascii=False)}\n---\n{body}"
        if topics
        else text
    )


REF_RE = re.compile(r"\[([^\]]+)\]\((?:\./)?([a-z0-9-]+\.md)?#([a-z0-9-]+)\)")


def defer_links(text: str, target: Path) -> str:
    """Turn a page reference whose target does not exist yet into text with a marker for relink.py."""

    def check(m: re.Match) -> str:
        label, file, anchor = m.groups()
        other = target.parent / file if file else None
        body = text if other is None else (other.read_text() if other.exists() else "")
        if f'<a id="{anchor}"></a>' in body:
            return m.group(0)
        return f"{label}<!-- ref:{file or target.name}#{anchor} -->"

    return REF_RE.sub(check, text)


def assemble(unit: Path, target: Path, corrections: dict) -> None:
    manifest = yaml.safe_load((unit / "figures.yml").read_text())
    text = "\n\n".join(p.read_text().strip("\n").rstrip() for p in sorted(unit.glob("part*.md"))) + "\n"
    text = HEADING_RE.sub(lambda m: m.group(1) + title_case(HEADING_NO_RE.sub("", m.group(2))), text)
    ids = corrections.get("ids", {})
    kinds = corrections.get("kinds", {})
    drop = set(corrections.get("drop_cells", []))
    turns = corrections.get("rotate", {})

    # Renames can chain (A takes the number B was misread as), so every file first moves aside.
    for n, entry in enumerate(manifest):
        if "file" in entry and (ids.get(entry["id"]) or entry["id"]) != entry["id"]:
            src = DOCS / entry["file"]
            aside = src.with_name(f"renaming-{n}.png")
            src.rename(aside)
            text = text.replace(f"/{src.name})", f"/{aside.name})")
            entry["file"] = str(aside.relative_to(DOCS))

    kept = []
    for entry in manifest:
        old = entry["id"]
        kind = kinds.get(old, entry["kind"])
        new = ids.get(old, old)
        path = DOCS / entry["file"] if "file" in entry else None
        if kind != "figure":
            # Tables are text; drop any crop made while the entry was taken for a figure.
            if path and path.exists():
                path.unlink()
            entry.pop("file", None)
            for cell in [c for c in entry.get("cells", []) if c["id"] in drop]:
                (DOCS / cell["file"]).unlink(missing_ok=True)
                entry["cells"].remove(cell)
            if not entry.get("cells"):
                entry.pop("cells", None)
            for cell in entry.get("cells", []):
                if new and new != old:
                    src = DOCS / cell["file"]
                    renamed = cell["id"].replace(old, new, 1)
                    text = text.replace(f"![{cell['id']}]", f"![{renamed}]")
                    cell["id"] = renamed
                    dst = src.with_name(f"{cell['id'].lower()}.png")
                    src.rename(dst)
                    text = text.replace(f"/{src.name})", f"/{dst.name})")
                    cell["file"] = str(dst.relative_to(DOCS))
            if "cells" not in entry:
                entry.pop("mode", None)
        else:
            if path is None:
                # Detected as a table, found to be a figure: bring in the whole-frame crop.
                frame = unit / "frames" / f"{old.lower()}.png"
                book, section = unit.name.rsplit("-", 3)[:2]
                fig_dir = DOCS / "figures" / book / section
                path = fig_dir / frame.name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(frame.read_bytes())
                entry["file"] = str(path.relative_to(DOCS))
                for cell in entry.pop("cells", []):
                    (DOCS / cell["file"]).unlink(missing_ok=True)
            if new and new != old:
                renamed = path.with_name(f"{new.lower()}.png")
                if renamed.exists():
                    raise SystemExit(f"{old} -> {new}: {renamed.name} already exists")
                path.rename(renamed)
                text = text.replace(f"/{path.name})", f"/{renamed.name})")
                entry["file"] = str(renamed.relative_to(DOCS))
            turn = turns.get(old) or turns.get(new)
            if turn:
                # Clockwise, so a diagram printed sideways reads upright.
                upright = Image.open(DOCS / entry["file"]).rotate(-turn, expand=True)
                figures.save_png(upright, DOCS / entry["file"])
                entry["rotate"] = turn
        if new is None and "file" not in entry and "cells" not in entry:
            # A second block of a table already listed under its printed number.
            continue
        entry["kind"] = kind
        if new:
            entry["id"] = new
            entry.pop("synthetic", None) if new != old else None
        if new != old or old in kinds or not entry.get("synthetic"):
            entry.pop("notes", None)
        entry.pop("id_text", None)
        entry.pop("book", None)
        kept.append(entry)

    # An image no part refers to came from a page that is left out (cover, index) or a text-only cell.
    for entry in list(kept):
        for cell in [c for c in entry.get("cells", []) if f"/{Path(c['file']).name})" not in text]:
            (DOCS / cell["file"]).unlink(missing_ok=True)
            entry["cells"].remove(cell)
            print("dropped unreferenced cell", cell["id"])
        if "cells" in entry and not entry["cells"]:
            del entry["cells"]
        if "file" in entry and f"/{Path(entry['file']).name})" not in text:
            (DOCS / entry["file"]).unlink(missing_ok=True)
            kept.remove(entry)
            print("dropped unreferenced figure", entry["id"], "page", entry["page"])
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(describe(defer_links(text, target)))
    files = [e["file"] for e in kept if "file" in e] + [c["file"] for e in kept for c in e.get("cells", [])]
    if files:
        fig_dir = (DOCS / files[0]).parent
        (fig_dir / "figures.yml").write_text(
            yaml.safe_dump(kept, sort_keys=False, default_flow_style=None, width=110)
        )
    missing = [m for m in re.findall(r"\]\(([^)]+\.png)\)", text) if not (target.parent / m).exists()]
    if missing:
        raise SystemExit(f"image paths that do not exist: {missing}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("unit", type=Path)
    ap.add_argument("target", type=Path, help="section file under docs/")
    ap.add_argument("corrections", nargs="*", type=Path, help="JSON files from the reports")
    a = ap.parse_args()
    merged: dict = {"ids": {}, "kinds": {}, "rotate": {}, "drop_cells": []}
    for f in a.corrections or sorted(a.unit.glob("corr*.json")):
        data = json.loads(f.read_text())
        merged["ids"].update(data.get("ids", {}))
        merged["kinds"].update(data.get("kinds", {}))
        merged["rotate"].update(data.get("rotate", {}))
        merged["drop_cells"] += data.get("drop_cells", [])
    assemble(a.unit, a.target, merged)
    print(a.target)
