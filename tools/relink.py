"""Turn deferred page references into links once the section they point at exists."""

import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
MARK_RE = re.compile(r"([A-Z]{2}[-\u2013] ?\d+|\d+[-\u2013]\d+)<!-- ref:([a-z0-9-]+\.md)#([a-z0-9-]+) -->")


def relink(path: Path) -> int:
    text = path.read_text()
    done = 0

    def link(m: re.Match) -> str:
        nonlocal done
        label, file, anchor = m.groups()
        other = path.parent / file
        if not other.exists() or f'<a id="{anchor}"></a>' not in other.read_text():
            return m.group(0)
        done += 1
        return f"[{label}](#{anchor})" if other == path else f"[{label}](./{file}#{anchor})"

    new = MARK_RE.sub(link, text)
    if done:
        path.write_text(new)
    return done


if __name__ == "__main__":
    total = sum(relink(p) for p in sorted(DOCS.rglob("*.md")))
    left = sum(len(MARK_RE.findall(p.read_text())) for p in DOCS.rglob("*.md"))
    print(f"{total} references linked, {left} still deferred")
    sys.exit(0)
