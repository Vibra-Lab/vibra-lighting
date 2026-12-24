"""Every document is in the index that says where to start.

2026-12-24: docs/README.md left out both DMX audits and the lighting review, so
nobody following it would have learned they exist.
"""

from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"


def test_every_document_is_indexed():
    index = (DOCS / "README.md").read_text(encoding="utf-8")
    missing = [
        page.name
        for page in sorted(DOCS.glob("*.md"))
        if page.name != "README.md" and f"]({page.name})" not in index
    ]
    assert missing == []
