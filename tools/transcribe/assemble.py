"""Join a unit's transcribed parts into a section file and apply manifest corrections.

Corrections come from the transcribers' reports as JSON: {"ids": {old: new|null},
"kinds": {id: kind}, "missing": [...]}. Figure files are renamed to their printed numbers and
the Markdown paths follow.
"""

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import render

DOCS = render.ROOT / "docs"


def assemble(unit: Path, target: Path, corrections: dict) -> None:
    manifest = yaml.safe_load((unit / "figures.yml").read_text())
    text = "\n\n".join(p.read_text().strip() for p in sorted(unit.glob("part*.md"))) + "\n"
    ids = corrections.get("ids", {})
    kinds = corrections.get("kinds", {})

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
            entry.pop("mode", None)
        elif new and new != old and path:
            renamed = path.with_name(f"{new.lower()}.png")
            if renamed.exists():
                raise SystemExit(f"{old} -> {new}: {renamed.name} already exists")
            path.rename(renamed)
            text = text.replace(f"/{path.name})", f"/{renamed.name})")
            entry["file"] = str(renamed.relative_to(DOCS))
        entry["kind"] = kind
        if new:
            entry["id"] = new
            entry.pop("synthetic", None) if new != old else None
        if new != old or old in kinds or not entry.get("synthetic"):
            entry.pop("notes", None)
        entry.pop("id_text", None)
        entry.pop("book", None)
        kept.append(entry)

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text)
    figures = [e for e in kept if e["kind"] == "figure"]
    if figures:
        fig_dir = (DOCS / figures[0]["file"]).parent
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
    merged: dict = {"ids": {}, "kinds": {}, "missing": []}
    for f in a.corrections:
        data = json.loads(f.read_text())
        merged["ids"].update(data.get("ids", {}))
        merged["kinds"].update(data.get("kinds", {}))
        merged["missing"] += data.get("missing", [])
    assemble(a.unit, a.target, merged)
    print(a.target, "missing from manifest:", merged["missing"])
