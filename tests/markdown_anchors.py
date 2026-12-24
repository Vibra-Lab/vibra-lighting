"""The anchors GitHub gives the headings of a Markdown page."""

import re

HEADING = re.compile(r"#{1,6} (.+)")


def markdown_anchors(page: str) -> set[str]:
    anchors: set[str] = set()
    fenced = False
    for line in page.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
        heading = None if fenced else HEADING.match(line)
        if heading is None:
            continue
        text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading[1])
        slug = re.sub(r"[^\w\- ]", "", text.strip().lower()).replace(" ", "-")
        repeat = 0
        anchor = slug
        while anchor in anchors:
            repeat += 1
            anchor = f"{slug}-{repeat}"
        anchors.add(anchor)
    return anchors
