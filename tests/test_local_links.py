"""Every link between this repository's own pages lands somewhere.

2026-12-24: the CromoWash row of docs/rig.md sent the reader to a section that
page does not have.
"""

import re
import subprocess
from pathlib import Path
from posixpath import normpath
from urllib.parse import unquote

import pytest
from markdown_anchors import markdown_anchors
from markdown_links import markdown_links

ROOT = Path(__file__).resolve().parents[1]
PAGES = sorted([*ROOT.glob("*.md"), *(ROOT / "docs").rglob("*.md"), *(ROOT / "Manual").glob("*.md")])


def committed_paths() -> set[str]:
    """Files git has or would add, and their folders, spelled as GitHub serves them."""
    listed = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT,
        capture_output=True,
        check=True,
        text=True,
        encoding="utf-8",
    ).stdout.split("\0")
    files = {name for name in listed if name and (ROOT / name).exists()}
    return files | {str(folder) for name in files for folder in Path(name).parents}


def broken_links(page: str, folder: str, itself: str, paths: set[str]) -> list[str]:
    broken = []
    for target in markdown_links(page):
        if re.match(r"[a-z][a-z0-9+.-]*:|//", target, re.I):  # another site
            continue
        name, _, anchor = target.partition("#")
        name, anchor = unquote(name.partition("?")[0]), unquote(anchor)
        # A leading slash is the top of the repository, as GitHub reads it.
        folder_only = name.endswith("/")
        linked = normpath(name.lstrip("/") if name.startswith("/") else f"{folder}/{name}")
        text = page
        if name and linked != itself:
            if linked not in paths or (folder_only and (ROOT / linked).is_file()):
                broken.append(target)
                continue
            text = (ROOT / linked).read_text(encoding="utf-8") if linked.endswith(".md") else ""
        # `#L3` is a line number: of any other file, or of a page shown as text.
        shown = "?plain=1" not in target and (not name or linked.endswith(".md"))
        if anchor and shown and anchor not in markdown_anchors(text):
            broken.append(target)
    return broken


def test_the_anchors_are_githubs():
    page = (
        "# A `b`, c - d\n```\n# not one\n```\n~~~\n# nor this\n```\n# nor this one\n~~~\n"
        "````\n```\n# nor that\n````\n## Same\n## Same ##\n### [Text](x.md) (2026-08-25)\n"
    )
    assert markdown_anchors(page) == {"a-b-c---d", "same", "same-1", "text-2026-08-25"}


@pytest.mark.parametrize(
    "link",
    [
        "[a](gone.md)",
        '[a](gone.md "title")',
        "[a](<gone two.md>)",
        "[a][r]\n\n[r]: gone.md",
        '<a href="gone.md">a</a>',
        '<img width="9" src="gone.png">',
        "[a](/docs/gone.md)",
        "[a](/etc/hosts)",
        "[a](RIG.md)",
        "[a](../../outside.md)",
        "[a](rig.md#gone)",
        "[a](README.md/)",
        "![a](gone.png 'title')",
        "[a](gone(1).md)",
        "> [a][r]\n>\n> [r]: gone.md",
        "Press the ` key.\n\n[a](gone.md)\n\nThe ` key again.",
        "- ```sh\n  ls\n  ```\n\n[a](gone.md)",
        "<!--\n```\n-->\n\n[a](gone.md)",
        "~~~\n# gone\n~~~\n[a](#gone)",
        "<!--\n## Gone\n-->\n\n[a](#gone)",
    ],
)
def test_a_broken_link_is_seen(link):
    assert len(broken_links(link, "docs", "docs/new.md", committed_paths())) == 1


@pytest.mark.parametrize(
    "link",
    [
        "[a](rig.md)",
        "[a](/README.md)",
        "[a](../QLC%2B%20Setups/)",
        "[a](../tests/rig_root.py#L3)",
        "# Año\n[a](#a%C3%B1o)",
        "# A\n# A\n# A\n[a](#a-2)",
        "[a](rig.md?plain=1#L3)",
        "[a](HTTPS://example.com)",
        "[a](//example.com/gone.md)",
        "    [a](gone.md)",
        "[^1]: gone things",
        "`[a](gone.md)`",
        "```\n[a](gone.md)\n```",
        "<!-- [a](gone.md) -->",
    ],
)
def test_a_good_link_is_left_alone(link):
    assert broken_links(link, "docs", "docs/new.md", committed_paths()) == []


@pytest.mark.parametrize("page", PAGES, ids=lambda p: str(p.relative_to(ROOT)))
def test_every_local_link_lands(page):
    itself = page.relative_to(ROOT)
    text = page.read_text(encoding="utf-8")
    broken = broken_links(text, str(itself.parent), str(itself), committed_paths())
    assert not broken, f"{page.name} links to nothing: {broken}"
