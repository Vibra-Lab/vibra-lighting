"""Every document is in the index that says where to start.

2026-12-24: docs/README.md left out both DMX audits and the lighting review, so
nobody following it would have learned they exist. The dated plans and specs
under docs/superpowers/ share one row.
"""

from pathlib import Path

from markdown_links import markdown_links

DOCS = Path(__file__).resolve().parents[1] / "docs"


def test_every_document_is_indexed():
    index = markdown_links((DOCS / "README.md").read_text(encoding="utf-8"))
    missing = [
        page.name
        for page in sorted(DOCS.glob("*.md"))
        if page.name != "README.md" and page.name not in index
    ]
    assert missing == []
    assert "superpowers/" in index
