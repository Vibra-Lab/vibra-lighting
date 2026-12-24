"""The lines of a Markdown page that are not inside a fenced code block."""

import re

_FENCE = re.compile(r" {0,3}(`{3,}|~{3,})(.*)")


def markdown_prose(page: str) -> list[str]:
    """A block closes on a bare fence of its own character, at least as long."""
    prose: list[str] = []
    opened = ""
    for line in page.splitlines():
        fence = _FENCE.match(line)
        if opened:
            if fence and fence[1].startswith(opened) and not fence[2].strip():
                opened = ""
        elif fence and not (fence[1][0] == "`" and "`" in fence[2]):
            opened = fence[1]
        else:
            prose.append(line)
    return prose
