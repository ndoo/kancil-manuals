"""Rewrite the section table of each book on its year page from the section files that exist."""

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
TABLE_RE = re.compile(r"\| Code \| Section \|\n\|---\|---\|\n(?:\|.*\n)*\n.*\n")


def rows(book_dir: Path) -> list[tuple[int, str, str]]:
    found = []
    for path in book_dir.glob("*.md"):
        head = yaml.safe_load(path.read_text().split("---")[1])
        found.append((head["sidebar_position"], path.stem.upper(), head["title"]))
    return sorted(found)


def update(year: str, folder: str, book: str) -> None:
    page = DOCS / year / "index.md"
    order = [s["section"] for s in yaml.safe_load((ROOT / "data/chapters.yml").read_text())[book]["sections"]]
    done = rows(DOCS / year / folder)
    table = "| Code | Section |\n|---|---|\n" + "".join(
        f"| {code} | [{title}]({folder}/{code.lower()}.md) |\n" for _, code, title in done
    )
    left = [c for c in order if c not in {code for _, code, _ in done}]
    if left:
        names = ", ".join(left[:-1]) + (" and " if len(left) > 1 else "") + left[-1]
        tail = f"The remaining sections ({names}) are added as they are transcribed.\n"
    else:
        tail = "All of its sections are transcribed.\n"
    text = page.read_text()
    start = text.index(f"]({folder}/")
    start = text.rindex("| Code | Section |", 0, start)
    m = TABLE_RE.match(text, start)
    page.write_text(text[:start] + table + "\n" + tail + text[m.end() :])


if __name__ == "__main__":
    update("1990-2001", "l200", "l200")
    update("1990-2001", "l201-supplement", "l201-supplement-b")
    update("1990-2001", "owners-manual", "owner-mk1")
    update("2002-2009", "d18a", "l200-l201-supplement")
    update("2002-2009", "ed-de", "ed-de-a")
    update("2002-2009", "owners-manual", "owner")
    update("2002-2009", "buku-panduan-pemilik", "owner-bm")
