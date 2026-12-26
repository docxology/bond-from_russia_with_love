"""Vendored README documentation links must resolve in this repository."""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
VENDOR_README = ROOT / "vendor" / "bond-api" / "README.md"
LINK = re.compile(r"!?\[[^\]\n]*\]\(([^)\n]+)\)")


def test_vendored_readme_local_links_resolve() -> None:
    text = VENDOR_README.read_text(encoding="utf-8")
    broken: list[str] = []
    for raw in LINK.findall(text):
        destination = raw.strip().split(' "', 1)[0]
        url = urlsplit(destination)
        if url.scheme or url.netloc or not url.path:
            continue
        target = (VENDOR_README.parent / unquote(url.path)).resolve()
        if not target.exists():
            broken.append(destination)
    assert broken == [], f"broken vendored README links: {broken}"


def test_vendored_readme_todo_link_resolves_to_copied_todo() -> None:
    text = VENDOR_README.read_text(encoding="utf-8")
    assert "](TODO.md)" in text
    todo = VENDOR_README.parent / "TODO.md"
    assert todo.is_file()
    assert todo.stat().st_size > 0
