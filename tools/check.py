"""Repository guard: figure manifests, figure references, redirects, parts data and forbidden files."""

import json
import re
import subprocess
import sys
from pathlib import Path

import parts
import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)\s]+\.png)\)")
FORBIDDEN = (".pdf", ".tif", ".tiff", ".psd")


def main() -> int:
    errors: list[str] = []

    referenced: dict[Path, list[tuple[Path, str]]] = {}
    for md in DOCS.rglob("*.md"):
        for alt, target in IMAGE_RE.findall(md.read_text()):
            path = (md.parent / target).resolve()
            referenced.setdefault(path, []).append((md, alt))
            if not path.exists():
                errors.append(f"{md.relative_to(ROOT)}: image {target} does not exist")

    seen_ids: dict[str, Path] = {}
    for manifest in DOCS.rglob("figures.yml"):
        entries = yaml.safe_load(manifest.read_text()) or []
        listed = set()
        rel = manifest.relative_to(ROOT)
        for e in entries:
            if not e.get("id"):
                errors.append(f"{rel}: entry without id on page {e.get('page')}")
                continue
            # A figure is one image; a table lists an image for each cell that holds a drawing.
            images = [e] if e["kind"] == "figure" else e.get("cells", [])
            for img in images:
                key = f"{manifest.parent.relative_to(DOCS)}/{img['id']}"
                if key in seen_ids:
                    errors.append(f"{rel}: duplicate id {img['id']}")
                seen_ids[key] = manifest
                path = (DOCS / img["file"]).resolve()
                listed.add(path)
                if path.stem.upper() != img["id"].upper():
                    errors.append(f"{rel}: file {path.name} does not carry id {img['id']}")
                uses = referenced.get(path, [])
                # A catalogue drawing is shown under each model whose figure prints it.
                shared = manifest.parent.parent.name == "parts"
                if len(uses) != 1 and not (shared and uses):
                    errors.append(f"{rel}: {img['id']} is referenced {len(uses)} times, expected 1")
                for md, alt in uses:
                    if alt.upper() != img["id"].upper():
                        errors.append(f"{md.relative_to(ROOT)}: alt text '{alt}' is not the id {img['id']}")
        for png in manifest.parent.glob("*.png"):
            if png.resolve() not in listed:
                errors.append(f"{png.relative_to(ROOT)}: image without a manifest entry")
    for png in DOCS.rglob("*.png"):
        if not (png.parent / "figures.yml").exists():
            errors.append(f"{png.relative_to(ROOT)}: image in a directory without figures.yml")

    for r in json.loads((ROOT / "data" / "redirects.json").read_text()):
        target = r["to"].strip("/")
        if not ((DOCS / f"{target}.md").exists() or (DOCS / target / "index.md").exists()):
            errors.append(f"redirects.json: target {r['to']} does not exist")

    tracked = subprocess.run(
        ["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True
    ).stdout.split("\n")
    for name in tracked:
        if name.lower().endswith(FORBIDDEN) or name.startswith(("work/", "review/")):
            errors.append(f"{name}: must not be tracked")

    errors += parts.check()

    for e in errors:
        print("ERROR", e)
    print(f"{len(seen_ids)} figures checked, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
