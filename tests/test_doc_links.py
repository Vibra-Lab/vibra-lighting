"""The documents link the toolkit release the show is pinned to.

2026-12-24: the links still read v0.1.0 seven releases later, so the rules and
commands they opened were not the ones the show runs. docs/superpowers/ holds
dated plans and keeps the links it was written with.
"""

import re
from pathlib import Path

from pinned_toolkit_tag import pinned_toolkit_tag

ROOT = Path(__file__).resolve().parents[1]
DOCUMENTS = [*ROOT.glob("*.md"), *(ROOT / "docs").glob("*.md")]
LINK = re.compile(r"github\.com/spectalive/qlctool/(?:blob|tree)/([^/)\s]+)")


def test_every_link_into_the_toolkit_names_the_pinned_release():
    links = {
        (path.name, tag)
        for path in DOCUMENTS
        for tag in LINK.findall(path.read_text(encoding="utf-8"))
    }
    assert links
    stale = sorted(link for link in links if link[1] != pinned_toolkit_tag())
    assert not stale, f"links to another release than {pinned_toolkit_tag()}: {stale}"
