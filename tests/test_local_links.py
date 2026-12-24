"""Every link between this repository's own pages lands somewhere.

2026-12-24: the CromoWash row of docs/rig.md sent the reader to a section that
page does not have.
"""

import re
from pathlib import Path
from urllib.parse import unquote

import pytest
from markdown_anchors import markdown_anchors

ROOT = Path(__file__).resolve().parents[1]
PAGES = sorted([*ROOT.glob("*.md"), *(ROOT / "docs").rglob("*.md"), *(ROOT / "Manual").glob("*.md")])
LINK = re.compile(r"\]\(((?:[^()\s]|\([^()]*\))+)\)")


def test_the_anchors_are_githubs():
    page = "# A `b`, c - d\n```\n# not one\n```\n## Same\n## Same\n### [Text](x.md) (2026-08-25)\n"
    assert markdown_anchors(page) == {"a-b-c---d", "same", "same-1", "text-2026-08-25"}


@pytest.mark.parametrize("page", PAGES, ids=lambda p: str(p.relative_to(ROOT)))
def test_every_local_link_lands(page):
    broken = []
    for target in LINK.findall(page.read_text(encoding="utf-8")):
        if re.match(r"[a-z]+:", target):  # another site
            continue
        name, _, anchor = target.partition("#")
        file = page.parent / unquote(name) if name else page
        if not file.exists():
            broken.append(target)
        elif anchor and file.suffix == ".md":
            if anchor not in markdown_anchors(file.read_text(encoding="utf-8")):
                broken.append(target)
    assert not broken, f"{page.name} links to nothing: {broken}"
