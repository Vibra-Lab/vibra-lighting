"""The anchors GitHub gives the headings of a Markdown page."""

import re

from markdown_nodes import markdown_nodes


def markdown_anchors(page: str) -> set[str]:
    anchors: set[str] = set()
    heading: list[str] | None = None
    for node in markdown_nodes(page):
        if node.type == "heading_open":
            heading = []
        elif node.type in ("text", "code_inline") and heading is not None:
            heading.append(node.content)
        elif node.type == "heading_close":
            slug = re.sub(r"[^\w\- ]", "", "".join(heading or ()).strip().lower()).replace(" ", "-")
            repeat = 0
            anchor = slug
            while anchor in anchors:
                repeat += 1
                anchor = f"{slug}-{repeat}"
            anchors.add(anchor)
            heading = None
    return anchors
